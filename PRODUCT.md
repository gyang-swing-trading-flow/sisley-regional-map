# Sisley Atlas Alizés: Product Brief

## Audience & Purpose
- **Primary user:** A single non-technical regional Sisley Paris operator already active in **Martinique** and **Guadeloupe**.
- **Core job:** Discover and prioritize new luxury beauty expansion territories across the **Caribbean / West Indies, Central America, and Northern South America**, evaluate curated B2B target partners (perfumeries, luxury malls, duty-free hubs, and 5-star hotel spas), and maintain a live directory of existing Sisley doors and coverage gaps.
- **Delivery channel:** A single zero-install HTTPS web app hosted on GitHub Pages (`https://gyang-swing-trading-flow.github.io/sisley-regional-map/`), shared over WhatsApp, and backed by a live Google Sheet (`Sisley locations`, `Places` tab) via Google Apps Script.

## Core Views
1. **Market Potential (default):** 32 territories indexed to the Martinique and Guadeloupe average (`MQ/GP = 100`) using 5 pillars (Local Wealth Pool, Luxury Tourism & Spas, Peer Luxury Brands, Access from MQ/GP, and Untapped Market Bonus), with 4 strategy presets, editable territory status/notes, and direct jump buttons into each territory's 5 target partners.
2. **Target Partners:** 150 curated B2B prospects (5 per non-home territory across 30 territories) with verified official `https://` website links, 149/150 backfilled live Google Ratings + review counts and 145 phone numbers (via `scripts/backfill_google_ratings.py`), calibrated `1 to 5` gold Analyst Fit stars, interactive `0 to 5` user Heart ratings synced live via `[Channel|S#|H#|G<rating>:<reviews>]` metadata, inline outreach stage selector (`To Research`, `Contacted`, `In Talks`, `Partnered`), Search/Territory/Sort (including `Google Rating` & `Google Reviews`)/Rating/Type/Stage filters, structured visual tooltips on `Fit`, `My Pick`, and `G` signals, and a Share Shortlist modal (WhatsApp text + printable 1-page PDF).
3. **Store Map:** 44 mapped store and coverage-gap entries (official boutiques/spas, confirmed retailers, airport duty-free counters, call-ahead/online options, and no-store gaps) with full Add, Edit, Delete (Undo), address geocoding, map pin picker, and KML/CSV/JSON exports tucked inside `Advanced tools`.

## Navigation & Entry Workflows
- **One-Click Map Return (`<- Back` | `Full Map`):** Floating top-right on-map pill with 15-step state history (view, filters, active subregion chip, map center/zoom), `Esc` & phone swipe-back support, and pixel-locked scroll preservation (never scrolls the page away when clicking `<- Back`).
- **Add / Edit Quick Lookup:** Top search bar powered by **Google Places API (New)** (`Maps JS SDK`: `AutocompleteSuggestion` + `AutocompleteSessionToken` + `Place.fetchFields`) plus direct **Google Maps URL paste parsing**, auto-filling Name, Territory, Address, Lat/Lng, Phone, Website, Google Rating, and Review Count with live duplicate detection. API key is configured in `Advanced tools -> Google Places Key` (browser `localStorage` key `sisley_regional_map_gplaces_key_v1` or optional `DEFAULT_GOOGLE_PLACES_KEY`) and verified with a live test request before showing green `Google Places live`.
- **Territory / Country Autosuggest:** Custom combobox covering all 32 canonical territories + 6 extra Caribbean islands + shorthand/city aliases (`St Barts`, `DR`, `SXM`, `BVI`, `Guyane`, etc.) with Chrome personal address autofill suppressed across all modal fields.

## Non-Negotiable Product Rules
- **Non-technical ergonomics:** Technical controls (Google Sheet sync, Google Places Key, KML/CSV/JSON exports, Reset Defaults) stay inside the collapsed `Advanced tools` drawer. Every action button carries a plain-English tooltip and a built-in Help modal explains how to read scores, edit entries, and share.
- **Terminology:** Always use **Untapped Markets** / **Untapped Market** in visible copy (never `White Space`).
- **Live data safety:** Never overwrite operator-entered hearts, outreach stages, field notes, or custom entries in the live Google Sheet without merging first. `enrichWithSeedGoogleRatings()` inherits backfilled seed Google ratings and missing phones on `pullFromSheet()` and local deltas without touching live Sheet rows.
