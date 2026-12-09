---
project: Sisley Atlas Alizés
slug: sisley-atlas-alizes
director: Alizés Director
emoji: 🧭
forge_version: 1.16.0
created: 2026-12-09
targets: claude-code,codex,gemini
codex_sync: local
instructions: agents-md
status_port: 8769
---

# Sisley Atlas Alizés: agent system

Built with **system-forge**. This folder is the source of truth for the director, departments and roles. The adapter files (`.claude/agents/`, the managed blocks in `AGENTS.md` and, unless `instructions: agents-md`, in `CLAUDE.md` and `GEMINI.md`, and the Claude Desktop bundle) are generated from it: edit here, then run `python3 agent-system/tools/forge.py build`.

## What this project is
Sisley Atlas Alizés is an interactive, WhatsApp-shareable web atlas (`index.html`, hosted on GitHub Pages at `https://gyang-swing-trading-flow.github.io/sisley-regional-map/`) for a regional Sisley Paris operator based in Martinique and Guadeloupe. It combines three synchronized map views (Market Potential indexed to MQ/GP = 100 across 32 territories, 150 curated B2B Target Partners rated with 5 stars and live user hearts, and 44 Store Map doors and coverage gaps) backed by a live Google Sheet (`Sisley locations`, `Places` tab) via `google-apps-script.gs`. Product brief: `PRODUCT.md`; design system: `DESIGN.md`.

## Map
<!-- forge:index:start -->
### Departments

| Department | Mode | Status | Description |
|---|---|---|---|
| (none yet) | | | |

### Roles

| Role | Kind | Department | Tier | Status | Ships | Evaluated by | Description |
|---|---|---|---|---|---|---|---|
| atlas-evaluator | evaluator (checks atlas-ui) | none | high | active | - | - | Verifies index.html visual polish, mobile ergonomics, zero serif fonts, controls-stay-in-place, and scripted structural checks before publishing. |
| atlas-ui | role | none | medium | active | yes | atlas-evaluator | Owns index.html UI/UX, interactive Leaflet map, filters, KPI cards, mobile ergonomics, and client-side exports for Sisley Atlas Alizés. |
| market-researcher | role | none | medium | active | no | - | Researches and updates territory wealth/tourism indicators (MQ/GP = 100), existing Sisley Paris retail/spa/duty-free doors, and curated B2B target partner dossiers. |
| sheet-sync | role | none | low | active | no | - | Maintains google-apps-script.gs and safe live sync with the Sisley locations Google Sheet without overwriting operator hearts, stages, or field notes. |
<!-- forge:index:end -->

## Commands
- Rebuild adapters after edits: `python3 agent-system/tools/forge.py build`
- Health check: `python3 agent-system/tools/forge.py audit`
- Add a role: `python3 agent-system/tools/forge.py new-role <name> --department <dept|none> --tier medium --description "..."`
- Live status page: `python3 agent-system/tools/forge.py serve`, then open http://localhost:8769/status-page/

`agent-system/tools/forge.py` is only a launcher: it runs the one installed system-forge, so every project uses the same version. `forge_version` above is the version this system was last built with.
