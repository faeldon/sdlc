VERDICT: PASS

Round 1's one kept change is done. The `commands.bisect_check` sentence in `docs/REFERENCE.md` (around line 815) is re-wrapped at about 100 characters like the rest of its paragraph. I checked the line lengths in 805–822, and the longest is 99.

The rework in `plugins/factory/scripts/train.py` and `tests/test_train.py` is sound. `pushed_leaks()` fails closed: when git can't list the files, it returns `UNLISTED`, which is a hit, so the gate goes red. Change folders are excluded from the pushed-file scan, because `factory.forbidden_lines()` already covers them. The tests cover both a term in a pushed file and a clean run through the remote. A separate test covers the fail-closed case, where git can't list the files.

## Notes
- NIT: plugins/factory/scripts/train.py:1379: `leak_lines()` is still a thin wrapper over `leak_scan()`. Its other caller, `_train_gate` (around line 977), uses it as a boolean. That is fine, but `leak_scan` is the real API now. {refactor S low}
- Done well: the scan reads only terms from the main checkout and never quotes the text. A hit names only `<path>:<line>`, and the test asserts the term never reaches the record or the readings.
- Ran: the three tests selected with `-k "pushed_file"` in `tests/test_train.py` passed. I read the gate record for the round and did not run the gate.
