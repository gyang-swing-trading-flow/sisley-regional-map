# Work log

One row per finished task, newest at the bottom. The director appends rows; the audit uses them to spot unused roles and recurring ad-hoc work. Use `ad-hoc` as the role when no role fitted. Role names are comma-separated, exactly as in `SYSTEM.md`.

| Date | Role | Task | Result | Tier |
|---|---|---|---|---|
| 2026-12-09 | atlas-ui, atlas-evaluator | Floating on-map Back + Full Map pill with 15-step history stack, Esc & swipe-back | Pass & live (`1f7b84c`) | medium |
| 2026-12-09 | atlas-ui, atlas-evaluator | Fix page scroll jump when clicking Back on the map (pixel-lock `#map`) | Pass & live (`ed048e5`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add Google Places API (New) Quick Lookup, Territory autosuggest, compact G rating pill, autofill suppression, and backfill script | Pass & live (`37a6ec1`) | high |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add structured visual tooltip for compact Google Rating pill & fix card flex-wrap | Pass & live (`fc5ceef`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add real live test call in Google Places key Save & Test, truthful 3-state pill, and key-swap reload | Pass & live (`bc85948`) | medium |
| 2026-12-10 | market-researcher, atlas-ui, atlas-evaluator | Backfill Google ratings (149/150) & phones (145) via Apify ($0.58 free credit) + safe Sheet merge inheritance | Pass & live (`4de9197`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add structured visual tooltip for Analyst Sisley Fit stars on partner cards & popups | Pass & live (`a1e9ad0`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add detailed structured visual tooltip for My Pick showing live user rating, stage, notes & contacts | Pass & live (`52f0cd1`) | medium |
| 2026-12-10 | market-researcher, atlas-ui, atlas-evaluator | Build 4th View Peer Radar (Top 8 peers, 45 verified doors, 21 Apify-enriched new doors, Territory x Brand Matrix, 1-click promote) + PEER_COMPETITORS.md & P-003 docs sync | Pass & live (`cf7384b`) | high |
| 2026-12-10 | atlas-ui, atlas-evaluator | Add subtle spotlight prominence (`.is-spotlight` + `Ready to add` badge + full-card tap) on Peer Radar `New B2B Discoveries` KPI card + P-003 docs sync | Pass & live (`6d4ccad`) | low |
| 2026-12-10 | atlas-ui, atlas-evaluator | Show `Sisley Paris` brand pill next to every overlapping peer (keeping `Active Sisley` badge) across Peer Radar, Store Map, and Target Partners + combinable `Sisley + Peer Overlap` focus chip + P-003 docs sync | Pass & live (`c93fbeb`) | medium |
| 2026-12-10 | market-researcher, atlas-ui, atlas-evaluator | Ship Option 3 Targeted Hybrid: Hunt Presets, Peer-Proven sort, Multi-Door Operator Groups roll-up, 49-door PARTNER_INTEL (spa brands + wallet tier + open slot), Find Buyer LinkedIn links, and +5 verified Peer Radar doors (50 total / 22 territories) + P-003 docs sync | Pass & live (`3d54ed6`) | high |
| 2026-12-10 | market-researcher, atlas-ui, atlas-evaluator | Build Private Contacts Vault (passcode-gated Google Sheet Contacts tab + AES-256 local vault + inline Edit + CSV import/export + WhatsApp/Email chips) & crawl/enrich all 178 doors into gitignored state/public-contacts-seed.csv (49 named leaders, 83 dept emails, 15 WhatsApp, 168 phones) + P-003 docs sync | Pass & live (`20e431c`) | high |
| 2026-12-10 | market-researcher, atlas-ui, atlas-evaluator | Add Contact Photos & Smart Placeholders (38x38 circular avatars with top-weighted face crop + onerror fallback, gold initials/silhouette vs building icon, Cmd+V paste & upload 96x96 compressor, Find Photo link, clickable alt-email chips, photoUrl column in Apps Script, 10 verified open-press portraits in gitignored CSV) + P-003 docs sync | Pass & live (`255e525`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Change unlocked Contacts Vault footer button from Cancel to primary Done and preserve CSV import confirmation banner + P-003 docs sync | Pass & live (`95bd40a`) | low |
| 2026-12-10 | atlas-ui, atlas-evaluator | Ship Option 2 Workspace Persistence + all 5 companion improvements (per-user auto-remember across refresh, named local profiles, #view= shareable view link, instant non-jerky map restore, 24h search expiry, 0-match Reset button, Reset Workspace View, opt-in Keep Contacts Unlocked) + P-003 docs sync | Pass & live (`8761530`) | medium |
| 2026-12-10 | atlas-ui, atlas-evaluator | Fix empty Google Sheet Contacts tab overwriting local vault on first unlock (safe merge + auto-migrate up to Sheet) and normalize Sheet date strings to YYYY-MM-DD + P-003 docs sync | Pass & live | medium |
