VERDICT: PASS

The kept security change was made. `_patch_item()` now leaves out untracked paths that the base ignores. The signal (`patch_unreviewed()`), the `.amended` record, the first landing's plan and the amend's staging therefore share one list.

It goes further than the suggested `_unlanded()` subtraction, and rightly. Only untracked paths are filtered, so a tracked file that a patch round deletes is still named and amended in. The stray check in `_amend_patch()` exempts ignored files. Without that, a file left in the worktree would block a later round.

I found no new Critical or Required finding in the reworked paths.

## Notes

- NIT: plugins/factory/scripts/landing.py:1527: the set of kept rounds that done ask records name is built here and again in `patch_round.patch_kept()`; one helper would keep "offered" and "signalled" from drifting apart {refactor S low}

**Done well:** the put-back test covers the whole sequence. It runs unreviewed, then an unreadable ask record, then the refusal under `--by auto`, then the amend, then a later unreviewed round followed by a reviewed one. It also asserts that the ignored file is in neither `HEAD` nor `.amended`, and is still in the worktree.

**Not tested:** the new `git couldn't read which of patch round k's paths it tracks` branch has no test, as the builder's report says.

**Gate:** `build/round-2.gate.md` records PASS for `./check.sh --round` (round scope).

**Ran:**
- `git status`, `git diff --stat` and `git diff` on `landing.py`, `tests/test_land.py` and `tests/test_patch_round.py`.
- `uv run --group dev pytest -q -n ${SDLC_CPUS:-2}` on these four named tests, all of which passed:
  - `tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`
  - `tests/test_land.py::test_a_patch_amends_in_a_tracked_file_the_base_ignores`
  - `tests/test_land.py::test_a_first_landing_names_no_patched_path_the_base_ignores`
  - `tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them`
