# Rule and role proposals

The director records each proposal here (see the learning loop in `director.md`). Status is one of `pending`, `approved` or `rejected`. Rejected proposals stay here so they aren't proposed again.

<!-- Format:
### P-001 · pending
- Date: YYYY-MM-DD
- Heard: "<the user's words>"
- Proposed rule: <one sentence>
- Level: director | department | role | evaluator | new-role | approvals | tiers
- Target: agent-system/<file>
- Why here: <one line>
-->

### P-001 · approved
- Date: 2026-12-09
- Heard: "Create a project using the norms and rules in system-forge for this app"
- Proposed rule: When the change touches any change to index.html: validate JS syntax, DOM IDs, zero serif fonts, zero em dashes, zero vh units, Untapped Markets terminology, and Sisley SVG brand lockup.
- Level: check
- Target: agent-system/checks.md
- Why here: Catch syntax, typography, terminology, and DOM regressions before pushing to GitHub Pages
- Source: initial system-forge setup
- Decision: approved by the user, 2026-12-09.

### P-002 · approved
- Date: 2026-12-09
- Heard: "Add rule to git and push after every reply with a change in the app"
- Proposed rule: After every reply that changes the app, run forge.py check, commit, push to origin main, and confirm the live GitHub Pages build so the online URL is always up to date.
- Level: director
- Target: agent-system/director.md
- Why here: Ensures the live WhatsApp-shareable GitHub Pages URL reflects every app change immediately without stale versions.
- Decision: approved by the user, 2026-12-09.

### P-003 · approved
- Date: 2026-12-10
- Heard: "Add a rule so that any new change of the app goes to the doc"
- Proposed rule: With every app change to index.html or scripts, update the affected project docs (PRODUCT.md, DESIGN.md, README.md) plus agent-system/STATUS.md and agent-system/log.md in the same commit before pushing.
- Level: director
- Target: agent-system/director.md
- Why here: Keeps local meta and onboarding docs in sync with the live app so any new AI session understands the current architecture and history immediately.
- Decision: approved by the user, 2026-12-10.

### P-004 · approved
- Date: 2026-12-10
- Heard: "Option A: lock all 19 Sisley Atlas Alizes UI/UX mechanics into atlas-ui and atlas-evaluator"
- Proposed rule: Keep #map pixel-locked on KPI, filter, and Back clicks (show on-map #kpiUpdateAlert above the KPI strip with Scroll to list/matrix, 2-beat gold pulse, Leaflet event isolation, and scroll-down dismiss), keep #stickyFilterDock zero-shift (height: 0; overflow: visible;) with 2-beat dark/light gold flash (prefers-reduced-motion safe), and isolate .map-wrap (isolation: isolate; z-index: 1) strictly below sticky bars < modals < lightboxes < tooltips.
- Level: role
- Target: agent-system/roles/atlas-ui.md
- Why here: Locks in D-001..D-027 map viewport ergonomics, focal alerts, zero-shift sticky dual-dock, and z-index layering for index.html.
- Decision: approved by the user, 2026-12-10.

### P-005 · approved
- Date: 2026-12-10
- Heard: "Option A: lock all 19 Sisley Atlas Alizes UI/UX mechanics into atlas-ui and atlas-evaluator"
- Proposed rule: Enforce 1-line metadata and max 2-line ellipsized titles with hover tooltips (unclamped in Dossier modals), unified .modal input/select/textarea styling, primary Done/Close after saves/unlocks, 180ms hover peek plus top-layer click Lightbox for loaded avatars and >16px door logos (isolated from List clicks), and sibling parity across Target Partners and Peer Radar (Cards|List, Dossier Stepper, structured Fit/My Pick/G tooltips, multi-select brand filters, and per-user/#view= workspace persistence with 24h search expiry and 0-match Reset).
- Level: role
- Target: agent-system/roles/atlas-ui.md
- Why here: Prevents visual drift, unstyled modal controls, or missing parity between Target Partners and Peer Radar.
- Decision: approved by the user, 2026-12-10.

### P-006 · approved
- Date: 2026-12-10
- Heard: "Option A: lock all 19 Sisley Atlas Alizes UI/UX mechanics into atlas-ui and atlas-evaluator"
- Proposed rule: Verify every UI change across 1280px, 1560px, and 390px in both Light and Dark modes, checking sibling-view parity (Target Partners vs Peer Radar, Cards vs List, door logos vs contact avatars), zero unstyled modal inputs, intact z-index ladder, truthful 3-state Google Places status, non-destructive Sheet/Contacts merges, zero PII in Git, and same-commit doc sync (PRODUCT.md, DESIGN.md, README.md, STATUS.md, log.md).
- Level: evaluator
- Target: agent-system/roles/atlas-evaluator.md
- Why here: Turns the 19 build lessons into an explicit multi-viewport, parity, data-safety, and doc-sync gate for atlas-evaluator.
- Decision: approved by the user, 2026-12-10.
