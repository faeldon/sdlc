DECISION: READY

**Why:** The code and docs reviewers both returned PASS in round 1, and the round gate is green. All three outcomes are covered. The PowerShell call is asserted next to the Bash one. The `_GIT_MEMO` exemption now names both memos and why each is safe. A new test holds the deploy lock and asserts "its lock couldn't be taken" in both the report and the record. No production code changed. I read the files and ran no tests. `notes.md` and `decisions.md` don't exist, so there are no open decisions and no undone items.

**Open items:**
- None. One nit, F1 from the code reviewer (the PowerShell check in `tests/test_metrics.py` is gated by `command.split()[0].lower() in metrics.PS_WRITES`), is marked `minor` in `findings.md` and is below the factory's filing bar.

**Decisions to confirm:** none.

- SHOWN: F1 (nit, code reviewer) — the PowerShell assertion in `tests/test_metrics.py` is gated by the row's first word. Rows that start with a quoted string, such as the `'x' | Out-File ...` row, skip it quietly, so a separate parametrized PowerShell test would fail by name. It is recorded as minor and does not block landing.

**For the person at ship:** Look first at `tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped`. Then look at the reworded `EXEMPT["_GIT_MEMO"]` in `tests/in_process.py`, and at the PowerShell rows in `tests/test_metrics.py`. The change touches no published interface.

- IMPACT: none — tests and one exemption's wording only. Nothing a holder of the previous release receives has changed.
