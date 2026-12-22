The security finding and the test nit are both fixed, and the work is still uncommitted. The finding was right: my tests reproduced it before the fix.

## Kept changes
- **security C1 (`landing.py`):** fixed in `_patch_item()`, as the reviewer suggested. An untracked file the base ignores is now left out there, so the signal, the `.amended` record and what gets staged are one list. The file stays in the worktree.
  - `test_a_put_back_changes_unreviewed_patch_is_a_signal` no longer deletes `out/gate.log`. It checks the file is in neither `HEAD` nor `.amended`.
  - The arbiter asked me to check the first landing commit too. There, `.amended` named a file the commit didn't hold; that is fixed, with its own test.
- **test nit (`test_patch_round.py`):** rounds 1 and 3 now each stop on their own review's changes, with a red-gate stop between them. The fourth ask record must hold both lines.

## Also fixed in the same code
- **Tracked files:** I filter only untracked files, not everything `_unlanded()` returns. That filter would also have dropped a tracked file the patch deletes, so the deletion would have been left out of the commit. The old signal already missed that case, and it now has a test.
- **Later rounds:** a file left in the worktree is listed as `UNTRACKED` when the next round opens, and the amend would then have refused it as a stray. Files the base ignores are now exempt from that check.
- **Git failure:** if git can't say which of a round's paths it tracks, the round now counts as unreadable, so the landing asks. This one has no test.

## Broken runs
All were put back, and the tests pass again.
- **R5, the filter:** before the fix, `test_a_put_back_changes_unreviewed_patch_is_a_signal` and `test_a_first_landing_names_no_patched_path_the_base_ignores` were red.
- **R5, tracked files:** I applied the filter to tracked files too, and `test_a_patch_amends_in_a_tracked_file_the_base_ignores` went red.
- **R5, the stray exemption:** I removed it, and the put-back test went red with the refusal naming `out/gate.log`.
- **R4, the nit:** I restored the old `break`, and `test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them` went red with only one of the two lines.

## Tests and notes
The two runs below gave 523 passed, and 507 passed with 1 skipped. After them I only rewrapped one docstring line for lint. I updated `plan.md` for the shared list and the new tests. The docs needed no change, and `notes.md` still has its one open line.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_modules.py -n 4
$ uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -n 4
$ uv run ruff check . && uv run ruff format --check .
```
