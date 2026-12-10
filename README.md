# Sisley Atlas Alizés

Interactive regional expansion atlas for Sisley Paris across the Caribbean, Central America, and Northern South America, built for WhatsApp sharing and backed by a live Google Sheet.

- **Live App (GitHub Pages):** https://gyang-swing-trading-flow.github.io/sisley-regional-map/
- **Primary App File:** `index.html` (self-contained HTML/CSS/JS with Leaflet + official inline Sisley Paris vector SVG logo)
- **Live Database Backend:** `google-apps-script.gs` (deployed to the `Sisley locations` Google Sheet: `Places` tab + passcode-gated private `Contacts` tab)

## Views Included
- **Market Potential (default):** 32 territories indexed to the Martinique and Guadeloupe average (`MQ/GP = 100`), with 4 strategy presets, customizable scoring weights, editable status/field notes, and quick jump to each territory's target partners.
- **Target Partners:** 150 curated B2B prospects (5 per expansion territory across 30 territories) with official website links, 149/150 backfilled Google Ratings + review counts and 145 phone numbers, 1 to 5 star Analyst Fit ratings, live 1 to 5 heart user ratings, inline outreach stages, always-visible 1-click **Hunt Presets**, collapsible **Multi-Door Operator Groups** roll-up (12 groups, 42 doors), 49-door `PARTNER_INTEL` overlay (current spa brands + wallet tier + open-slot tags), 1-click **`Find Buyer`** LinkedIn links, passcode-gated **Private Contacts Vault** (Owner/GM/Spa Director names, emails, mobiles, WhatsApp + CSV import), active filter highlights, structured visual tooltips on `Fit`, `My Pick`, and `G` signals, and WhatsApp / printable 1-page PDF shortlist export.
- **Peer Radar (4th View):** 50 verified authorized doors across 22 territories for Sisley's Top 8 ultra-prestige peers (`La Prairie`, `La Mer`, `Guerlain`, `Valmont`, `Clé de Peau Beauté`, `Biologique Recherche`, `Natura Bissé`, `Augustinus Bader`), with a Golden Doors map layer, `Sisley Paris` pills beside overlapping peers + 1-click `Sisley + Peer Overlap` chip, collapsible **Territory x Peer Brand Matrix**, Private Contacts Vault access, and 1-click `+ Add to Target Partners` promotion. Full 24-brand rubric lives in `PEER_COMPETITORS.md`.
- **Store Map:** 44 existing Sisley Paris boutiques, spas, authorized retailers, airport duty-free counters, and no-store coverage gaps, with live Add/Edit/Delete, Google Places API (New) Quick Lookup + Google Maps URL parser, Territory autosuggest, map pin picker, and KML/CSV/JSON exports.

## Data & Sync Notes for Agents
- **Partner metadata header in `notes`:** `[Channel|S<1-5>|H<0-5>|G<rating>:<reviews>] <cleanNotes>` (backward-compatible with existing 13-column `Places` Google Sheet; zero Apps Script redeploy required).
- **Private Contacts Vault (Zero PII in GitHub):** Owner/GM/Spa Director names, emails, mobiles, and WhatsApp numbers live strictly outside public Git (`state/public-contacts-seed.csv`, gitignored, generated via `scripts/enrich_public_contacts.py`) and sync into the passcode-gated `Contacts` tab in `google-apps-script.gs` (with AES-256-GCM local browser vault fallback + 1-click CSV import for seed or Apollo/Hunter/Lusha exports).
- **Safe Sheet merge:** `enrichWithSeedGoogleRatings()` runs inside `applyDeltaToDefaults()` and `pullFromSheet()` so live Sheet rows inherit seed Google ratings and missing phones without overwriting live hearts, stages, or field notes.
- **Google Places API (New) key:** Stored per browser in `localStorage` (`sisley_regional_map_gplaces_key_v1`) or optionally embedded in `DEFAULT_GOOGLE_PLACES_KEY`, loaded via Google Maps JS SDK (`importLibrary("places")`, `AutocompleteSuggestion`, `AutocompleteSessionToken`, `Place.fetchFields`).

## Local Checks & Scripts
This project uses **system-forge** (`agent-system/`):

```bash
# Validate index.html (JS syntax, DOM IDs, zero serif fonts, zero em dashes, zero vh units)
python3 scripts/validate_atlas.py

# Run scripted project checks (logged to agent-system/checks-log.md)
python3 agent-system/tools/forge.py check

# Backfill Google Ratings & phones for the 150 Target Partners (Google Places New or Apify)
python3 scripts/backfill_google_ratings.py --source google --dry-run
python3 scripts/backfill_google_ratings.py --source apify --apply --fill-phone

# Rebuild agent adapters after editing agent-system/
python3 agent-system/tools/forge.py build

# Run structural health audit on the agent system
python3 agent-system/tools/forge.py audit

# Open live status board on http://localhost:8769/status-page/
python3 agent-system/tools/forge.py serve
```
