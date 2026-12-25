# Plan

> How 571's Approach is built: the files, the order, the tests, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `cmd_check()`: where `_round_command()` gives scope `round` and the base branch names
    `round_remote`, run it first through `_held_run()` (`kind: "agent"`, `step: "remote-gate"`,
    the session's `held_weight()` taken off, as the local run already does), told
    `_round_command()`'s `ROUND_ENV` and an agent's share. Any exit but `REMOTE_FALLBACK_EXIT`
    (or a 75 that changed the tree) decides: its output printed, its row written, its code
    returned. On a clean 75, one stderr line, then today's local path unchanged.
  - The ledger row gains `scope` (`full` or `round`), and a round row `changed`, the digest of
    the `SDLC_CHANGED` it was told (`changed_digest()`), so the landing's `land_rest_for()` reads
    the taken attempt exactly as it reads a gate's.
  - `_check_stale()`: a row of scope `round` must name the base branch's `round_remote` as it is
    now; any other row its `check`, as today.
  - `take_check()`: writes `Scope: round` and `Changed:` for a round row, as `_gate_step()`
    writes them.
- `plugins/factory/agents/builder.md`: the paragraph on the `check` command says it tries
  `round_remote` first where set.
- `plugins/factory/README.md`: the line saying `factory.py check` always runs `check`.
- `docs/REFERENCE.md`: its lines on `round_remote`, on the share each step is told, and on a
  green `factory.py check` (found by `git grep`).
- `docs/CONTRIBUTING.md`: its line listing what runs `./check.sh` plainly, which named
  `factory.py check`; in this repo it now runs `./check.sh --round --remote` first.
- The fallback after a remote 75 runs the full `check`, the Approach's "today's local path" (the
  intent's open question, raised as a `[default]` decision).
- `tests/test_factory_gate.py`: beside 559's and 567's tests; the ledger-row key set updated.

Reused, not re-derived: `_round_command()`, `_held_run()`, `REMOTE_FALLBACK_EXIT`,
`changed_digest()`, `_base_command()`, `parking.busy_of()`.

## Work order

1. A passing remote is run first and taken as the round's gate (`Scope: round`, the remote's
   command, `Changed:`), holding one agent slot, the local `check` never running.
2. A remote 75 with the tree unchanged falls back to the local `check`, as today; a red or
   tree-changing remote decides, its exit returned.
3. A remote pass is not taken once the tree changed, nor once `round_remote` changed on the base.

## Tests

- `test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate`: slice 1.
- `test_a_check_whose_remote_says_75_runs_the_check_here`: slice 2, fallback.
- `test_a_check_whose_remote_decides_returns_its_exit` (red, and a 75 that edits): slice 2.
- `test_a_remote_check_is_not_taken_on_a_changed_tree_or_command`: slice 3.
- With no `round_remote`, the 559 tests stand unchanged (bar the row's new `scope` key).

## Rollback

Nothing outside git: ledger rows already written with `scope` are read by the reverted code as
before (it ignores the key), so `git revert` undoes it all.
