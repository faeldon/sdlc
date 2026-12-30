VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate records are `build/round-1.gate.md` and `build/land-2.gate.md`. The landing record is `GATE: PASS` from `./check.sh --remote` with exit 0. I didn't run the gate or the whole suite.
- The spec names no command path beyond the close and the retrospective. I ran the two test files this change extends, which exercise both.
- The rebase didn't change the diff's behaviour. It still touches `closing.py`, `land_change.py`, `register_github.py`, `retro.py`, two skill docs, `REFERENCE.md` and two test files.
- I found no test of a train landing on its own. The train and the pull request share the `fix_trailers()` call with a direct landing, and `_pr_commit` now passes `c.report` to it. I'm not raising this, because round 1 raised it and the shared call covers it.
- I didn't run against a real GitHub register. The tests use the `gh` fake.

## Evidence
- I read `git diff 7a2ba37...HEAD` for the scripts.
- I ran `uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_register_github.py`: 277 passed in 138s.
- The code matches the intent:
  - **Register lookup:** `register_github.entries_of()` returns each id's entry, open or retired. It reuses the fresh register cache when that holds every id. Otherwise it makes one listing of holders in any state, and raises `OSError` when GitHub can't answer.
  - **Close:** `fix_trailers()` calls it only when the register is on issues. It catches `OSError`, writes `unknown` and sets `report["fixes_unknown"]` with the reason. It falls back to git history, so a file register is unchanged.
  - **Retrospective:** `fixed_bugs()` is the one place that fills a past line's `unknown` from the entry. It never replaces a recorded value and reads GitHub once per command. `bugs_retro()` and `report_figures()` both read through it, including the history before the window.
  - **File register:** `fixed_bugs()` returns None before it asks GitHub for anything, and `bugs_retro()` then adds no `unknown_details` key.
  - **Unknown bugs:** `_unknown_fixes_text` names how many fixed bugs have unknown details and why, and says the affected figures are lower bounds.
