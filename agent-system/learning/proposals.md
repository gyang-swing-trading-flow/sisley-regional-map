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
