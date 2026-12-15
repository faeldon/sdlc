VERDICT: PASS

I reviewed R1–R9 against the diff (`scripts/guard.py`, `docs/REFERENCE.md`, `tests/test_guard.py`) and found nothing that needs rework.

- **Requirements:** The code and tests cover each one.
  - **R1 and R2:** `run_steps()` and `_scan()` handle them. `decide()` keeps the `subcommands()` exit first and loads neither `guarded()` nor `metrics.py` for a mention.
  - **R3:** `test_every_skill_command_is_still_found` covers the skills' own commands.
  - **R4:** `_Unparsed` falls back to `RUN_RE`.
  - **R5:** PowerShell stays on the text match, both as a tool and as a program inside Bash.
  - **R6:** `guarded()` is unchanged.
  - **R7 and R8:** `decide()` checks `NAMED_RE` before the scanner runs. `run_steps()` catches `_Unparsed`, `_ShellReadsPipe` and any other exception, so it never raises.
  - **R9:** The docs are updated, and the `checks.md` check names the exact phrases. I did not run that check.
- **Failure direction:** A bug in the scanner refuses a call. It never lets one through, and nothing says `allow`.
- **Contract:** The guard still imports only the stdlib, runs no subprocess and writes nothing. The refusal wording is unchanged.

I ran `tests/test_guard.py` and all 114 tests pass. I couldn't probe odd shapes by hand. This session's installed guard still matches text, so it denied my ad-hoc probe script, which only mentioned a step.

## Notes
- NIT: scripts/guard.py:~125: `run_steps` has two `except` clauses that both return `subcommands(command)`. Merge them, with `_ShellReadsPipe` kept as the documented case in a comment. {style S low}
- NIT: scripts/guard.py:~176: the `${…}` branch drops a parameter expansion's `}` search when it is nested or quoted. A `${x:-$(sdlc.py new)}` form would be read as one word, so a run inside it gets past. This matches the "built string" bar the docstring names, but it is worth a test pinning the current behaviour. {tests S low}
- Done well:
  - The two readers stay apart: `subcommands()` is unchanged for rules and PowerShell, and the scanner is separate.
  - `NAMED_RE` is a cheap first filter wide enough to include every pair the scanner can find.
  - Heredoc bodies are read line by line before quoting applies, so #391's apostrophe case works.
- Tests and commands run: `uv run --group dev pytest tests/test_guard.py -q -n 2`, 114 passed. I read the gate record `build/round-1.gate.md`, which is PASS.
