DECISION: READY

**Why:** All four outcomes are built and tested. The reviewers' account is all `VERDICT: PASS`, and the gate record shows `./check.sh` green. Only test files changed, so no plugin script, contract or doc changed. The one open item is the `test_retro` flake that the builder noted. It is outside this change and is filed below.

**Open items:**
- None unresolved. Two reviewer NITs remain and are minor:
  - code reviewer: `tests/test_factory_seed.py:1166` copies the held-seed test's setup. A shared helper would drop the duplication.
  - docs reviewer: `tests/test_modules.py:915` cites REFERENCE.md's *The machine's share*. Check that it still matches `[machine] slots`.

**Decisions to confirm:**
- D1 is ticked, decided by the person with `seen`. There are no open defaults.

**For the person at ship:**
- Look first at `tests/test_gate_queue.py`, where the releaser thread replaces the 1.0 s timer. The unchanged `noted == [...]` assertion is what still proves the waiter waited on `slots`.
- Then look at `tests/test_holding.py`'s new `round_check` test.
- No published interface is touched.

- IMPACT: none — test-only change, so nothing anyone receives changed.

- UNDONE: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` still flakes. With 408's `_git` it now says why: `git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD` (seen once on 2026-12-17, while the machine was loaded; the test passes alone). A guess, not checked: git's detached background `gc --auto` repacks the scratch repo's refs while the next commit reads `HEAD`. If so, setting `gc.auto=0` in the helper `_repo()` would fix it. Out of this change's scope. → nit: tests/test_retro.py: set `gc.auto=0` in `_repo()` to stop the architecture-block test flaking on `could not parse HEAD` {tests S med}
