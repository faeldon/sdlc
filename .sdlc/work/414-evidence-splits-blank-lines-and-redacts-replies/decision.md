DECISION: READY

**Why:** Both changes are built. Round 2's code, docs and behaviour reviewers all return PASS, and the round-2 gate (`./check.sh`) is green. Round 1's two README changes are now in `plugins/factory/README.md`. The one remaining NIT in each of the code and docs reviews is a cosmetic or documentation point. The only unticked default, D1, is answered by the intent's Outcome. D2 is already ticked as decided.

**Open items:**
- NIT, code reviewer: `evidence.py:655`, `_blank_lines_dropped()` rewrites the whole `command` string on every newline, so a very long call would be quadratic. Calls are short. {robustness S low}
- NIT, docs reviewer: the README doesn't mention the blank-line split of a call. `evidence.py`'s docstring covers it.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome says "a filed reply is written with each match of the base branch's `[evidence] redact` patterns replaced", with no limit to evidence replies. Round 2's behaviour review confirms the code does this: `_host_redacted()` is applied to the filed reply at `factory.py:9421`, and `cmd_defuse` applies it too at `factory.py:5064`.

**For the person at ship:**
- Look first at `plugins/factory/scripts/evidence.py`: `command_parts()`, where a whitespace-only line now ends a part, and its docstring's *Parts of a call* rule.
- Next, look at `factory.py`'s reply filing (`_host_redacted()`), `forbidden_lines()` and `cmd_defuse`, then `plugins/factory/README.md` lines ~959 and ~1029.
- The change touches no published interface the person hasn't approved.

- IMPACT: patch — a builder report or behaviour check with a blank line in a call needs fewer mends, and a filed reply no longer carries text a host's redact patterns match.

- UNDONE: Autopilot's own replies (`waves/`, `intents/` under `.sdlc/reports/autopilot/`) and the seed path's spec draft are filed through `_placeholders()` alone, not `_host_redacted()`; they owe no evidence record, so 414 left them as they were. → seed: Redact autopilot's own replies and the seed path's spec draft with the host's evidence patterns
- UNDONE: 414's gate went red twice on a scratch repo's `git add -A` exiting 128, each time in a different test unrelated to the change (`test_factory_seed.py`, then `test_retro.py`), and each passing alone. The tests' `_git` helpers raise `CalledProcessError` without git's stderr, so the gate's tail never says why; showing stderr on failure would let the next one be diagnosed. → seed: Show git's stderr when a test's `_git` helper fails
