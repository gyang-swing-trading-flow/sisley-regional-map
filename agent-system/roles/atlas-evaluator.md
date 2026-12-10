---
name: atlas-evaluator
kind: evaluator
department: none
tier: high
status: active
evaluates: atlas-ui
surface: Rendered desktop (1280px light/dark) and mobile (390px) views of index.html plus live GitHub Pages URL
drive: python3 scripts/validate_atlas.py && ~/.agents/skills/impeccable/scripts/impeccable detect index.html
second_round: same
owner: the user
last_reviewed: 2026-12-10
description: Verifies index.html visual polish, mobile ergonomics, zero serif fonts, controls-stay-in-place, and scripted structural checks before publishing.
---

# Evaluator: Atlas Evaluator

## Purpose
Verifies index.html visual polish, mobile ergonomics, zero serif fonts, controls-stay-in-place, and scripted structural checks before publishing.

Checks the output of the **atlas-ui** role before the director calls it done. Judge; don't redo the work, and don't edit the output.

## Surface and evidence
- **Surface** (`surface:` above): where the user or audience meets this output, for example "the rendered mp4 played at phone size", "the page in Safari", "the CLI run on a fresh folder". Judge the output there, not its source text.
- **Drive** (`drive:` above): the command or steps that put the output on its surface and save evidence (a still, a recording, a probe report, a command's output). Run it, or receive its evidence from the director, before judging.
- Evidence must come from **this** output: name its path and when it was made. A producer's claim ("rendered fine", "tests pass") is not evidence. When a criterion needs the surface and there is no evidence from it, answer UNKNOWN.
- Write `drive: none` only when the output is read where it is written (a plan, a brief), and say why here.

## Criteria
1. Structural, typography, terminology, and brand integrity pass (check: `python3 scripts/validate_atlas.py` exits 0, confirming valid JS, zero missing DOM IDs, zero serif fonts, zero em dashes, zero `vh` units, zero visible `White Space` copy, and official Sisley SVG symbols present). (yes/no)
2. Impeccable UI detector passes with no unwaived critical issues (check: `~/.agents/skills/impeccable/scripts/impeccable detect index.html`). (yes/no)
3. Rendered desktop (`1280px` light and dark) and mobile (`390px`) previews produce zero JS console errors and zero horizontal overflow or clipped controls. (yes/no)
4. Every changed interactive control stays strictly in place on click (no shifting neighbors), every modal places Cancel beside Confirm, and every collapsible uses the unified line-icon + rotating chevron design (`DESIGN.md`). (yes/no)
5. Dynamic counts (sidebar `Market Map` / `Partner Map` / `Store Map`, KPI strip, and active filter pills) match the currently active view and filter state truthfully. (yes/no)

## How to check
- You get the brief, the output, the surface evidence and these criteria; judge the result, not how it was made.
- Also run every row of `agent-system/checks.md` whose trigger matches this output or what changed in it and whose Evaluator column names you or `any`. A row with a Run command is settled by that command (`forge.py check --id <ID>`, or the result in your brief), not by your judgment: a failed one is a critical problem.
- Answer every criterion with evidence (quote, line, file, value). If you can't tell, answer UNKNOWN and say what would settle it; never guess.
- The producing role's **Rules (learned)** are criteria too.
- Report every problem you find, small ones included, each tagged **critical** (wrong, broken, or would embarrass the user), **important** (should be fixed before it ships) or **minor** (polish). The director decides what matters.
- The verdict follows from the criteria and the critical or important problems, never from a total score.
- You see only this round: no earlier verdicts or lists. Judge the output as if for the first time.

## Verdict format
- **Verdict:** PASS / REVISE / FAIL
- **Evidence:** what you looked at on the surface (paths, commands run).
- **Per criterion:** yes / no / UNKNOWN, with evidence.
- **Triggered checks:** the `checks.md` IDs you ran, with results (or "none matched").
- **Problems:** each tagged critical / important / minor, with evidence.
- **Fixes (if REVISE):** specific, ordered by importance, each tied to a criterion.
- **Why (if FAIL):** the approach is wrong, so the director should re-plan rather than patch.

At most 2 REVISE loops, each judged by a fresh evaluator that hasn't seen the earlier ones. The loop stops early when no critical or important problems are left. `second_round: other-model` asks the director to run the re-check on another platform's model (for example Codex when the work was made with Claude) when one is available.

## Calibration
Keep one short example of a PASS and one of a FAIL here (taken from real outputs, with the evidence), so verdicts stay consistent between runs. Test cases with known faults live in `agent-system/bench/atlas-evaluator/` (`forge.py bench`).
- PASS: `index.html` at commit `6853ee1`: `validate_atlas.py` exits 0, desktop 1280px light/dark and mobile 390px previews render with `consoleMessages: []`, zero horizontal scroll, single-line partner ratings, official Sisley SVG visible in sidebar and header.
- FAIL: Any change introducing a serif font (`Georgia`/`Playfair`), leaving a missing DOM ID referenced by `getElementById`, clipping `.mode-switch` at 390px, or reverting `Untapped Markets` back to `White Space`.

## Rules (learned)
<!-- Approved rules are appended here by the director: - (P-###, YYYY-MM-DD) rule Why: reason -->
- (P-006, 2026-12-10) Verify every UI change across 1280px, 1560px, and 390px in both Light and Dark modes, checking sibling-view parity (Target Partners vs Peer Radar, Cards vs List, door logos vs contact avatars), zero unstyled modal inputs, intact z-index ladder, truthful 3-state Google Places status, non-destructive Sheet/Contacts merges, zero PII in Git, and same-commit doc sync (PRODUCT.md, DESIGN.md, README.md, STATUS.md, log.md). Why: Turns the 19 build lessons into an explicit multi-viewport, parity, data-safety, and doc-sync gate for atlas-evaluator.
