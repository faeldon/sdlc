VERDICT: PASS

## Notes
- The rename is complete. 429's `_names(finding, bug_text, bug_id, change)` is still defined at `retro.py:5572`, and its caller at line 5298 is unchanged. This change's helper is now `_kind_names` and all three of its call sites use the new name (lines 6368, 6403 and 6404). No stale reference remains in the tests.
- `.sdlc/setup.json` changes only the `process` guide hash. That fits the change's `guide/process.md` edit, and `sdlc.py record` produced it.
- The gate record `build/land-2.gate.md` shows PASS after a full `./check.sh` run. I didn't rerun the gate or any tests.
- Well done: the fix is a minimal rename. It leaves 429's code alone and gives this change's helper a name that says what it does.
