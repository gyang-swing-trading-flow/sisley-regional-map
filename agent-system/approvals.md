# Approval gates

The director stops and asks before any action below, saying exactly what, where, and how much. An approval covers that one action only. Workers never cross a gate unless their brief names the user's approval for that exact action.

## Publishing / posting
Anything that goes public or leaves the project: once seen, it can't be unseen.
- **GitHub Pages (`origin main` on `gyang-swing-trading-flow/sisley-regional-map`):** Public live URL shared via WhatsApp (`https://gyang-swing-trading-flow.github.io/sisley-regional-map/`). Per user rule D-0002, committing and pushing completed work to GitHub is pre-approved unless the user says not to push, provided `atlas-evaluator` and `python3 scripts/validate_atlas.py` pass first.
- **Google Apps Script redeployment:** Changing the deployed `/exec` URL or permissions requires explicit user confirmation because it affects the live database link.
- **External outreach or WhatsApp messages:** Never send messages or emails to external partners or the operator automatically; prepare shareable briefs or links for the user.

## Spending money
- Budget per task: $0 USD
- Budget per month: $0 USD
- Paid services: None (GitHub Pages, Google Sheets Apps Script, Leaflet, and Esri basemaps are free).
- Anything that would go over a budget, or any paid call with no known cost, needs approval first.

## Deleting or overwriting work
- **Live Google Sheet rows (`Sisley locations`, tab `Places`):** Never call `replaceAll` without first reading (`GET`) and merging live operator data (user hearts `[Channel|S#|H#]`, outreach stages, custom field notes, and manually added entries).
- **Protected app files:** `index.html`, `google-apps-script.gs`, `PRODUCT.md`, `DESIGN.md`, and `agent-system/` rules.
- Removing files, replacing final versions, force-pushing, or rewriting a role's or director's rules.

## Scale the check to the reach
The more people an action reaches, and the harder it is to undo, the more checking it gets before it happens:
- Reversible, only the user sees it (drafts, local files): routine.
- Reversible, but others see it (a shared draft, a private link, `index.html` pushed to GitHub Pages): `atlas-evaluator` and `python3 scripts/validate_atlas.py` pass first.
- Hard to undo, or it reaches an audience (overwriting live Google Sheet operator data, redeploying Apps Script, deleting repo history, spending money): the user's yes, every time.

## Hard gates
A rule in this file is advice; these are enforced. On Claude Code, `forge.py build` installs a hook in `.claude/settings.json` that makes Claude Code ask the user before force-pushes, history rewrites, recursive deletes, GitHub posts and releases, package publishing, deploys, sent messages, data sent with `curl`, and connector actions that send, publish, pay or delete, whoever runs them. List the built-in gates with `forge.py guard --list`. Add this project's own below (for example its paid generation tools), one regular expression each: `bash` matches a shell command, `tool` matches a tool name. To turn the gates off, write `hard_gates: off` on its own line here (not recommended). On Codex, Gemini and the Claude Desktop skill there is no hook: there these gates stay advice.

| Tool | Pattern | Why |
|---|---|---|

## Safe to delete
Folders this project regenerates and clears often (preview stills, render caches), so deleting them doesn't stop on the hard gate. One path pattern each, at least two folder levels, `*` for any part: `*/qc/stills`. These count only once this file is approved with `seal`.

| Path | Why |
|---|---|
| `cache/*` | Temporary preview renders and scratch files regenerated on demand |
| `tmp/*` | Short-lived validation scratch files |

## Routine (no approval needed)
Steps the director and workers take without asking, so caution doesn't pile up.
- Reading any project file, running read-only checks, drafting into work folders, building adapters (`forge.py build`).
- Running `python3 scripts/validate_atlas.py`, `~/.agents/skills/impeccable/scripts/impeccable detect index.html`, and local HTML/mobile previews.
- Committing and pushing verified `index.html` and documentation changes to `origin main` (per global rule D-0002) once checks pass.

## Changing the system
New roles, rules, departments, tiers or approvals are always proposed first and written only after a yes (see the learning loop in `director.md`).
