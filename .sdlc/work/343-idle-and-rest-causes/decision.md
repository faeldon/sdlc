DECISION: READY

**Why**
The reviewers found code and a test for each of R1–R11, and every round 2 review is `VERDICT: PASS`. Round 1's one kept change, a test for the `max(first, opened)` clamp, is in, and round 2's gate is green. What remains is minor nits and one test-isolation fault in code this change didn't touch.

**Open items**
None. No CHANGE is unresolved.

**Decisions to confirm**
None. The change has no `decisions.md`.

**For the person at ship**
- **First in the diff:** `scripts/closing.py` (a `[review] sensitive` path): `_lead_line()`, `_ready_split()` and the new `_asked()` and `_idle_split()`. The reviewers report no git step, lock or push touched.
- **Approved interface, the `Sdlc-Lead` trailer:** it gains five `idle_*` fields and `wait_gate`, and `Sdlc-Coverage` can now say `idle_split=failed`. Approved in the spec's *Contracts touched*. `Close` commits written with these fields keep them even after a revert.
- **Approved interface, retro's output:** `process.lead.idle_causes` and the "Idle by cause" sentence, approved in spec R9 and R10. The `(of <n>)` wording for differing counts is explained in `plan.md`.
- **The full gate:** the round gates ran `./round-check.sh` only, so `./check.sh` waits for the landing's gate. If commit signing is on then, the adoption test below can fail it again.
- **Nits left, not blocking:**
  - a docstring at `scripts/closing.py:449` wasn't rewrapped;
  - two test assertions are looser than they could be;
  - `docs/FEATURES.md:188` doesn't mention the idle split.

**Release impact**
- IMPACT: minor — `Close` commits and `/sdlc:retro` now show idle time split by cause, and nobody on the previous release has to do anything differently.

**Undone items**
The four `notes.md` lines describe one fault, so it is filed once and the other three are dropped as duplicates. The first item wraps over several lines, and its text below is its `- [ ]` line.

- UNDONE: pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails, as in round 1's first gate attempt. Point `GIT_CONFIG_GLOBAL` at an empty file for the test, or set `commit.gpgsign=false` in the scratch repo. → bug: med: tests/test_adoption.py: The no-tracker adoption test reads the person's global git config and fails when commit signing is on
- UNDONE: `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the → dropped: duplicate of the adoption-test bug filed from the `tests/test_adoption.py:454` item
- UNDONE: pre-existing: tests/test_adoption.py:423: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and the test fails. → dropped: duplicate of the adoption-test bug filed from the `tests/test_adoption.py:454` item
- UNDONE: pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's attempt 1; the builder also put it in `notes.md`) → dropped: duplicate of the adoption-test bug filed from the other `tests/test_adoption.py:454` item
