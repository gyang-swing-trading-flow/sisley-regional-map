# Status: Sisley Atlas Alizés
_Updated: 2026-12-10_

## Needs you
| ID | Item | Role | Since | What's needed |
|---|---|---|---|---|
| N-001 | Connect Google Places API (New) key (optional) | atlas-ui | 2026-12-10 | Create an `AIzaSy...` API key in Google Cloud Credentials (restricted to `https://gyang-swing-trading-flow.github.io/*` + `Maps JavaScript API` & `Places API (New)`) and paste into `Advanced tools -> Google Places Key` (or share to embed for WhatsApp users). |

## Running
| ID | Task | Role | Tier | Started | Note |
|---|---|---|---|---|---|

## Queued
| ID | Task | Role | Waiting on |
|---|---|---|---|

## Done (latest 20)
| ID | Task | Role | Finished | Result |
|---|---|---|---|---|
| D-022 | Option 2 Contact Portrait Hover Peek + Full Lightbox + all 5 companion improvements: `180ms` desktop hover preview (`z-index: 2100`, `pointer-events: none`), click/tap full uncropped Portrait Lightbox (`z-index: 1350`, above `Edit Door Contact` & Dossier modals with top-priority `Esc`, `Open Original`, and `Edit Photo`), `zoom-in` cue on `.has-photo`, and `220x220px` JPEG upload/`Cmd+V` compression | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`C-001 PASS`, P-003 docs synced) |
| D-021 | Option 2 Refined Luxury Package + all 5 companion improvements: sticky dual-dock `220ms` reveal + `750ms` champagne-gold edge shimmer (with hysteresis & `prefers-reduced-motion`), framed official door logos (curated brand-domain map + `128px` resolver + `<= 16px` auto-monogram upgrade) across Cards & List in Target Partners and Peer Radar, full-width Row-2 card headers with global max 2-line ellipsis (unclamped in Dossier modal), and stale dock count ordering fix | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`21bfb5b`, `C-001 PASS`, P-003 docs synced) |
| D-020 | Mirror Option 2 `Cards \| List` switch, compact triage table with clickable sort headers, shared `Peer Door Dossier` stepper modal, Sticky Dock layout switch, and per-user/`#view=` persistence on **Peer Radar**, plus unify all modal inputs (`Edit Door Contact`, `Quick Lookup`, `Contacts Vault`) to one consistent style | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`fa7aaf2`, `C-001 PASS`, P-003 docs synced) |
| D-019 | Option 2 Target Partners `Cards \| List` switch + all 5 companion improvements: compact triage table with inline Hearts & Stage, clickable sort column headers, zero-drift Partner Dossier stepper modal (`<- Prev / Next ->` + arrow keys), scrolled Sticky Dock layout switch, per-user + `#view=` persistence, and modal/toast z-index elevation above sticky dock | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`97f8b18`, `C-001 PASS`, P-003 docs synced) |
| D-018 | Desktop Smart Compact Dual-Dock (Option 2 + all 5 companion improvements): sticky `VIEW` bar + 1-row Active Filters Dock (`>= 961px`, zero layout shift via `height: 0; overflow: visible;`), dismissible active pills across all 4 views, 1-click `Reset All`, `↑ Map` jump button, in-place `▾ Filters` popover, and `.map-wrap` stacking isolation (`z-index: 1`) | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`e7d43b9`, `C-001 PASS`, P-003 docs synced) |
| D-017 | Fix empty Google Sheet `Contacts` tab overwriting local vault on first cloud unlock (safe merge + auto-migrate local contacts up to Sheet) and format Google Sheet date strings cleanly (`YYYY-MM-DD`) | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`d0837a8`, `C-001 PASS`, P-003 docs synced) |
| D-016 | Option 2 Workspace Persistence + all 5 companion improvements: per-user auto-remember across refresh (`sisley_ui_profiles_v1`), named local Profile Switcher, 1-click `#view=` Shareable View Link, instant non-jerky map restore, 24h search expiry + 0-match Reset button, `Reset Workspace View`, and opt-in Keep Contacts Unlocked toggle | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`8761530`, `C-001 PASS`, P-003 docs synced) |
| D-015 | Switch unlocked Contacts Vault footer button from `Cancel` to primary `Done` and preserve import confirmation message | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`95bd40a`, `C-001 PASS`, P-003 docs synced) |
| D-014 | Contact Photos & Smart Placeholders (Option 3 + all recommendations): `38x38px` circular avatars (`object-position: 50% 20%`, `onerror` fallback to gold initials/silhouette vs building icon), `Cmd+V` paste & upload `96x96` compressor, `Find Photo` link, clickable alt-email chips, `photoUrl` in `google-apps-script.gs`, and 10 verified open-press portraits in `state/public-contacts-seed.csv` | market-researcher, atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`255e525`, `C-001 PASS`, zero PII in GitHub, P-003 docs synced) |
| D-013 | Private Contacts Vault (Option 3: passcode-gated Google Sheet `Contacts` tab + AES-256 local vault fallback + inline Edit + CSV import/export) & public enrichment of all 178 doors (`scripts/enrich_public_contacts.py` -> gitignored `state/public-contacts-seed.csv`: 49 named leaders, 83 public dept emails, 15 WhatsApp numbers, 168 phones) | market-researcher, atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`20e431c`, `C-001 PASS`, `$0` spend, zero PII in GitHub, P-003 docs synced) |
| D-012 | Option 3 Targeted Hybrid: 1-click Hunt Presets, `Peer-Proven First` sort, Multi-Door Operator Groups roll-up, 49-door `PARTNER_INTEL` overlay (spa brands + wallet tier + open slot), `Find Buyer` LinkedIn links, and +5 verified Peer Radar doors (50 doors / 22 territories) | market-researcher, atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`3d54ed6`, `C-001 PASS`, `$0.01` free Apify credit, P-003 docs synced) |
| D-011 | Show `Sisley Paris` brand pill right next to every overlapping peer (keeping `Active Sisley` badge) across Peer Radar, Store Map, and Target Partners + 1-click `Sisley + Peer Overlap` focus chip | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`c93fbeb`, `C-001 PASS`, P-003 docs synced) |
| D-010 | Subtle spotlight prominence on Peer Radar `New B2B Discoveries` KPI card (`.is-spotlight` + `Ready to add` pill + full-card tap) | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`6d4ccad`, `C-001 PASS`, P-003 docs synced) |
| D-009 | 4th View `Peer Radar` (Top 8 peers, 45 verified doors, 16 new B2B discoveries, Territory x Brand Matrix, 1-click promote) + `PEER_COMPETITORS.md` | market-researcher, atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`cf7384b`, `$0.08` free Apify credit, `C-001 PASS`) |
| D-008 | Detailed visual tooltip for `My Pick` (live user rating, stage, notes, contacts) | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`52f0cd1`, `C-001 PASS`) |
| D-007 | Structured visual tooltip for `Fit` (`Analyst Sisley Fit` stars + market context) | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`a1e9ad0`, `C-001 PASS`) |
| D-006 | Backfill Google ratings (149/150) & phones (145) via Apify + safe Sheet merge | market-researcher, atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`4de9197`, `$0.58` free Apify credit, `C-001 PASS`) |
| D-005 | Live `Save & Test` Google Places key verification, truthful 3-state pill, key-swap reload | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`bc85948`, `C-001 PASS`) |
| D-004 | Structured visual tooltip for compact `G` Google Rating pill + card wrap fix | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`fc5ceef`, `C-001 PASS`) |
| D-003 | Google Places API (New) Quick Lookup, Territory autosuggest, autofill fix, backfill script | atlas-ui, atlas-evaluator | 2026-12-10 | Live on GitHub Pages (`37a6ec1`, `C-001 PASS`) |
| D-002 | Keep page scroll and `#map` position pixel-locked on `<- Back` click | atlas-ui, atlas-evaluator | 2026-12-09 | Live on GitHub Pages (`ed048e5`, `C-001 PASS`) |
| D-001 | Floating on-map `<- Back` + `Full Map` pill with 15-step state stack & swipe-back | atlas-ui, atlas-evaluator | 2026-12-09 | Live on GitHub Pages (`1f7b84c`, `C-001 PASS`) |
