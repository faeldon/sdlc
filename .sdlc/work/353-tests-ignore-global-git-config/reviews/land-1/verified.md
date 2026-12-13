- KEPT: behaviour: C1: tests/test_train.py:299: `monkeypatch.undo()` also strips the autouse fixture's `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_NOSYSTEM`, so the handoff test fails with commit signing on, and the other `undo()` calls (`test_train.py:1895`, `test_land.py:4630`, `test_host_cases.py:623`, `test_evidence_record.py:471`, `test_holding.py:393` and `:1078`) drop the isolation too; scope those patches with `monkeypatch.context()`, or put the isolation where `undo()` can't remove it

## Notes

- **What I ran:** `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` on its own, with `HOME`, `XDG_CONFIG_HOME` and `GIT_CONFIG_SYSTEM` pointed at the stand-in signing config the behaviour reviewer left in `/tmp/b353r.O8mNVx`. It failed: `git … commit -q -m 'ship 001-reopen'` exited 128.
- **Passing without the config:** I didn't rerun that case. The behaviour reviewer reports that it passes, and `build/land-1.gate.md` records `./check.sh` as PASS.
- **Cause:** `tests/conftest.py` sets the two variables on the same function-scoped `monkeypatch` the test uses, so `undo()` removes them. The test's later `_shipped(...)` commit then reads the person's config.
- **The other six calls:** I read the code around them and they undo the isolation in the same way. The behaviour reviewer ran five tests that call `undo()` with signing on, and only the handoff test failed. The rest still break the intent's "every test reads no global or system git config".
- **Fixing it once:** giving the fixture its own `pytest.MonkeyPatch.context()` would cover all seven calls, and any added later, without editing those tests.
