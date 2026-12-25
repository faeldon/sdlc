VERDICT: PASS

Every requirement in the intent's Approach and Constraints has a test that would fail without it, and I found no test that can't fail. I did not re-run the suite. The gate record (`build/round-1.gate.md`) shows attempt 2 as `Verdict: PASS`, `Exit: 0`, `./check.sh --round --remote`, 407.1 s. It has no test count, because its output went to the session that ran the check.

## Notes

Requirement to test mapping:
- **Split by measured time:** `test_measured_times_balance_what_size_gets_wrong` compares the size split with the time split, and also checks a file in `light`.
- **Fallback to size, scaled so the two mix:** `test_an_unmeasured_file_weighs_its_scaled_size` uses numbers where raw bytes would give a different answer.
- **No times gives today's split exactly:** `test_no_times_is_todays_split` covers `None`, `{}` and a map naming none of the files, each with and without a `light` file.
- **The runner reads the tree's times file:** `test_a_shard_reads_the_trees_times` covers the file present, missing and corrupt.
- **Per-file time lines:**
  - `test_a_shard_prints_each_files_time` runs real pytest.
  - It includes a failing file.
  - It asserts no line for a left-out file.
  - It asserts the exit is pytest's.
  - It parses the output back through `log_times`.
- **The dispatching side keeps the times:** `test_a_run_keeps_the_times_its_log_reports` is parametrized over a green and a red run. It checks:
  - merge semantics;
  - ANSI stripping;
  - the `UNKNOWN STEP` fallback;
  - a line from another step ignored;
  - a malformed line ignored;
  - nothing printed;
  - the exact `--log` call.
- **Measuring never changes an exit:** `test_unreadable_times_change_no_exit` covers no lines, a failed read, a `Fallback` raised during measuring, and a run that never reached its tests (75, with no `--log` call).
- **The scratch commit carries the file and moves nothing:** `test_the_scratch_commit_carries_the_times` checks the file in the pushed tree, a snapshot of the checkout before and after, and that the file isn't in the working tree. The existing test for the commit's exact file set covers the no-times case.
- **Polls stay spaced:** `test_polls_are_spaced` was adjusted so the one post-verdict `--log` read is not counted as a poll.

There are no `checks.md` sections. Nothing here is an acceptance check, so none is needed.

- NIT: tests/test_remote_gate.py: the "slow" case monkeypatches `log_times` to raise `Fallback`, so it never exercises the real `gh` timeout path in `keep_times` {tests S low}
- NIT: tests/remote_gate.py:`carry_times`: its swallow-on-failure branches (a `hash-object` or `update-index` failure) have no test {tests S low}
