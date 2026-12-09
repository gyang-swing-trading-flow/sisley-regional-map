# Triggered checks

Extra checks that run only when a change matches their trigger. Each one comes from a problem that got past an evaluator: rather than one more rule for every run, the check runs when the same kind of change happens again. Evaluators run every row whose trigger matches the output they judge or what changed in it and whose Evaluator column names them or `any`, and list the IDs in their verdict.

A row with a **Run** command is a scripted check: `python3 agent-system/tools/forge.py check` runs it from the project root and the exit code decides (0 passes), with no model involved. Prefer one wherever a script can settle the point. `{files}` in a command is replaced by the paths given to `check --files`. `{files}` stands alone between spaces, never in quotes. A command is one line, stored exactly as given; put longer logic in a script, which is then protected with this file.

Add a row with `python3 agent-system/tools/forge.py add-check --trigger "..." --check "..." --heard "..." [--run "<command>"]` after the user says yes (it records the proposal and the changelog line too). Remove a row when its reason no longer holds, with the user's yes. This file is protected: a hand edit needs `forge.py seal --heard "<the user's words>"`.

| ID | Trigger (when the change touches…) | Extra check | Evaluator | Since | From | Run (command; exit 0 passes) |
|---|---|---|---|---|---|---|
| C-001 | any change to index.html | validate JS syntax, DOM IDs, zero serif fonts, zero em dashes, zero vh units, Untapped Markets terminology, and Sisley SVG brand lockup | atlas-evaluator | 2026-12-09 | P-001, initial system-forge setup | python3 scripts/validate_atlas.py |
