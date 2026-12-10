#!/usr/bin/env python3
"""One-time Google Rating & review-count backfill for the 150 curated Target Partners.

Supports two data sources:
  1) --source google  (Recommended, $0.00 within Google Places API (New) free monthly tier:
                       150 calls vs 5,000/mo Pro or 1,000/mo Enterprise allowance)
     Reads GOOGLE_PLACES_API_KEY from environment or ~/.config/secrets/.env.
  2) --source apify   (Uses APIFY_API_TOKEN / APIFY_TOKEN via compass~crawler-google-places;
                       incurs small Apify platform spend, requires explicit user OK first.)

Usage:
  python3 scripts/backfill_google_ratings.py --source google --dry-run
  python3 scripts/backfill_google_ratings.py --source google --apply
  python3 scripts/backfill_google_ratings.py --source google --apply --fill-phone
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
CACHE_PATH = ROOT / "cache" / "google_ratings_backfill.json"
SECRETS_ENV = Path.home() / ".config" / "secrets" / ".env"

PROSPECT_LINE_RE = re.compile(
    r'^(?P<indent>\s*)\{\s*id:\s*"(?P<id>prospect-[^"]+)"'
    r'.*?territory:\s*"(?P<territory>[^"]+)"'
    r'.*?name:\s*"(?P<name>(?:\\.|[^"\\])*)"'
    r'.*?lat:\s*(?P<lat>-?\d+(?:\.\d+)?),\s*lng:\s*(?P<lng>-?\d+(?:\.\d+)?)'
    r'.*?phone:\s*"(?P<phone>(?:\\.|[^"\\])*)"'
    r'.*?notes:\s*"(?P<notes>(?:\\.|[^"\\])*)"'
    r'.*$'
)


def load_secret(key_name: str) -> str:
    val = os.environ.get(key_name, "").strip()
    if val:
        return val
    if SECRETS_ENV.exists():
        for line in SECRETS_ENV.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == key_name:
                return v.strip().strip('"').strip("'")
    return ""


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def parse_prospects(html_text: str) -> list[dict]:
    items = []
    for lineno, line in enumerate(html_text.splitlines(), 1):
        m = PROSPECT_LINE_RE.match(line)
        if not m:
            continue
        items.append({
            "lineno": lineno,
            "id": m.group("id"),
            "territory": m.group("territory"),
            "name": m.group("name").replace('\\"', '"'),
            "lat": float(m.group("lat")),
            "lng": float(m.group("lng")),
            "phone": m.group("phone"),
            "notes": m.group("notes"),
        })
    return items


def query_google_places(item: dict, api_key: str, include_phone: bool) -> dict | None:
    url = "https://places.googleapis.com/v1/places:searchText"
    fields = [
        "places.displayName",
        "places.location",
        "places.rating",
        "places.userRatingCount",
    ]
    if include_phone:
        fields.append("places.internationalPhoneNumber")

    payload = {
        "textQuery": f"{item['name']} {item['territory']}",
        "maxResultCount": 3,
        "locationBias": {
            "circle": {
                "center": {"latitude": item["lat"], "longitude": item["lng"]},
                "radius": 25000.0,
            }
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Goog-Api-Key": api_key,
            "X-Goog-FieldMask": ",".join(fields),
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    candidates = data.get("places") or []
    best = None
    best_dist = 30.0
    for c in candidates:
        loc = c.get("location") or {}
        clat, clng = loc.get("latitude"), loc.get("longitude")
        if clat is None or clng is None:
            continue
        dist = haversine_km(item["lat"], item["lng"], float(clat), float(clng))
        if dist < best_dist and c.get("rating") is not None:
            best_dist = dist
            best = {
                "rating": round(float(c["rating"]), 1),
                "reviews": int(c.get("userRatingCount") or 0),
                "phone": str(c.get("internationalPhoneNumber") or "").strip(),
                "matchedName": (c.get("displayName") or {}).get("text", ""),
                "distKm": round(dist, 2),
                "source": "google",
            }
    return best


def query_apify_batch(items: list[dict], token: str) -> dict[str, dict]:
    """Run Apify compass~crawler-google-places synchronously for uncached items."""
    url = f"https://api.apify.com/v2/acts/compass~crawler-google-places/run-sync-get-dataset-items?token={token}"
    queries = [f"{it['name']} {it['territory']}" for it in items]
    payload = {
        "searchStringsArray": queries,
        "maxCrawledPlacesPerSearch": 1,
        "language": "en",
        "skipClosedPlaces": False,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        rows = json.loads(resp.read().decode("utf-8"))

    by_query: dict[str, dict] = {}
    for r in rows:
        q = str(r.get("searchString") or "").strip()
        if q and q not in by_query and r.get("totalScore") is not None:
            by_query[q] = r

    out: dict[str, dict] = {}
    for it in items:
        q = f"{it['name']} {it['territory']}"
        hit = by_query.get(q)
        if not hit:
            continue
        loc = hit.get("location") or {}
        clat, clng = loc.get("lat"), loc.get("lng")
        dist = haversine_km(it["lat"], it["lng"], float(clat), float(clng)) if (clat is not None and clng is not None) else 999.0
        if dist <= 30.0:
            out[it["id"]] = {
                "rating": round(float(hit["totalScore"]), 1),
                "reviews": int(hit.get("reviewsCount") or 0),
                "phone": str(hit.get("phone") or "").strip(),
                "matchedName": str(hit.get("title") or ""),
                "distKm": round(dist, 2),
                "source": "apify",
            }
    return out


def inject_google_tag(notes_escaped: str, rating: float, reviews: int) -> str:
    g_part = f"|G{rating:.1f}:{reviews}" if reviews > 0 else f"|G{rating:.1f}"
    m = re.match(
        r'^(\[(?:5-Star Spa|Luxury Mall|Perfumery / Retail|Duty-Free)(?:\|S[1-5])?(?:\|H[0-5])?)(?:\|G\d(?:\.\d+)?(?::\d+)?)?(\])(.*)$',
        notes_escaped,
    )
    if m:
        return f"{m.group(1)}{g_part}{m.group(2)}{m.group(3)}"
    return notes_escaped


def apply_cache_to_index(html_text: str, cache: dict[str, dict], fill_phone: bool) -> tuple[str, int]:
    lines = html_text.splitlines(keepends=True)
    updated = 0
    for idx, line in enumerate(lines):
        m = PROSPECT_LINE_RE.match(line.rstrip("\r\n"))
        if not m:
            continue
        pid = m.group("id")
        entry = cache.get(pid)
        if not entry or entry.get("rating") is None:
            continue
        old_notes = m.group("notes")
        new_notes = inject_google_tag(old_notes, float(entry["rating"]), int(entry.get("reviews") or 0))
        new_line = line
        if new_notes != old_notes:
            new_line = new_line.replace(f'notes: "{old_notes}"', f'notes: "{new_notes}"', 1)
        if fill_phone and not m.group("phone") and entry.get("phone"):
            safe_phone = entry["phone"].replace('"', "")
            new_line = new_line.replace('phone: ""', f'phone: "{safe_phone}"', 1)
        if new_line != line:
            lines[idx] = new_line
            updated += 1
    return "".join(lines), updated


def main() -> int:
    ap = argparse.ArgumentParser(description="Backfill Google Ratings onto the 150 Target Partners in index.html")
    ap.add_argument("--source", choices=["google", "apify"], default="google")
    ap.add_argument("--apply", action="store_true", help="Write matched ratings into index.html")
    ap.add_argument("--fill-phone", action="store_true", help="Also fill empty phone fields from Google Places")
    ap.add_argument("--limit", type=int, default=0, help="Limit lookups (0 = all 150)")
    ap.add_argument("--dry-run", action="store_true", help="Parse and print count without calling any API")
    args = ap.parse_args()

    html_text = INDEX_HTML.read_text(encoding="utf-8")
    prospects = parse_prospects(html_text)
    print(f"Found {len(prospects)} curated Target Partners in index.html")

    if args.dry_run:
        print(f"Dry run complete. Ready to enrich {args.limit or len(prospects)} partners via --source {args.source}.")
        return 0

    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    cache: dict[str, dict] = json.loads(CACHE_PATH.read_text(encoding="utf-8")) if CACHE_PATH.exists() else {}

    todo = [p for p in prospects if p["id"] not in cache]
    if args.limit > 0:
        todo = todo[: args.limit]

    if todo:
        if args.source == "google":
            api_key = load_secret("GOOGLE_PLACES_API_KEY")
            if not api_key:
                print("ERROR: GOOGLE_PLACES_API_KEY not found in env or ~/.config/secrets/.env", file=sys.stderr)
                return 2
            print(f"Fetching {len(todo)} partners via Google Places API (New)...")
            for i, it in enumerate(todo, 1):
                try:
                    hit = query_google_places(it, api_key, include_phone=args.fill_phone)
                    cache[it["id"]] = hit or {"rating": None, "reviews": 0, "source": "google"}
                    status = f"G {hit['rating']} ({hit['reviews']}) [{hit['distKm']} km]" if hit else "no close match"
                    print(f"  [{i}/{len(todo)}] {it['name']} ({it['territory']}): {status}")
                except urllib.error.HTTPError as exc:
                    print(f"  [{i}/{len(todo)}] HTTP {exc.code} for {it['id']}: {exc.reason}", file=sys.stderr)
                    if exc.code in (401, 403):
                        break
                except Exception as exc:
                    print(f"  [{i}/{len(todo)}] Error for {it['id']}: {exc}", file=sys.stderr)
                if i % 10 == 0:
                    CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
                time.sleep(0.08)
            CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
        else:
            token = load_secret("APIFY_API_TOKEN") or load_secret("APIFY_TOKEN")
            if not token:
                print("ERROR: APIFY_API_TOKEN not found in env or ~/.config/secrets/.env", file=sys.stderr)
                return 2
            print(f"Fetching {len(todo)} partners via Apify compass~crawler-google-places...")
            batch_hits = query_apify_batch(todo, token)
            for it in todo:
                cache[it["id"]] = batch_hits.get(it["id"]) or {"rating": None, "reviews": 0, "source": "apify"}
            CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

    matched = sum(1 for v in cache.values() if v.get("rating") is not None)
    print(f"Cache holds {matched}/{len(prospects)} partners with Google ratings ({CACHE_PATH}).")

    if args.apply:
        new_html, count = apply_cache_to_index(html_text, cache, fill_phone=args.fill_phone)
        INDEX_HTML.write_text(new_html, encoding="utf-8")
        print(f"Updated {count} partner rows in {INDEX_HTML}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
