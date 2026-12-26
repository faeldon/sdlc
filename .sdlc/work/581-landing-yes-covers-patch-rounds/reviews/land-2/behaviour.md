VERDICT: PASS

## Notes

- **Acceptance check "The landing's docs say the train patches":** I expect it to pass. All seven docs contain "in place", "fourth" and "terms", and none still says "landing never edits code".
- **Conflict resolution in `build/land-2.md`:** `factory.py` and the factory README have no conflict markers. The changes from the two sides sit next to each other, as `land-2.md` describes.
- **Gate record:** `build/land-2.gate.md` reads `GATE: PASS`. It has three attempts, all `Scope: bisect` with exit 0. I took the suite's result from it and didn't rerun the gate.
- **Not run:** a real train patching a change in place. `tests/train_driver.py` and `tests/test_train.py` cover that path.

## Evidence

- **Docs check:** I ran the check's grep logic by hand over the seven docs. Every term was found, and "landing never edits code" appears nowhere.
- **Conflict markers:** a grep for `<<<<<<<`, `=======` and `>>>>>>>` in `plugins/factory/README.md` and `plugins/factory/scripts/*.py` found none.
- **Tests:** I ran `pytest -n 2 tests/test_patch_round.py tests/test_train.py`. 442 passed and 1 was skipped. These two files hold the patch-round and train behaviour this change touches, including the factory merge.
