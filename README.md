# Sisley Atlas Alizés

Interactive regional expansion atlas for Sisley Paris across the Caribbean, Central America, and Northern South America, built for WhatsApp sharing and backed by a live Google Sheet.

- **Live App (GitHub Pages):** https://gyang-swing-trading-flow.github.io/sisley-regional-map/
- **Primary App File:** `index.html` (self-contained HTML/CSS/JS with Leaflet + official inline Sisley Paris vector SVG logo)
- **Live Database Backend:** `google-apps-script.gs` (deployed to the `Sisley locations` Google Sheet: `Places` tab + passcode-gated private `Contacts` tab)

## Views Included
- **Market Potential (default):** 32 territories indexed to the Martinique and Guadeloupe average (`MQ/GP = 100`), with 4 strategy presets, customizable scoring weights, editable status/field notes, and quick jump to each territory's target partners.
- **Target Partners:** 150 curated B2B prospects (5 per expansion territory across 30 territories) with official website links, framed door logos with monogram fallback plus `180ms` hover peek and click Lightbox (`D-021`, `D-024`), 149/150 backfilled Google Ratings + review counts and 145 phone numbers, 1 to 5 star Analyst Fit ratings, live 1 to 5 heart user ratings, inline outreach stages, always-visible 1-click **Hunt Presets**, collapsible **Multi-Door Operator Groups** roll-up (12 groups, 42 doors), 49-door `PARTNER_INTEL` overlay (current spa brands + wallet tier + open-slot tags), 1-click **`Find Buyer`** LinkedIn links, segmented **`Cards | List`** switch with compact sortable triage table and **`Partner Dossier` Stepper Modal** (`<- Prev / Next ->` + keyboard arrows, `D-019`), passcode-gated **Private Contacts Vault** with circular contact portraits, `Cmd+V`/upload `220x220` compression, hover peek and full Portrait Lightbox (`D-014`, `D-015`, `D-022`), structured visual tooltips on `Fit`, `My Pick`, and `G` signals, and WhatsApp / printable 1-page PDF shortlist export.
- **Peer Radar (4th View):** 50 verified authorized doors across 22 territories for Sisley's Top 8 ultra-prestige peers (`La Prairie`, `La Mer`, `Guerlain`, `Valmont`, `Clé de Peau Beauté`, `Biologique Recherche`, `Natura Bissé`, `Augustinus Bader`), marked with a dedicated radar SVG icon on the `Peer Radar` tab and lead `Golden Doors` KPI watermark (`D-029`), with verified Puerto Rico Sephora / Sisley USA channel notes folded cleanly into `Plaza Las Américas` without duplicating pins or adding un-pitchable US chains (`D-030`), a Golden Doors map layer, **Multi-Select Brand Bar with `Overlap | Combined` Venn Switch & Full Sisley Store Overlay** (`Sisley Paris` + all 8 peers: explicit Venn diagram SVGs for `Overlap` AND intersection vs `Combined` OR union overlaying all physical Sisley-only stores in blue vs violet Both vs emerald/amber Peer-only with dynamic 3-color Venn legend, footprint breakdown strip, Sticky Dock mirror, and live Matrix highlighting, `D-025`, `D-033`, `D-034`), mirrored **`Cards | List`** toggle + **`Peer Door Dossier` Stepper Modal** (`D-020`), framed door logos with Hover Peek & Lightbox (`D-021`, `D-024`), collapsible **Territory x Peer Brand Matrix**, Private Contacts Vault access, and 1-click `+ Add to Target Partners` promotion. Full 24-brand rubric lives in `PEER_COMPETITORS.md`.
- **Map Glass HUD (`D-035`):** top-right frosted plaques under `Back | Full Map` with live brand wordmarks (Peer Radar selection + Overlap/Combined Venn icon) and inline SVG territory flags (single territory with name, or region chip flags with codes, max 4 + `+N`), hidden when unfiltered; built by `renderMapContextHud()` and refreshed from `syncMapReturnBar()`, `syncMapLayerMode()`, `renderPeerBrandChips()` and resize. `D-039`: a third `.map-hud-count` plaque mirrors `#partnerListReadout` / `#peerListReadout` via a `MutationObserver`, so the map and the list readout never disagree.
- **Multi-select territory filter (`D-036`):** `.terr-ms` checkbox panel for `partnerTerritoryFilter` / `peerTerritoryFilter`. State stays a string (`"all"` or names joined by `|`, helpers `terrListOf` / `terrValueOf` / `terrHas` / `terrLabelOf`), so nav snapshots, profiles and `#view=` links keep working and old single-territory links still load. Live render on each tick, one Back snapshot per panel session, `flyToTerritories()` fit on close. `D-037`: rows show the territory flag (`terrMsFlagHtml()` reusing the HUD SVG flags) and spelled-out counts/Index (`terrMsMetaHtml()`), plus an Index legend.
- **Icon sort menu (`D-038`):** `initSortMenu('partner'|'peer')` wraps `#partnerSortSelect` / `#peerSortSelect` in a `.sort-ms` button + listbox with per-value SVG icons (`SORT_MS_ICONS`), a `SORT BY` heading and no `Sort:` prefix; the select's `value` setter is wrapped so presets, profiles and resets keep the button in sync, and picks dispatch the select's existing `change` handler.
- **Store Map:** 44 existing Sisley Paris boutiques, spas, authorized retailers, airport duty-free counters, and no-store coverage gaps, with live Add/Edit/Delete, Google Places API (New) Quick Lookup + Google Maps URL parser, Territory autosuggest, map pin picker, and KML/CSV/JSON exports.

## Shared Ergonomics & Workspace Persistence (`D-014` to `D-031`)
- **Native-Feel Smartphone Redesign (`D-031`, `<= 720px`):** Single `52px` frosted Top App Bar (`Menu`, `Sisley Atlas Alizés`, `Share`, `+ Add`), fixed thumb-zone **Bottom Tab Bar** (`Markets | Partners | Peers | Stores`) + floating `↑ Map` pill when scrolled, 1-row horizontal scroll strips for `ZOOM` / `HUNT` / `FOCUS` / `FILTER`, collapsible Store Map Search & Filters, compact full-card-tappable 2x2 KPI strip visible right below the map on first load (`mapTop: 106px`, down from `491px`), touch hover-tooltip suppression, clean single-row-signals mobile List rows, and legend clearance above Leaflet attribution (desktop `>= 961px` untouched). `D-040`: tab bar is tinted ~74% frosted glass with gold hairline + active dot, and `flashMobileTabBar()` double-flashes it gold on load and on each `setMapMode` change (phones only, reduced-motion safe).
- **Non-Scrolling KPI Strip & On-Map 5s Alert (`D-026`, `D-027`):** Clicking any KPI card across all 4 views keeps the map visible and shows a 5-second floating alert pill anchored inside `.map-wrap` directly above the KPI strip, with a 2-beat dark/light champagne-gold arrival pulse (`prefers-reduced-motion` safe), Leaflet click/drag isolation, live filtered count, 1-click `Scroll to list` / `Scroll to matrix` button, hover-pausing timer, `x` / outside-click / `Esc` dismiss, and automatic dismiss on manual scroll-down.
- **Desktop Smart Compact Dual-Dock (`D-018`, `D-021`, `D-023`):** On desktop (`>= 961px`), the `VIEW` bar pins cleanly at the top and a zero-shift `Active Filters Dock` (`height: 0; overflow: visible;`) slides in once scrolled past the filter bar, announced by a dark/light 2-beat champagne-gold double-flash, showing dismissible active pills, synced `Cards | List` switch, `Reset All`, in-place `Filters` popover, and `Up to Map` jump button.
- **Per-User Workspace Persistence & `#view=` Links (`D-016`):** Auto-remembers active view, theme, filters, `Cards | List` mode, and map viewport per named local profile across refreshes, with 1-click `#view=` shareable links, 24h search expiry, inline `Reset Filters` on 0-match views, `Reset Workspace View`, and opt-in `Keep Contacts Unlocked`.
- **Unified Cards, Modals & Media Zoom (`D-015`, `D-020`, `D-022`, `D-023`, `D-024`):** Strictly 1-line metadata headers and max 2-line ellipsized titles with hover tooltips (unclamped in Dossier modals), unified styling across all modal inputs/selects/textareas, primary `Done` close button once the Contacts Vault unlocks, and shared `180ms` hover peek + top-layer click Lightbox for contact portraits and loaded door logos.

## Data & Sync Notes for Agents
- **Partner metadata header in `notes`:** `[Channel|S<1-5>|H<0-5>|G<rating>:<reviews>] <cleanNotes>` (backward-compatible with existing 13-column `Places` Google Sheet; zero Apps Script redeploy required).
- **Private Contacts Vault (Zero PII in GitHub):** Owner/GM/Spa Director names, emails, mobiles, and WhatsApp numbers live strictly outside public Git (`state/public-contacts-seed.csv`, gitignored, generated via `scripts/enrich_public_contacts.py`) and sync into the passcode-gated `Contacts` tab in `google-apps-script.gs` (with AES-256-GCM local browser vault fallback + 1-click CSV import for seed or Apollo/Hunter/Lusha exports). First cloud unlock never overwrites a populated local vault with an empty `Contacts` tab (auto-migrates upward and normalizes Sheet dates to `YYYY-MM-DD`, `D-017`).
- **Safe Sheet merge:** `enrichWithSeedGoogleRatings()` runs inside `applyDeltaToDefaults()` and `pullFromSheet()` so live Sheet rows inherit seed Google ratings and missing phones without overwriting live hearts, stages, or field notes.
- **Google Places API (New) Shared Backend Key & Free Monthly Cap (`D-032`):** Stored privately in `google-apps-script.gs` Script Properties (`setGooglePlacesKey("AIzaSy...")`, zero key in GitHub) and auto-loaded silently across Mac and phones on `pullFromSheet()`. Apps Script tracks a shared `America/Los_Angeles` monthly counter (`900` Enterprise lookups/mo + `8,000` autocomplete calls/mo), withholds the key when reached, and shows an amber `Limit reached · Resets <Month 1, YYYY>` banner with instant fallback to Google Maps URL paste / `Find Coords` / `Pick on Map` (plus 85% early warning, `350ms` debounce, 3-char min, 60-query cache, and optional local browser override in `localStorage` `sisley_regional_map_gplaces_key_v1`).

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
