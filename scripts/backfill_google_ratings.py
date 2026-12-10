#!/usr/bin/env python3
"""One-time Google Rating & review-count backfill for the 150 curated Target Partners.

Supports two data sources:
  1) --source google  (Google Places API (New) Text Search; 150 calls = $0 within free tier)
  2) --source apify   (Apify compass~crawler-google-places async run; ~$0.60 within $5/mo free tier)

Uses curl for HTTPS requests to avoid macOS Python.org SSL cert store issues.
Caches results in <project>/cache/google_ratings_backfill.json (gitignored).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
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
    r'.*?address:\s*"(?P<address>(?:\\.|[^"\\])*)"'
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


def curl_json(url: str, method: str = "GET", headers: dict[str, str] | None = None, payload: dict | None = None, timeout: int = 45) -> dict | list:
    cmd = ["curl", "-sS", "--fail-with-body", "--max-time", str(timeout), "-X", method, url]
    for k, v in (headers or {}).items():
        cmd += ["-H", f"{k}: {v}"]
    stdin_data = None
    if payload is not None:
        cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
        stdin_data = json.dumps(payload)
    proc = subprocess.run(cmd, input=stdin_data, text=True, capture_output=True)
    if proc.returncode != 0:
        err_msg = (proc.stdout or proc.stderr or f"curl exit {proc.returncode}")[:400]
        raise RuntimeError(err_msg)
    return json.loads(proc.stdout)


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def clean_search_query(name: str, territory: str, address: str = "", broad: bool = False) -> str:
    # Strip trailing editorial parentheticals like "(Bay Street & Resort Boutiques)" for cleaner Maps hits
    base = re.sub(r"\s*\([^)]*\)\s*", " ", name).strip()
    base = re.sub(r"\s+", " ", base)
    terr = re.sub(r"\s*\([^)]*\)\s*", "", territory).strip()
    if broad:
        # Use city/street clue from address when first query missed
        addr_clean = re.sub(r"\s*\([^)]*\)\s*", " ", address).strip()
        short_addr = ", ".join([p.strip() for p in addr_clean.split(",")[-2:] if p.strip()])
        return f"{base}, {short_addr or terr}"
    return f"{base}, {terr}"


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
            "address": m.group("address").replace('\\"', '"'),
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
        "textQuery": clean_search_query(item["name"], item["territory"]),
        "maxResultCount": 3,
        "locationBias": {
            "circle": {
                "center": {"latitude": item["lat"], "longitude": item["lng"]},
                "radius": 30000.0,
            }
        },
    }
    data = curl_json(
        url,
        method="POST",
        headers={"X-Goog-Api-Key": api_key, "X-Goog-FieldMask": ",".join(fields)},
        payload=payload,
        timeout=20,
    )
    candidates = data.get("places") or []
    best = None
    best_dist = 60.0
    for c in candidates:
        loc = c.get("location") or {}
        clat, clng = loc.get("latitude"), loc.get("longitude")
        if clat is None or clng is None or c.get("rating") is None:
            continue
        dist = haversine_km(item["lat"], item["lng"], float(clat), float(clng))
        if dist < best_dist:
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


def run_apify_async(items: list[dict], token: str, broad: bool = False) -> dict[str, dict]:
    """Start compass~crawler-google-places async run, poll until done, and match results."""
    query_by_id = {it["id"]: clean_search_query(it["name"], it["territory"], it["address"], broad=broad) for it in items}
    queries = list(dict.fromkeys(query_by_id.values()))
    payload = {
        "searchStringsArray": queries,
        "maxCrawledPlacesPerSearch": 1,
        "language": "en",
        "maxReviews": 0,
        "maxImages": 0,
        "scrapeContacts": False,
        "scrapeDirectories": False,
        "skipClosedPlaces": False,
    }
    headers = {"Authorization": f"Bearer {token}"}
    start_resp = curl_json(
        "https://api.apify.com/v2/acts/compass~crawler-google-places/runs",
        method="POST",
        headers=headers,
        payload=payload,
        timeout=30,
    )
    run_data = start_resp["data"]
    run_id = run_data["id"]
    dataset_id = run_data["defaultDatasetId"]
    print(f"Started Apify run {run_id} for {len(queries)} queries (dataset {dataset_id})...", flush=True)

    while True:
        time.sleep(5)
        st = curl_json(f"https://api.apify.com/v2/actor-runs/{run_id}", headers=headers, timeout=20)["data"]
        status = st.get("status")
        usage = st.get("usageTotalUsd")
        print(f"  Apify run {run_id}: status={status} usageUsd={usage}", flush=True)
        if status == "SUCCEEDED":
            break
        if status in ("FAILED", "ABORTED", "TIMED-OUT"):
            raise RuntimeError(f"Apify run {run_id} ended with status={status}")

    rows = curl_json(
        f"https://api.apify.com/v2/datasets/{dataset_id}/items?clean=true&format=json&limit=1000",
        headers=headers,
        timeout=60,
    )
    print(f"Fetched {len(rows)} dataset items from Apify.", flush=True)

    by_query: dict[str, list[dict]] = {}
    for r in rows:
        q = str(r.get("searchString") or "").strip()
        if q:
            by_query.setdefault(q, []).append(r)

    out: dict[str, dict] = {}
    for it in items:
        q = query_by_id[it["id"]]
        cands = by_query.get(q, [])
        best = None
        best_dist = 80.0
        for hit in cands:
            score = hit.get("totalScore")
            if score is None:
                continue
            loc = hit.get("location") or {}
            clat, clng = loc.get("lat"), loc.get("lng")
            if clat is None or clng is None:
                continue
            dist = haversine_km(it["lat"], it["lng"], float(clat), float(clng))
            if dist < best_dist:
                best_dist = dist
                best = {
                    "rating": round(float(score), 1),
                    "reviews": int(hit.get("reviewsCount") or 0),
                    "phone": str(hit.get("phone") or "").strip(),
                    "matchedName": str(hit.get("title") or ""),
                    "distKm": round(dist, 2),
                    "source": "apify",
                }
        if best:
            out[it["id"]] = best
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


def apply_cache_to_index(html_text: str, cache: dict[str, dict], fill_phone: bool) -> tuple[str, int, int]:
    lines = html_text.splitlines(keepends=True)
    updated_ratings = 0
    updated_phones = 0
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
            updated_ratings += 1
        if fill_phone and not m.group("phone") and entry.get("phone"):
            safe_phone = entry["phone"].replace('"', "").replace("\\", "")
            new_line = new_line.replace('phone: ""', f'phone: "{safe_phone}"', 1)
            updated_phones += 1
        if new_line != line:
            lines[idx] = new_line
    return "".join(lines), updated_ratings, updated_phones


def main() -> int:
    ap = argparse.ArgumentParser(description="Backfill Google Ratings onto the 150 Target Partners in index.html")
    ap.add_argument("--source", choices=["google", "apify"], default="apify")
    ap.add_argument("--apply", action="store_true", help="Write matched ratings into index.html")
    ap.add_argument("--fill-phone", action="store_true", help="Also fill empty phone fields from fetched results")
    ap.add_argument("--retry-misses", action="store_true", help="Retry cached misses with broader address-assisted query")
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

    if args.retry_misses:
        todo = [p for p in prospects if (p["id"] not in cache or cache[p["id"]].get("rating") is None)]
    else:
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
                    print(f"  [{i}/{len(todo)}] {it['name']} ({it['territory']}): {status}", flush=True)
                except Exception as exc:
                    print(f"  [{i}/{len(todo)}] Error for {it['id']}: {exc}", file=sys.stderr, flush=True)
                if i % 10 == 0:
                    CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
                time.sleep(0.08)
            CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
        else:
            token = load_secret("APIFY_API_TOKEN") or load_secret("APIFY_TOKEN")
            if not token:
                print("ERROR: APIFY_API_TOKEN not found in env or ~/.config/secrets/.env", file=sys.stderr)
                return 2
            batch_hits = run_apify_async(todo, token, broad=args.retry_misses)
            for it in todo:
                if it["id"] in batch_hits:
                    cache[it["id"]] = batch_hits[it["id"]]
                elif it["id"] not in cache:
                    cache[it["id"]] = {"rating": None, "reviews": 0, "source": "apify"}
            CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")

    matched = sum(1 for v in cache.values() if v.get("rating") is not None)
    print(f"Cache holds {matched}/{len(prospects)} partners with Google ratings ({CACHE_PATH}).")

    if args.apply:
        new_html, r_cnt, p_cnt = apply_cache_to_index(html_text, cache, fill_phone=args.fill_phone)
        INDEX_HTML.write_text(new_html, encoding="utf-8")
        print(f"Updated {r_cnt} partner ratings and {p_cnt} phones in {INDEX_HTML}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
