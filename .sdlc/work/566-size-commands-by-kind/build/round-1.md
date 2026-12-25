I've re-run the three commands without pipes and all exit 0: ruff check, ruff format check, and the full gate (`factory.py check 566`). 566 is built and left uncommitted. Agent commands are now measured in two groups, a full test suite or a small command, so a quick command no longer reserves what a full run used. The wait wording now says `cores reserved`.

**What changed:**
- **Sorting commands.** A new function in `factory.py`, `command_kind()`, labels each agent command `suite` or `small`. A `suite` is any of these:
  - a `check.sh`
  - `factory.py check`
  - `pytest` given no test path, or more than one worker by `-n` (`auto`, `python -m pytest` and `-nauto` included)

  Everything else is `small`. It reads the command inside the `eval` the Bash tool wraps around it. `cmd_command_run()` passes the size through `command_hold()` to `machine_slots(size=)`.
- **The history.** The size is stored as a new field, `size`, next to `step` rather than as a new step value. `step: command` is unchanged in the hold, `MACHINE_USE` and `MACHINE_WAITS`, so no reader of those changes. That answers the intent's open question.
  - A small command counts only rows marked small.
  - A suite also counts the old unmarked `command` rows, so it starts from today's cautious estimate.
  - A size with too little history falls back to the fixed weight.
  - The history is trimmed per `(step, level, size)`.
- **Wording.** `CAUSE_WORDS["cpu"]` is now `cores reserved`, in `sdlc.py` and in the board's copy. The wait line reads `waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)`.
  - To show the reserved total and the load separately, I renamed `_cpu_busy()` to `_reserved_cores()`, which now returns only the cores other holds have reserved.
  - The caller still takes the larger of that and the load, so admission behaves as before.

**Replay of 2026-12-25.** On 26 consecutive `command` rows from that day, the shared key gives every command 10.11 cores. Split by size, small commands come to under 2 cores and the suite to about 10. History rows don't record the command text, so the replay counts rows of 8 cores or more as suites.

**Each piece fails its test when broken.** Every break failed on an assertion, and the code is restored:
- **Sorting:** dropping the `-n` worker check failed `test_command_kind_sorts_a_suite_from_a_small_command` on `pytest tests/test_x.py -nauto`.
- **Old rows count for the suite:** reading only rows of the exact size failed `test_measured_cores_counts_by_size` and `test_replaying_the_days_history_by_size`.
- **Wiring:** passing `size=None` in `cmd_command_run()` failed `test_a_small_command_starts_beside_a_running_suite[true-True]`. The small command waited and exited 75.
- **History field:** not writing `size` failed `test_a_sized_block_adds_its_size_to_the_history`.
- **Trim:** dropping `size` from the trim key failed `test_the_history_trims_by_size`, which kept none of the suite's 5 rows.
- **Words:**
  - Putting `cores busy` back failed `test_status_names_a_cpu_wait`; the board's copy is pinned by `test_the_boards_cause_words_are_statuss`.
  - Taking the load out of the wait line failed `test_a_step_waits_while_its_cores_dont_fit` and `test_declared_cores_count_above_the_load[4.0-True]`.

**A problem I hit while checking this.** The first time I broke the code, the admission test's `./check.sh` command was let through and ran this worktree's real `check.sh`. That run hung until the harness killed it, and nothing was left running. The test now runs from an empty folder and uses `true` as its small command.

**Docs updated:**
- `plugins/factory/MACHINE.md`: the two sizes, the new cause, the wait line, the `_reserved_cores()` rename and the worked case.
- `plugins/factory/README.md`: *Per-command slots*, the measured-fit paragraph and the causes.
- `docs/REFERENCE.md`: the new cause word.
- The `factory.py` comment and the `machine_pool.py` docstrings say the same.

**`plan.md`** is written. Since the first draft I added the empty-folder note on the admission test and the renamed `_reserved_cores()` check to its Tests section. Nothing went into `notes.md`. 560 edits the same two functions, so the two land together as a train, as the intent says.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 566 > /tmp/566-check.log 2>&1
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "command_kind or counts_by_size or replaying or sized_block or trims_by or starts_beside or cores_dont_fit or count_above_the_load or cpu_busy or reserved_cores or old_writer" tests/test_gate_queue.py::test_status_names_a_cpu_wait tests/test_gate_queue.py::test_the_boards_cause_words_are_statuss
$ uv run --group dev ruff check . --output-format concise
$ uv run --group dev ruff format --check .
$ ! git grep -n "cores busy\|_cpu_busy\|in use, this step needs" -- scripts plugins docs tests README.md
```
