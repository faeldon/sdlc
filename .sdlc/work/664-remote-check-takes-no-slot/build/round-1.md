A `remote` command, meaning `check.sh --remote` or a `factory.py check` where the base branch names `round_remote`, now runs through `command-run` without booking anything. It runs the same way a slot-free read does: no hold, no ticket, no history or use row, and no `SDLC_MACHINE_HELD`. `factory.py check` still books its own gate slot whenever it runs the gate here, whether `remote_pays()` chose to run it here or the remote exited 75. The targeted tests pass; the full suite did not run (see below).

## Slices built

1. **`command-run` runs a `remote` command unheld.** In `cmd_command_run()` the command's kind is now worked out before deciding whether to hold. Both a slot-free read and a `remote` kind go through `_run_unheld()`. Nothing else in `command-run` changed: a `suite` or `small` command is held and sized exactly as before.
2. **Code with no reader left.** No `command_hold()` caller passes `size="remote"` any more. `measured_cores()` has no `remote`-only branch to remove, because its general size filter also serves `small`. So what goes is the tests and docs that treated a remote booking as a path that still runs.
3. **Docstrings and docs brought in line:**
   - in the scripts: `cmd_command_run()`, `command_kind()`, `_run_unheld()`, the `COMMAND_ENDS` comment, `measured_cores()` and the `machine_pool` module docstring;
   - `plugins/factory/README.md`: per-command holds, the wide room, the history sizes, the measured-fit paragraph, the `command` rows and `child_env`;
   - `docs/REFERENCE.md`: slot-free reads and the per-command use rows.

## Tests

- **`test_a_remote_command_runs_unheld`** (`tests/test_machine.py`) replaces `test_a_remote_command_books_by_its_own_rows`. For `check.sh --round --remote`, and for `factory.py check` with `round_remote` set, the command finds no hold and no ticket in the pool and is not told `SDLC_MACHINE_HELD`. It also writes no history row and no use row. A `factory.py check` without `round_remote` is still held as a `suite` admitted by fit. It went red before the change: 2 failed, on "a remote command held or queued for the pool".
- **`test_a_checks_fallback_holds_the_gates_cores`** (`tests/test_factory_gate.py`) now runs twice: with `MACHINE_HELD=1` (gate weight 3) and with it unset, as `command-run` now leaves it (weight 4). Both check that the local run after a 75 holds `("gate", "check", …, 12)`. This pins behaviour that already existed, so it passed before the change.
- **Trimmed:**
  - `test_measured_cores_keeps_remote_apart` now only checks that a `suite` ignores old `remote` rows, which are still in the history file.
  - `test_only_a_small_command_takes_the_wide_room` no longer books a `remote` command.

## Prove it can fail

- **Remote commands run unheld:** I changed `if size in (None, "remote")` to `if size in (None,)`. Both remote cases of `test_a_remote_command_runs_unheld` failed on their assertion, "a remote command held or queued for the pool". Restored, green.
- **The local leg after a fallback holds a gate slot:** I changed `cmd_check()`'s `machine_slots(..., "gate", ...)` to `"agent"`. Both cases of `test_a_checks_fallback_holds_the_gates_cores` failed on the holds assertion, one showing `kind: agent, weight 1`. Restored, green.
- **`./check.sh` passes:** left to the round's gate (below).

## Notes

- **A small new hold.** Under `command-run` the session no longer holds an agent slot during a remote `factory.py check`. So `_remote_check()` now takes one agent slot of its own for the remote leg (`step: remote-gate`, measured by that step's history, about 0 cores, so 1 slot), the same as a gate's remote leg. This is the gate's own rule, not the ~10-core booking, and how a gate step books is unchanged.
- **The full run didn't happen.** Both tries of `factory.py check 664` stopped after about 300 s with "the machine's slots stayed short". This session's own prefix runs the base branch's `command-run`, which still books the remote check by its measured size: the bug this change fixes. The round's gate will run the full check.
- Nothing left in `notes.md`.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k test_a_remote_command_runs_unheld`: before the code change, 2 failed and 1 passed; after it, all passed.
- The two broken runs above: 2 failed each, on their assertions; green once restored (`… test_a_checks_fallback_holds_the_gates_cores tests/test_machine.py::test_a_remote_command_runs_unheld`: 5 passed).
- `uv run --group dev pytest -q -p no:randomly -n 4 tests/test_machine.py tests/test_factory_gate.py`: 871 passed.
- `uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_modules.py tests/test_windows.py`: 628 passed.
- `uv run --group dev pytest -q --static`: 8 passed.
- `uv run --group dev ruff check` on the touched scripts and tests: clean after rewrapping two docstring lines. `ruff format`: unchanged.
- Docs search for restatements: `git grep -n` for "577", "`remote` command", "remote one", "slot-free" and kind/booked phrasing across `plugins/factory`, `scripts`, `docs`, `README.md` and the tests. Each restatement found was updated; the remaining hits are the new 664 wording.
- `factory.py check 664`: exit 75 twice, "the machine's slots stayed short for 30x s, so the command didn't run".
