---
id: 270
slug: register-moves-no-regate
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 270 — A landing train doesn't gate again when the base branch moved only by register commits · plan

> Written after reading `cmd_land_close()`, `_train_moved()`, `_train_reading()`, `_run_end()`,
> `land_question()` and the train tests that drive them.

## Files to change

- `plugins/factory/scripts/landing.py`:
  - `register_only(root, old, new, live)` (new, beside `_tree_changed()`): reuses `_is_ancestor()`
    and `_z_listing()`, compares paths to `factory.INBOX.as_posix()`. `live` is the live changes'
    state entries (`state["changes"][n]` for `n` in `train_live(state)`); each with `on` and
    `stacked` must leave the register alone between them.
  - `_train_followed(root, state, tip)` (new, three lines): `expected = tip`, `register_moves += 1`
    (`.get(…, 0)` for a train begun before this change), `write_train()`.
  - `cmd_land_close()`: in both places it calls `_train_moved()`, `register_only()` first. Before
    the close, a register-only move calls `_train_followed()` and falls through to the existing
    amend, rebase past and `sdlc.py close`. In the race, `_train_followed()` then emits
    `{"change", "state": "moved", "register_only": true, "moves"}`, exit 0. Docstring names it.
  - `_train_moved()`'s docstring: the exception.
  - `_train_reading()` and `_run_end()`: `register_moves` beside `moves` (`.get(…, 0)`), in the
    reading, the exit summary and the fallback `keys`.
  - `land_question()`: R7's clause after "up to `<moves>` times"; its docstring.
  - `_train_begin()`: `"register_moves": 0` in the initial state.
- `plugins/factory/skills/land/SKILL.md`: Step 2's quoted question gets R7's clause; the `close`
  bullet says a register-only move is rebased past at the close.
- `plugins/factory/README.md` (108–110): the train re-stacks and re-gates on a move, but past a
  move that touches only the register it rebases each change as it closes.
- `AGENTS.md`, factory paragraph: "past the `Close` commits before it" + "and past a move of the
  register alone".
- `docs/REFERENCE.md` (~810): "how often the base branch has moved out of `[land] moves`,
  register-only moves aside".
- `tests/test_train.py`: new tests (below); `test_a_move_mid_train_re_stacks_the_rest_and_counts_once`
  rewritten for R4; the question pin (line ~422) updated.
- `tests/test_land.py`: two new tests; the question pins (~693, 720, 752) updated.

## Work order

1. **R1, `register_only()`**: the unit test of its six cases (red: no function), then the function.
2. **R7, the question**: update the four pins and add `test_the_land_question_names_register_moves`
   (red), then the clause in `land_question()` and the skill's quoted form.
3. **R2 + R3, a register-only move before the close**: `test_a_register_only_move_lands_with_no_new_gate`
   (red: today B re-stacks and is gated again), then `_train_followed()`, the branch in
   `cmd_land_close()`, `register_moves` in begin, reading and `_run_end()`.
4. **R4**: rewrite the mid-train move test to move the base with a code path beside a `File`
   commit; it stays green on the old path (its red is shown by treating the move as register-only,
   which would fail the test's "one more gate" assert).
5. **R6**: `test_a_change_carrying_the_register_re_stacks_on_a_register_move`: a change whose own
   commit edits the register, a `File` commit before its close, `stack` named again.
6. **R5, the race**: `test_a_register_only_move_racing_close_closes_next` (red: today `stack`),
   then the race branch.
7. **R8**: `test_a_register_only_move_outside_a_train_still_stops` (passes from the start: it pins
   behaviour that must not change).
8. Docs: README, AGENTS.md, REFERENCE.md, the skill's `close` bullet.

## Tests

- R1: `tests/test_train.py::test_a_register_only_move_is_told_from_any_other` — six cases.
- R2, R3: `tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate` — a train of
  three under `[land] moves = 1`, an idea filed before B's close and another before C's: one gate,
  B stacked and reviewed once, one gate attempt per live change, no `land-2/`, the first-parent
  subjects, the register keeping both ideas, `moves == 0`, `register_moves == 2` in the last
  reading before `done`.
- R4: the rewritten `test_a_move_mid_train_re_stacks_the_rest_and_counts_once`.
- R5: `tests/test_land.py::test_a_register_only_move_racing_close_closes_next`.
- R6: `tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move`.
  `sdlc.py ship` refuses a register edit, so the test amends one into B's landing commit by hand
  before the train begins, as a branch from before the held-entries rule could carry it. Its red,
  and R4's, were shown by a temporary edit taking clause (c), and the diff's path test, out of
  `register_only()`.
- R7: `tests/test_land.py::test_the_land_question_names_register_moves`, the updated pins, and an
  acceptance check in `checks.md` for the skill's quoted form.
- R8: `tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops`.

## Rollback

`git revert` undoes all of it: no data, record format or state file outside the repo changes
shape but for one added key, `register_moves`, in the train state in the git common dir, which the
reverted code ignores (it reads named keys). A train under way across the revert just follows the
next move as before.
