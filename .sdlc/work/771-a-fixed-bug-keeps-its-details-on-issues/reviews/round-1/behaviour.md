VERDICT: PASS

## Notes
- `checks.md`: there is none, so I read no acceptance checks.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (attempt 1, `Scope: round`, exit 0). I didn't run the gate or the whole suite.
- The Approach names the outcomes to test: a direct landing, a train, a pull request, a rerun after the entry was retired, GitHub unreadable at close and at the retrospective, and a past `unknown` filled in. I found tests for each of these except the train case, which has no test of its own.
  - The train and pull request landings share the same `fix_trailers()` call as a direct landing. `land_change._pr_commit` now passes `c.report` to it, so the unknown-detail note reaches the report there too.
- With the register in a file, `fixed_bugs()` returns None before it asks GitHub for anything. It adds no `unknown_details` key, so the figures are as today. `test_a_file_register_s_unknown_fix_asks_github_nothing` covers this.
- The retrospective helper fills only the details recorded as `unknown`, so a recorded value is never replaced. It reads GitHub once per command (`_once`), and it also reads the history before the window, since the rate compares against it.
- I didn't run a real GitHub path. The tests use the `gh` fake, so I couldn't check the live read against a real register.

## Evidence
- Since `HEAD` equals the base commit, I read the uncommitted working-tree diff against `363ac61e`. It touches `closing.py`, `land_change.py`, `register_github.py`, `retro.py`, two skill docs, `REFERENCE.md` and two test files.
- I ran `pytest -n 2 tests/test_bugs.py tests/test_register_github.py`, the two files this change extends, and got 277 passed.
  - The new tests cover the close, a rerun after retirement, an unreadable GitHub, an id with no entry, the by-id lookup open or retired, and the `OSError` raised when GitHub can't be read. They also cover the retrospective filling a past `unknown`, counting and naming what stays unknown, and a file register asking GitHub nothing.
- The code matches the spec:
  - `entries_of()` uses the register cache when it is fresh and holds every id, and otherwise makes one listing of holders in any state.
  - `fix_trailers()` catches `OSError`, writes `unknown` and sets `report["fixes_unknown"]` with the reason.
  - `bugs_retro()` and `report_figures()` both read the fixes through `fixed_bugs()`.
  - The retrospective report text says the affected figures are lower bounds.
