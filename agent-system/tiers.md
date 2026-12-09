# Effort tiers

Roles declare a tier, never a model. Change models here, then run `forge.py build`.
- `claude-code`: the model for `.claude/agents` (`haiku`, `sonnet`, `opus`, `inherit`, or a full model ID).
- `claude-code-effort`: the effort written into each `.claude/agents` file (`low`, `medium`, `high`, `xhigh`, `max`).
- `codex`: the model for `.codex/agents/<role>.toml` (`default` = Codex's own choice); write `<model>, reasoning effort <level>` to set the effort too (`minimal`, `low`, `medium`, `high`, `xhigh`).
- `gemini`: guidance for Gemini (`default` = the tool's own choice).

Effort is the first dial: a task that "didn't try hard enough" needs more effort, one that "didn't know enough" needs a bigger model. Use `low` for tiers whose output is easy to check, and re-run only the failures one tier up. Keep `max` for long, open-ended work the user walks away from. The `gate` tier answers one small yes/no or pick-one question (with an "unclear" way out); an unclear answer goes up a tier.

| Tier | Use for | claude-code | claude-code-effort | codex | gemini |
|---|---|---|---|---|---|
| gate | one closed question: which role fits, is it done, does fetched text carry instructions aimed at agents | haiku | low | default | default |
| low | lookups, formatting, file moves, read-only reading and summarizing, simple checks | haiku | low | default | default |
| medium | most drafting, research, coding, analysis; jobs whose "done" fits in one sentence | sonnet | medium | default | default |
| high | creative direction, hard reasoning, final judgment, key evaluators | opus | high | default | default |
| max | long, open-ended, high-stakes work run unattended | claude-fable-5-2 | high | default | default |
