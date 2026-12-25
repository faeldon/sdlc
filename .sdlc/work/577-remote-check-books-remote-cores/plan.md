# Plan

> A Tier 1 change whose Approach touches three files and two test files: how it is built.

## Files to change

- `plugins/factory/scripts/factory.py`: `command_kind(script, remote=False)` gains the `remote`
  kind; `cmd_command_run()` passes the flag, read only for a command that would be a `suite`, from
  the base branch's `round_check` and `round_remote` (`_base()`, `_base_command()`), so a small
  command adds no git call.
- `plugins/factory/scripts/machine_pool.py`: `measured_cores()` already reads a size other than
  `suite` from its own rows alone; only its docstring names `remote`.
- `plugins/factory/README.md`: *Per-command slots* and the history passage name the new kind.
- Tests: `tests/test_machine.py` beside 566's, `tests/test_factory_gate.py` beside 571's.

## Work order

1. `command_kind()`: `remote` for a `check.sh` given `--remote` (any flag), and for
   `factory.py check` with the flag set; a script that also runs a local suite stays `suite`.
2. `cmd_command_run()` reads the flag and books by it; its row is written `size: remote`.
3. `measured_cores()`: a test that `suite` ignores `remote` rows and `remote` the rest, and that a
   `remote` with fewer than `HISTORY_MIN` rows measures nothing (fixed weight).
4. The fallback: a test pinning that `check`'s local run after a clean 75 holds the gate's
   weight less the session's, its hold declaring its cores.
5. README.

## Tests

- `test_command_kind_reads_a_remote_check` (566's own cases left as they were, all still green
  with the flag unset): outcome 1.
- `test_a_remote_command_books_by_its_own_rows`: under the prefix, a `check.sh --remote` and a
  `factory.py check` with `round_remote` are booked by weight with suite rows at hand, and write
  `size: remote` rows; a `factory.py check` without it is a `suite` admitted by fit: outcomes 1, 3.
- `test_measured_cores_keeps_remote_apart`: outcome 3.
- `test_a_checks_fallback_holds_the_gates_cores`: outcome 2.

## Rollback

Nothing outside git: rows already written `size: remote` in the machine history are read by no
reader once reverted (an older `suite` reads its own and unsized rows), and are trimmed by key.
