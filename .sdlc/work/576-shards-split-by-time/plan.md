# Plan

> Tier 1, written because the Approach reaches three files: how 576 is built.

## Files to change

- `tests/remote_gate.py`:
  - `split()` takes an optional `times: dict[str, float]`. A file with a time weighs it; one
    without weighs its size times the measured files' seconds per byte (their summed times over
    their summed sizes, over the files being split); a file in `light` weighs nothing; with no
    map, or none of its files measured, the weights are the sizes exactly, as today.
  - `TIMES_PATH = "tests/remote_gate_times.json"`, the fixed path in the scratch tree, and
    `read_times(path)`, a `{file: seconds}` map or `{}` for anything unreadable.
  - `shard_command()` reads `root / TIMES_PATH` and passes it to `split()`.
  - `shard()` runs pytest with `--junitxml=<temp>` and `-o junit_family=xunit1` (which gives
    each `<testcase>` its `file`), sums each file's `time` (`junit_times()`), and prints one
    `remote-gate-time <seconds> <file>` line per file it ran and didn't leave out (a left-out
    file's round time is only its fast tests); pytest's exit is unchanged, whatever the parse.
  - `log_times(log)`: the tagged lines of `gh run view --log`'s pytest (or `UNKNOWN STEP`)
    lines, as `{file: seconds}`.
  - `Gate.times_file()`: `<git common dir>/remote-gate-times.json`.
  - `Gate.scratch_commit()`: after `git add -A` on the temp index, when the times file holds a
    map, `hash-object -w --stdin` its JSON and `update-index --add --cacheinfo` it at
    `TIMES_PATH`, on the same temp index. No times, no extra call: the tree is today's.
  - `Gate.keep_times()`: after a verdict of 0 or 1, `gh run view <id> --log`, `log_times()`,
    merge into the file (newest time per file wins, others kept), written through a temp file
    and `os.replace`. Any exception, a `Fallback` from a slow call included, is swallowed:
    measuring never changes the exit and prints nothing.
  - The module docstring says the times' path.
- `tests/test_remote_gate.py`: the stub `gh` answers `run view --log` under its own key,
  `times`; the tests below.
- `docs/CONTRIBUTING.md`, *The round gate off this machine*: "split the test files by size"
  becomes by measured time, where kept, and where.

Reused: `LOG_STAMP` and `ANSI` (log lines), `Gate.git`/`gh`/`_call`, `suite_files()`,
`round_gate.left_out()`.

## Work order

1. `split()` with times (pure), tests first.
2. The runner: `read_times()`, `shard_command()` reading the tree's file, `junit_times()` and
   `shard()` printing the lines.
3. The local side: `log_times()`, `keep_times()` after the verdict, and `scratch_commit()`
   carrying the file.
4. The docs.

## Tests

- `test_measured_times_balance_what_size_gets_wrong`: split by times differs from by size, and
  balances the times (Approach: by measured time).
- `test_the_split_is_deterministic` (kept) and `test_no_times_is_todays_split`: `times=None` and
  `{}` give exactly the size split (Approach: no times, today's split).
- `test_an_unmeasured_file_weighs_its_scaled_size`: scaled size, mixed with times (fallback).
- `test_a_shard_reads_the_trees_times`: `shard_command()` with a times file in a root.
- `test_a_shard_prints_each_files_time`: `shard()` on a scratch root, its pytest run for real,
  prints a line per file, none for a left-out one, its exit pytest's.
- `test_a_run_keeps_the_times_its_log_reports`: a passing and a red run merge the log's times
  into the common dir's file, keeping the ones not reported.
- `test_unreadable_times_change_no_exit`: no time lines, a failed `--log` read, and a log call
  that times out leave the file as it was and the exit as it would be.
- `test_the_scratch_commit_carries_the_times`: with a times file, the pushed tree holds it at
  `TIMES_PATH`, and the checkout's status, index, `HEAD` and refs are unchanged; without one,
  the R4 test's exact file set still holds.

## Rollback

`git revert` undoes it all. The one write outside a tree is
`<git common dir>/remote-gate-times.json`, which nothing else reads: delete it, or leave it.
