I built change 576: the remote gate now splits its four shards by how long each test file actually takes, not by file size. Everything is left uncommitted.

I reran every command in the evidence on its own, with no pipe. The full `check` passed: remote gate run 51786525883 plus both validates. That run, and the one before it (51785757198), were the first whose scratch commit carried the times kept here. The gate run just before those kept times for 106 test files, about 2,200 s in all. So the whole path works live: times are measured on the runner, read back from the log, kept in the git common dir, and carried in the next scratch commit.

## Slices built
1. **`split()` by time.** It takes an optional `{file: seconds}` map. A file with a time weighs its seconds. A file without one weighs its size times the measured files' seconds per byte. Left-out files still weigh nothing. With no map, or none of the files measured, it weighs plain sizes, so the split is today's exactly.
2. **The runner side.**
   - `shard_command()` reads the times from `tests/remote_gate_times.json` in the scratch tree, and ignores the file if it's missing or unreadable.
   - `shard()` adds `--junitxml` with `-o junit_family=xunit1` to pytest, adds up each file's test times, and prints one `remote-gate-time <s> <file>` line per file. Files the round left out get no line, because their time in that round covers only their fast tests. pytest's exit is unchanged.
3. **The local side.**
   - After a run that ends 0 or 1, `keep_times()` reads `gh run view <id> --log` once and takes the tagged lines from the `pytest` step (or `UNKNOWN STEP`). It merges them, newest per file, into `<git common dir>/remote-gate-times.json` through a temp file and `os.replace`.
   - Any failure there, including a `Fallback` from a call that times out, is swallowed and prints nothing. A caught signal still gets through.
   - `carry_times()` adds the kept file to the temp index, between `git add -A` and `write-tree`. With nothing kept, the scratch tree is exactly what it was before this change.
4. **Docs.** I updated the module docstring and `docs/CONTRIBUTING.md`, *The round gate off this machine*.

## Tests added, and each one's broken run
- **Split by time:** `test_measured_times_balance_what_size_gets_wrong`. I made a measured file weigh its size instead of its time, and the test went red on the shard list.
- **No times gives today's split:** `test_no_times_is_todays_split`. I made the no-times branch weigh every file 1, and it went red.
- **Unmeasured files use scaled size:** `test_an_unmeasured_file_weighs_its_scaled_size`. I dropped the `* rate` scaling, and it went red.
- **Runner reads the tree's times:** `test_a_shard_reads_the_trees_times`. I passed `None` instead of the times, and it went red on `== ["tests/test_small.py"]`.
- **Shard prints each file's time, none for left-out files:** `test_a_shard_prints_each_files_time` runs pytest for real. I removed the `not in light` filter, and it went red on the set of files.
- **A run keeps its log's times:** `test_a_run_keeps_the_times_its_log_reports[pass/red]`. I removed the `keep_times()` call, and both went red on the kept file's contents.
- **Measuring never changes an exit:** `test_unreadable_times_change_no_exit[no lines/unreadable/slow/fallback]`. I made the catch re-raise, and `[slow]` went red on its exit code. The other three cases are input conditions that the same catch covers.
- **Scratch commit carries the times:** `test_the_scratch_commit_carries_the_times`. I flipped the empty-map early return, and it went red on `TIMES_PATH in files`.
- **Without times, the scratch commit is unchanged:** the existing `test_the_scratch_commit_is_the_worktree_and_moves_nothing` still passes on its exact file set.

Each piece of code was put back with Edit and the test rerun green.

I also changed one existing test, `test_polls_are_spaced`. The new `--log` read happens once, after the verdict, and isn't a poll, so the test now leaves it out of the spacing check and asserts that it is the last call.

## Runs
- `tests/test_remote_gate.py`: 49 passed.
- `test_remote_gate`, `test_windows`, `test_ci` and `test_round_gate` together: 461 passed.
- `ruff check` and `ruff format --check`: clean.
- `.github/workflows/gate.yml` is byte for byte unchanged.

## plan.md and notes.md
I wrote `plan.md` before the code, and the build matches it. `notes.md` has one unticked item: the kept file never drops entries for test files that were deleted or renamed. That's harmless, because `split()` only weighs files the tree has.

## Docs lists
The search found one place that restates the split: CONTRIBUTING.md's "split the test files by size", now updated. The `by size` match in `plugins/factory/README.md` is about agent commands, not shards.

- DECISION: [default: spec] Read the times from the full log (`gh run view --log`), with each shard printing one tagged line per file? Going ahead with that unless told otherwise.
  - OPTION: full log plus tagged lines — one extra `gh` call after the verdict, no workflow change; the log is larger than `--log-failed`'s
  - OPTION: one compact line per shard — the same full-log read, since gh can't filter, with one long line that's harder to read
  - WHY: gh offers no narrower read without changing `gate.yml`, and one line per file is the simplest to parse and check
- DECISION: [default: spec] Keep only each file's newest time, rather than a rolling median? Going ahead with newest unless told otherwise.
  - OPTION: newest per file — the simplest; one noisy run moves a file's weight
  - OPTION: median of the last few runs — steadier; adds history to the state file and code to roll it
  - WHY: noise in one file shifts only its own placement, and every round refreshes the times
- DECISION: [default: spec] The scratch commit carries the times at `tests/remote_gate_times.json`. Going ahead unless told otherwise.
  - OPTION: `tests/remote_gate_times.json` — beside the helper that reads it; JSON, so neither ruff nor the suite reads it
  - OPTION: a dot file at the root — further from any test's view; a new name at the top of the tree
  - WHY: it keeps the file next to the code that owns it
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 576
$ uv run --group dev pytest -q tests/test_remote_gate.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ git diff --quiet -- .github/workflows/gate.yml
```
