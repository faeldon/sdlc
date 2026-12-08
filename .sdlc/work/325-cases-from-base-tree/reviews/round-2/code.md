VERDICT: PASS

## Notes

All five kept changes are made:
- **Windows pipes:** `_kill_group()` returns without closing the pipes on Windows, and the portable test asserts `close()` is never called.
- **Interrupt:** `_host_scope()` kills the group on `BaseException` and re-raises, with a `KeyboardInterrupt` test.
- **`READ_ONLY` comment:** it now says the scope runs from a fresh checkout of the base branch's tip, with the change's checkout passed as `{checkout}`.
- **R5 index check:** both tests now stage a file in the main checkout before taking the before-state, so a write to the real index would show.
- **REFERENCE:** the runner's diff now includes the untracked files.

I found nothing in the reworked paths that the rework broke. Both of my round-1 nits are still true:

- NIT: scripts/sdlc.py:4475: `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason {robustness S low}
- NIT: tests/test_host_cases.py:311: where symlinks can't be made, the whole test skips, including the `cd` case, which needs no symlink; parametrize the two as R3 says {tests S low}

**Done well:** the `_stage()` helper asserts its own precondition (`A  staged.txt`), so the index check can't quietly stop testing anything.

**What I ran:** `uv run --group dev pytest -q tests/test_host_cases.py -k "windows or interrupted or removed_after or removes_its_tree or timed_out or docs_name"`: 11 passed. I also read the round-2 gate record, which is PASS with `Scope: round`. I did not run the gate or the whole suite.
