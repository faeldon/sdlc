DECISION: ESCALATE

**Why:** Every requirement R1–R11 has code and a test or check, and all five reviewers returned PASS with the round gate green. The one thing stopping a READY is `D1` in `decisions.md`, a blocking line that is still unticked. The spec's suite-wide re-profile is a person's step, and it replaces no test the repo could run, so it doesn't escalate on its own.

**Open items:**
- None. No CHANGE is open. The test reviewer's nit (`tests/test_git_reads.py:600`) and the docs reviewer's nit (an optional pointer in AGENTS.md to the `memo_call` docstring) are minor.

**Decisions to confirm:**
- D1: the builder found that `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` goes red when the session sets `BASH_MAX_TIMEOUT_MS`. It got 1200000 where it expected 900000. This change doesn't touch that test's code. A gate run from such a session would fail whatever this change does. The person decides whether to clear both variables in that test, here or in a later change.

**Other reasons:**
- ESCALATED: look: tests/test_machine.py: test_a_sessions_bash_timeouts_make_room_for_the_wait — it depends on the session's `BASH_MAX_TIMEOUT_MS` and `BASH_DEFAULT_TIMEOUT_MS`. The line is `D1`, so the person answers it in `/sdlc-factory:decide`.

**For the person at ship:**
- Look first at `memo_call` and `_memo_commands` in `factory.py`. `_memo_commands` wraps the loaded modules' commands as they are bound, and `landing.py` and `autopilot.py` are sensitive paths.
- Then look at `_base_tip()` and `_base_factory()` with its `_BASE_FILES` cache, keyed on (common dir, commit id, path).
- Then look at the main-thread rule in `git_memo()` and `_git_call()`.
- Two measured figures: the train of two fell from 527 to 508 git processes, and the steps fell from 146 to 142. The new bounds are 559 and 156.
- The maintainer's re-profile (10 cores, `-n auto`, `--dist load`) goes into `notes.md`'s `## Measurements`. The baselines are 231,968 git processes in total, 14,498 `rev-parse --verify` and 8,898 `show …:.sdlc/factory.toml`. Healthy means the total is markedly lower, the `show` count is a small fraction of 8,898, and the `rev-parse` count is well under half of 14,498.
- No published interface is touched, and `sdlc.py` is not edited.

- IMPACT: none — only factory internals and tests changed, so nothing anyone receives is different. The only visible effect is fewer git processes.

**Undone items:** `notes.md` has no unticked `- [ ]` item, so there is nothing to give a disposition for.
