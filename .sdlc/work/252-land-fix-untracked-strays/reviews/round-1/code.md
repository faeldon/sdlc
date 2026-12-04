VERDICT: PASS

I found no Critical or Required findings. The intent's Outcome and Approach are implemented in `cmd_land_fix()`.

- **`--ask`:** it writes `build/land-<k>.untracked` once, from `_status_entries()`. It leaves out the change's folder and `STATE_FILES`, and it doesn't rewrite the list on a rerun.
- **`--commit`:** every tracked path outside the folder goes into `fixed`, as before. Untracked paths not on the list are added. An untracked path that is on the list is refused and named. With no list, every untracked path outside the folder is refused.
- **Refusal order:** the refusal comes before `_amend_record()`, so nothing is amended when a stray is present.
- **Unchanged:** the empty-fix path and `_amend_record()` are untouched.
- **Docstring:** `cmd_land_fix()`'s docstring is updated.

## Notes
- NIT: plugins/factory/scripts/landing.py:1896: a file listed at `--ask` that the builder then edits in place is refused as a stray, although the builder wrote the edit. That is the safe direction and it is undocumented, so one docstring sentence would do. {docs S low}
- Done well: the test covers all three cases: a stray refused with nothing amended, no list refused, and an amended new file after the stray is removed. It also asserts a single commit and a clean tree.
- Read `build/round-1.gate.md`: `GATE: PASS` (`./check.sh`, exit 0). I ran no tests myself.
