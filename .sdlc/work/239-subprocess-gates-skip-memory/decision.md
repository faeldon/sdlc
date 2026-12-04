DECISION: READY

**Why:** All three round-1 reviewers returned PASS, and the gate record is green. Each Outcome has code and a test. The child-gate test first shows its stand-in pressure reading makes the child wait, then shows the child doesn't wait under the fixture's environment. `memory_pressure()` still never raises, and a real gate with the variable unset keeps 237's wait.

**Open items:**
- None. Two reviewer NITs remain, neither a CHANGE: code's NIT at `tests/test_factory_gate.py:1096` (in-process patch is wider than needed), and code's NIT at `tests/test_train.py:2132` (other `train --run` tests keep their old cleanup, which D2 settles).

**Decisions to confirm:**
- SETTLED: D1: The intent's Constraints require the switch to be one a host never sets by accident, and documented where it lives. `docs/CONTRIBUTING.md` documents it, and the docs reviewer confirmed `REFERENCE.md` needs no edit because host behaviour is unchanged.
- SETTLED: D2: The `try`/`finally` is in `_killed_at_its_gate`, the helper the Windows twin shares. The builder's grep of `"--run"` found no other test that starts `train --run` in the background. The behaviour reviewer found no stray `gate.py` or `train --run` process after the test.

**For the person at ship:**
- Look first at `memory_pressure()` in `plugins/factory/scripts/factory.py` and `scripts/sdlc.py`. The early return on `SDLC_NO_MEMORY_READING=1` sits inside the `try`, and the two copies must stay identical.
- Then look at the `no_memory_reading` fixture in `tests/conftest.py` and the `finally` in `_killed_at_its_gate`.
- No published interface is touched. The variable is a contributor-only switch, named in `CONTRIBUTING.md` and kept out of `REFERENCE.md`.
- No `notes.md` exists, so there are no undone items to carry.
- The prompt names no irreversible paths, so no recovery lines are needed. `plan.md`'s Rollback is a plain `git revert`.
- The behaviour reviewer couldn't force real memory pressure, so it didn't check the claim that `./check.sh` passes under pressure. It relied on the green gate record.

- IMPACT: none — only the test suite's setup and cleanup changed, and a host's real memory wait behaves as before.
