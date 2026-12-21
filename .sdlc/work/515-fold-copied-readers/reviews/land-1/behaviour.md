VERDICT: PASS

I found no failures. The spec names no end-to-end command, so I ran the tests that exercise the gate's `Untracked:` count, the landing's untracked-path reads and the merged record readers on the rebased `HEAD`. All 237 passed.

## Notes
- **Gate:** the record I have, `build/round-1.gate.md`, is `GATE: PASS` for `./check.sh --round` with scope `round`, from the build round. I did not run the gate or the whole suite.
- **Rebase:** my search of `plugins`, `scripts`, `tests`, `docs`, `AGENTS.md` and `README.md` found no use of `_unseen_paths`, `_all_untracked_outside` or `_untracked_outside`. The remaining uses of `_terms`, `shown_items`, `resolved_files` and `capped_park` in the factory scripts go through `run_records`, so nothing that came in from main still calls a removed factory copy.
- **The changed git command:** the gate's count now comes from `_status_entries()` (`git status --untracked-files=all`) with every change folder exempt. That matches the spec's R2, and its test passed.
- **`checks.md`, read and not run:**
  - `## The copied readers are gone`: I expect exit 0. The removed names appear nowhere in `plugins/factory/scripts`, and the factory copies of the four merged readers are deleted in the diff.
  - `## No doc names a removed reader`: I expect exit 0. The diff rewrites each docstring and the `CONTRIBUTING.md` line that named a removed or renamed reader.
  - `build/land-accept.md` records both passing at this `HEAD` (attempt 3, by the train).

## Evidence
```
$ cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder tests/test_factory_park.py tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/515-fold-copied-readers; grep -rnE '\b(_terms|shown_items|resolved_files|capped_park)\b' plugins/factory/scripts tests scripts | grep -v '^scripts/run_records.py'
```
