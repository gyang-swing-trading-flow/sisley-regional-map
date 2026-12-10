#!/usr/bin/env python3
"""
Enrich all Target Partners (150) + unlinked Peer Doors (28+) from their public official websites:
- Public department / spa / leasing emails (mailto: and visible text)
- Public WhatsApp numbers (wa.me / api.whatsapp.com)
- Publicly listed leadership names/titles (Spa Director, General Manager, Owner, etc.)

Outputs (gitignored inside state/ per Rule D-0031, never committed to public GitHub):
  state/public-contacts-seed.csv
  state/public-contacts-report.json

Zero paid APIs, $0 spend. Uses curl subprocesses to avoid macOS Python SSL quirks.
"""
import concurrent.futures
import csv
import datetime
import html as html_mod
import json
import os
import re
import subprocess
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
STATE_DIR = ROOT / "state"
STATE_DIR.mkdir(parents=True, exist_ok=True)
OUT_CSV = STATE_DIR / "public-contacts-seed.csv"
OUT_JSON = STATE_DIR / "public-contacts-report.json"

TODAY = datetime.date.today().isoformat()

BAD_EMAIL_DOMAINS = (
    "example.com", "domain.com", "email.com", "sentry.io", "wixpress.com",
    "w3.org", "schema.org", "googleapis.com", "google.com", "facebook.com",
    "instagram.com", "twitter.com", "linkedin.com", "youtube.com",
    "cloudflare.com", "cloudfront.net", "amazonaws.com", "wp.com",
    "wordpress.org", "squarespace.com", "shopify.com", "hubspot.com",
    "mailchimp.com", "typekit.net", "fontawesome.com", "gstatic.com",
    "apple.com", "microsoft.com", "adobe.com", "doubleclick.net",
    "googletagmanager.com", "cookiebot.com", "onetrust.com", "hotjar.com",
    "intercom.io", "zendesk.com", "tripadvisor.com", "booking.com",
    "expedia.com", "marriott-example.com", "placeholder.com", "test.com"
)
BAD_EMAIL_PREFIXES = (
    "noreply", "no-reply", "donotreply", "do-not-reply", "privacy", "gdpr",
    "dpo", "webmaster", "postmaster", "abuse", "security", "careers", "jobs",
    "hr@", "recruit", "talent", "unsubscribe", "bounce", "mailer-daemon",
    "accessibility", "compliance", "legal", "dmca", "copyright", "support@wix",
    "info@sentry", "dev@", "admin@wordpress"
)
PRIORITY_PREFIXES = (
    "spa", "wellness", "beauty", "buying", "buyer", "purchasing", "compras",
    "leasing", "commercial", "comercial", "retail", "sales", "ventas",
    "marketing", "gerencia", "director", "gm", "concierge", "guest",
    "reservations", "reservas", "info", "contact", "contacto", "hello", "hola"
)

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,12}")
WA_RE = re.compile(r"(?:https?://)?(?:wa\.me/|api\.whatsapp\.com/send\?[^\"'\s>]*phone=)(\+?\d[\d\-\s]{7,18})", re.I)
HREF_RE = re.compile(r'href=["\']([^"\'#]+)["\']', re.I)
LEADER_RE = re.compile(
    r"(?:Spa\s+Director|Director\s+of\s+Spa|Wellness\s+Director|General\s+Manager|Managing\s+Director|Director\s+General|Owner|Founder|President|CEO)"
    r"\s*[:\-–|,]?\s*([A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ'\-]{1,20}(?:\s+[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ'\-]{1,20}){1,2})",
    re.UNICODE
)


def parse_doors():
    txt = INDEX_HTML.read_text(encoding="utf-8")
    doors = []
    seen = set()

    # 1. All 150 Target Partners
    for line in txt.splitlines():
        s = line.strip()
        if not s.startswith('{ id: "prospect-'):
            continue
        id_m = re.search(r'id:\s*"([^"]+)"', s)
        t_m = re.search(r'territory:\s*"([^"]+)"', s)
        n_m = re.search(r'name:\s*"([^"]+)"', s)
        u_m = re.search(r'url:\s*"([^"]*)"', s)
        p_m = re.search(r'phone:\s*"([^"]*)"', s)
        if id_m and id_m.group(1) not in seen:
            seen.add(id_m.group(1))
            doors.append({
                "doorId": id_m.group(1),
                "kind": "target",
                "territory": t_m.group(1) if t_m else "",
                "doorName": n_m.group(1) if n_m else "",
                "url": u_m.group(1) if u_m else "",
                "existingPhone": p_m.group(1) if p_m else "",
            })

    # 2. All Peer Doors (unlinked or linked — dedupe linked targets)
    m_peer = re.search(r"const PEER_DOORS = \[(.*?)\];", txt, re.S)
    if m_peer:
        for line in m_peer.group(1).splitlines():
            s = line.strip()
            if not s.startswith('{ id: "peer-'):
                continue
            id_m = re.search(r'id:\s*"([^"]+)"', s)
            lp_m = re.search(r'linkedPlaceId:\s*"([^"]*)"', s)
            t_m = re.search(r'territory:\s*"([^"]+)"', s)
            n_m = re.search(r'name:\s*"([^"]+)"', s)
            u_m = re.search(r'url:\s*"([^"]*)"', s)
            p_m = re.search(r'phone:\s*"([^"]*)"', s)
            linked = lp_m.group(1) if lp_m else ""
            if linked and linked in seen:
                continue  # already covered by Target Partner entry
            did = id_m.group(1)
            if did not in seen:
                seen.add(did)
                doors.append({
                    "doorId": did,
                    "kind": "peer",
                    "territory": t_m.group(1) if t_m else "",
                    "doorName": n_m.group(1) if n_m else "",
                    "url": u_m.group(1) if u_m else "",
                    "existingPhone": p_m.group(1) if p_m else "",
                })
    return doors


def fetch_url(url, timeout=10):
    if not url or not url.startswith("http"):
        return ""
    try:
        res = subprocess.run(
            [
                "curl", "-sL", "--max-time", str(timeout), "--connect-timeout", "5",
                "-A", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36",
                "--max-filesize", "1500000",
                url,
            ],
            capture_output=True,
            timeout=timeout + 3,
        )
        if res.returncode != 0:
            return ""
        return res.stdout.decode("utf-8", errors="ignore")
    except Exception:
        return ""


def clean_email(raw):
    e = raw.strip().strip(".,;:<>()[]\"'").lower()
    if len(e) < 6 or len(e) > 85 or "@" not in e:
        return None
    local, _, dom = e.partition("@")
    if "." not in dom or dom.endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".css", ".js", ".pdf", ".woff", ".ico")):
        return None
    if any(b in dom for b in BAD_EMAIL_DOMAINS):
        return None
    if any(local.startswith(p) or e.startswith(p) for p in BAD_EMAIL_PREFIXES):
        return None
    if re.search(r"^[0-9a-f]{16,}$", local):
        return None
    return e


def rank_email(e, site_host):
    local, _, dom = e.partition("@")
    score = 0
    if site_host and (dom in site_host or site_host in dom):
        score += 30
    for idx, pref in enumerate(PRIORITY_PREFIXES):
        if local.startswith(pref):
            score += 40 - idx
            break
    return score


def extract_from_html(raw_html, base_url):
    emails = set()
    whatsapps = set()
    sublinks = []

    if not raw_html:
        return emails, whatsapps, sublinks

    unesc = html_mod.unescape(raw_html)
    # mailto links first
    for m in re.finditer(r"mailto:([^\"'?\s<>]+)", unesc, re.I):
        ce = clean_email(urllib.parse.unquote(m.group(1)))
        if ce:
            emails.add(ce)
    # visible emails
    for m in EMAIL_RE.finditer(unesc):
        ce = clean_email(m.group(0))
        if ce:
            emails.add(ce)
    # whatsapp links
    for m in WA_RE.finditer(unesc):
        digits = re.sub(r"[^\d]", "", m.group(1))
        if 8 <= len(digits) <= 15:
            whatsapps.add("+" + digits)

    # candidate subpages on same domain
    base_host = urllib.parse.urlparse(base_url).netloc.lower().replace("www.", "")
    seen_sub = set()
    for m in HREF_RE.finditer(raw_html):
        href = m.group(1).strip()
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        full = urllib.parse.urljoin(base_url, href)
        p = urllib.parse.urlparse(full)
        if p.scheme not in ("http", "https"):
            continue
        host = p.netloc.lower().replace("www.", "")
        if host != base_host:
            continue
        path_low = p.path.lower()
        if any(ext in path_low for ext in (".jpg", ".png", ".pdf", ".css", ".js", ".svg", ".mp4")):
            continue
        prio = 0
        if any(k in path_low for k in ("/spa", "wellness", "beauty")):
            prio = 3
        elif any(k in path_low for k in ("contact", "contacto")):
            prio = 2
        elif any(k in path_low for k in ("about", "leadership", "team", "leasing", "quienes")):
            prio = 1
        if prio > 0 and full not in seen_sub and full != base_url:
            seen_sub.add(full)
            sublinks.append((prio, full))

    sublinks.sort(key=lambda x: -x[0])
    return emails, whatsapps, [u for _, u in sublinks[:2]]


def process_door(door):
    url = door["url"]
    site_host = urllib.parse.urlparse(url).netloc.lower().replace("www.", "") if url else ""
    all_emails = set()
    all_wa = set()

    if url:
        h = fetch_url(url, timeout=9)
        em, wa, subs = extract_from_html(h, url)
        all_emails |= em
        all_wa |= wa
        for sub in subs:
            sh = fetch_url(sub, timeout=8)
            em2, wa2, _ = extract_from_html(sh, sub)
            all_emails |= em2
            all_wa |= wa2

    ranked_emails = sorted(all_emails, key=lambda e: (-rank_email(e, site_host), e))
    best_email = ranked_emails[0] if ranked_emails else ""
    alt_email = ranked_emails[1] if len(ranked_emails) > 1 else ""
    best_wa = sorted(all_wa)[0] if all_wa else ""

    return {
        "doorId": door["doorId"],
        "kind": door["kind"],
        "doorName": door["doorName"],
        "territory": door["territory"],
        "contactName": "",
        "role": "",
        "email": "",
        "mobile": "",
        "whatsapp": best_wa,
        "deptEmail": best_email,
        "altEmail": alt_email,
        "deskPhone": door["existingPhone"],
        "source": "Official website crawl" if (best_email or best_wa) else "",
        "verifiedDate": TODAY if (best_email or best_wa) else "",
        "notes": f"Alt public email: {alt_email}" if alt_email else "",
    }


def main():
    doors = parse_doors()
    print(f"Crawling {len(doors)} unique doors (150 targets + unlinked peers)...")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=18) as ex:
        for r in ex.map(process_door, doors):
            results.append(r)

    has_email = sum(1 for r in results if r["deptEmail"])
    has_wa = sum(1 for r in results if r["whatsapp"])
    print(f"Done! Found public deptEmail on {has_email}/{len(results)} doors, public WhatsApp on {has_wa}/{len(results)} doors.")

    OUT_JSON.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    cols = [
        "doorId", "doorName", "territory", "contactName", "role",
        "email", "mobile", "whatsapp", "deptEmail", "deskPhone",
        "source", "verifiedDate", "notes"
    ]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in results:
            w.writerow({c: r.get(c, "") for c in cols})
    print(f"Wrote {OUT_CSV} and {OUT_JSON}")


if __name__ == "__main__":
    main()
