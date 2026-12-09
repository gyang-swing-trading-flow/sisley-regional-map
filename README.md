# Sisley Atlas Alizés

Interactive regional expansion atlas for Sisley Paris across the Caribbean, Central America, and Northern South America, built for WhatsApp sharing and backed by a live Google Sheet.

- **Live App (GitHub Pages):** https://gyang-swing-trading-flow.github.io/sisley-regional-map/
- **Primary App File:** `index.html` (self-contained HTML/CSS/JS with Leaflet + official inline Sisley Paris vector SVG logo)
- **Live Database Backend:** `google-apps-script.gs` (deployed to the `Sisley locations` Google Sheet, `Places` tab)

## Views Included
- **Market Potential (default):** 32 territories indexed to the Martinique and Guadeloupe average (`MQ/GP = 100`), with 4 strategy presets, customizable scoring weights, editable status/field notes, and quick jump to each territory's target partners.
- **Target Partners:** 150 curated B2B prospects (5 per expansion territory across 30 territories) with official website links, 1 to 5 star Analyst Fit ratings, live 1 to 5 heart user ratings, inline outreach stages, active filter highlights, and WhatsApp / printable 1-page PDF shortlist export.
- **Store Map:** 44 existing Sisley Paris boutiques, spas, authorized retailers, airport duty-free counters, and no-store coverage gaps, with live Add/Edit/Delete, address geocoding, map pin picker, and KML/CSV/JSON exports.

## Local Checks & Agent System
This project uses **system-forge** (`agent-system/`):

```bash
# Validate index.html (JS syntax, DOM IDs, zero serif fonts, zero em dashes, zero vh units)
python3 scripts/validate_atlas.py

# Rebuild agent adapters after editing agent-system/
python3 agent-system/tools/forge.py build

# Run structural health audit on the agent system
python3 agent-system/tools/forge.py audit

# Run scripted project checks
python3 agent-system/tools/forge.py check

# Open live status board on http://localhost:8769/status-page/
python3 agent-system/tools/forge.py serve
```
