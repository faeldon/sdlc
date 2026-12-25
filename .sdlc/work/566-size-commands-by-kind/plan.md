---
id: 566
slug: size-commands-by-kind
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 566 — Size each agent command by its own kind, not one shared estimate · plan

> The build's plan for a Tier 1 change whose Approach touches more than a couple of files: what
> changes, in what order, and which test proves each outcome.

## Files to change

- `plugins/factory/scripts/factory.py`: a pure `command_kind(script)` (`"suite"` or `"small"`)
  beside `cmd_command_run()`, which calls it on the Bash tool's script and passes it to
  `command_hold()`, which passes it to `machine_slots()` as `size`.
- `plugins/factory/scripts/machine_pool.py`: `machine_slots(..., size=None)`;
  `measured_cores(rows, step, level, size=None)` counts a row by its `size` too, a row with none
  counting for `None` and for `"suite"`; `_use_end()` writes `size` on the history row when
  given; `_append_history()` trims by `(step, level, size)`. `_cpu_busy()` becomes
  `_reserved_cores()` (the holds' declared total, or None), so the `waiting for cores` line can
  name the reserved total and the load apart; the caller takes the larger as before.
- `scripts/sdlc.py`, `scripts/board.html`: `CAUSE_WORDS["cpu"]` is `cores reserved`.
- `tests/test_machine.py`: the classifier, `measured_cores()` by size, the trim, admission of a
  small command beside a suite, the new wait line (two existing tests' expected line).
- `tests/test_gate_queue.py`: `status` says `cores reserved`.
- `tests/test_modules.py`: `_cpu_busy` renamed in the module's name list.
- `plugins/factory/README.md` (*Per-command slots*, the causes), `plugins/factory/MACHINE.md`
  (measured fit, the causes, the wait line), `docs/REFERENCE.md` (the causes): the two kinds and
  the new words.

The key is a field beside `step` in the history row, `size`, not a new `step` value: `step`
stays `command` in the hold, `MACHINE_USE` and `MACHINE_WAITS`, so every reader of those
(`run_records.py`, retro, the board, close's `Sdlc-Use`) is unchanged, and only the history,
which `run_records.py` never reads, learns the size. The field is `size`, not `kind`, since
`kind` already means `agent` or `gate` in the use row.

The suite shapes: a word `check.sh` (any directory), `factory.py check`, or `pytest` (as a word,
`python -m pytest` included) whose arguments up to the next `&&`, `||`, `;`, `|` give no path or
`-n`/`--numprocesses` above 1 (`auto` and `logical` count as above 1). An `eval`'d word is read
as its own script, since the Bash tool hands the command `eval`'d. A `-k` alone gives no path, so
it is a suite, the conservative side. A redirect (`>`, `2>&1`) and its target are skipped, and a
bare word counts as a test path only when it looks like one (a `/`, a `::` or a `.py` end), so the
value of an option the classifier doesn't list (`--cov src`, `--junitxml r.xml`) never reads as a
path; a bare `tests` is a suite too (round 1's review). Whether a word exists on disk is not read:
`--cov src` names a folder that does, and the classifier stays pure. Unparsable quoting falls back to `str.split()`.

## Work order

1. `command_kind()` with its parametrized test (the intent's shapes plus `python -m pytest`,
   `-nauto`, `uv run --script … factory.py check 566`, a `-k`-only run).
2. `measured_cores()` by size, the history row's `size` and the trim by it, each tested.
3. `machine_slots(size=)` / `command_hold(size=)` / `cmd_command_run()`: a small command with low
   small history starts beside a running suite hold where an unsized one waits.
4. The words: `CAUSE_WORDS`, the board's copy, the wait line with reserved and load; docs.

## Tests

- Classification: `test_command_kind_sorts_a_suite_from_a_small_command` (parametrized).
- A missing kind's history falls back: `test_measured_cores_counts_by_size` (untagged rows count
  for the suite, never for small; small with too few rows is None, so fixed weight).
- Replay: `test_replaying_the_days_history_by_size` (the last 30 `command` rows of 2026-12-25,
  those of 8 cores or more read as suites): small about 1, suite about 10.
- Trim: `test_the_history_trims_by_size`.
- Admission: `test_a_small_command_starts_beside_a_running_suite` (through `cmd_command_run()`,
  `true` against `./check.sh`, run from an empty folder so a suite admitted by mistake finds no
  `check.sh` to run: a broken build once ran the worktree's own).
- The reserved total apart from the load: `test_a_hold_says_how_it_was_admitted`'s
  `_reserved_cores()` assertion (was `_cpu_busy()`'s).
- Words: `test_status_names_a_cpu_wait` (`cores reserved`), the board test, and the wait line in
  `test_a_step_waits_while_its_cores_dont_fit`.

## Rollback

`git revert` covers it. History rows written with `size` stay in `MACHINE_HISTORY` after a revert;
the old reader matches by `step` and `level` alone, so they count as `command` rows again, as
today. Nothing else is written outside the repo.
