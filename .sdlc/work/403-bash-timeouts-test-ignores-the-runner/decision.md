DECISION: ESCALATE

**Why:** The change is test-only and sound. Every outcome in `intent.md` is built in `tests/test_machine.py`, the code review passed, and the final gate attempt is green. Unticked decision D1, a finding the builder raised, is still waiting on the person.

**Open items**
- None. Round 1 had no CHANGE requests from the code, behaviour or docs reviewers.
- The docs reviewer could not read the diff, because its shell was refused slots. Its PASS rests on the intent's claim that only the test file changes. The code reviewer read the diff and supports that claim.

**Decisions to confirm**
- ESCALATED: D1: the builder found that `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed once in the gate, with `git commit` exiting 128, and passed alone. The line is still unticked in `decisions.md`, and only the person can answer or acknowledge it before landing. The test is outside this change, and the carried-forward nit below covers its fix.

**Other reasons**
- None beyond D1.

**For the person at ship**
- Read the diff of `tests/test_machine.py` first. Look at the `runner` parameter on the bash-timeouts test, the two new `plain` captures, and `test_a_claude_newer_than_the_finding_keeps_it`.
- No published interface is touched, and the intent's Contracts section says none.
- Landing should retire the ten nits the intent names. No reviewer checked that.

- IMPACT: none — the change is test-only, and nothing anyone receives changed.

**Undone items**
- UNDONE: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed once in round 1's gate (a `git commit` in its scratch repo exited 128, on the sixth `_close`), and passed run alone (36.7s). Its `_git` helper raises `CalledProcessError` with `capture_output=True`, so the gate's tail shows no git stderr and the cause can't be read. A later change could make `_git` put git's stderr in the failure, so the next flake names itself. Not this change's: it touches only `tests/test_machine.py`. → nit: tests/test_retro.py: make the `_git` helper put git's stderr in its failure {tests S med}
