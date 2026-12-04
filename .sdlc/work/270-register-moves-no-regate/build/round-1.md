I've built all eight requirements and left them uncommitted. The script refused my first evidence because six of the cited test runs were piped, so I ran each one again unpiped, and all pass. When `main` moves only by register commits (`File`, `Update`, `Retire`), a landing train now rebases each change as it closes. It doesn't stack anything again, run another gate or open another landing review. A move that touches any other path is handled as before.

## What was built

1. **Spotting a register-only move (R1).** A new function, `register_only()` in `landing.py`, says yes only when three things hold:
   - the new tip descends from the tip the train expected;
   - the two trees differ in `.sdlc/work/inbox.md` or nowhere;
   - no change still in the train edits the register in its own commits.

   If git fails, the move counts as an ordinary one.
2. **The land question (R7).** Right after "up to `<moves>` times" it now says "(a move that touches only the register rebased as each change closes, never gated or reviewed again)". It says this whether the tip is gated or not. The skill's Step 2 quotes the same text. I updated the four tests that pin the question's wording.
3. **A register-only move before a close (R2, R3).** `land --close` records the new tip as the one it expects and adds one to a new `register_moves` count. It then runs the rebase and close it already did. A train starts with `register_moves` at 0, and a train begun before this change reads it as 0. The train reading and the loop's exit JSON both print it. These moves never add to `moves`, so filing ideas can't stop a train under `[land] moves`.
4. **A move with any other path (R4).** I rewrote `test_a_move_mid_train_re_stacks_the_rest_and_counts_once` so each move is a `File` commit plus a commit touching a code path. All its old asserts still hold.
5. **A change that carries the register (R6).** Ship refuses a register edit, so the test adds one to B's landing commit by hand before the train begins. A `File` commit before B's close then makes B stack again.
6. **The race after a refused close (R5).** `land --close` prints `{"state": "moved", "register_only": true, "moves": 0}` and exits 0. The next reading says `close` for the same change, and that close merges.
7. **Outside a train (R8).** Nothing changes: a register-only move still stops with "moved since … was gated".
8. **Docs.** I updated the factory README, the land skill's `close` bullet, the factory paragraph in AGENTS.md and the line in REFERENCE.md that counts moves against `[land] moves`.

## Tests added and what they prove

- **`test_a_register_only_move_is_told_from_any_other` (R1):** covers the six cases. It failed before the function existed.
- **`test_a_register_only_move_lands_with_no_new_gate` (R2, R3):**
  - Setup: a train of three under `[land] moves = 1`, with an idea filed before B's close and another before C's.
  - It checks:
    - one gate, at the tip;
    - B stacked and reviewed once, with no `reviews/land-2/`;
    - a single PASS gate attempt;
    - the first-parent order;
    - both ideas still in the register;
    - `moves` 0 and `register_moves` 2, both in the reading and in the loop's exit JSON.
  - It failed before the fix, because the train stopped past `moves = 1`.
- **The rewritten R4 test:** passes as built. With the path check temporarily removed from `register_only()`, it failed ("one move, counted once for the train"). I restored the code.
- **`test_a_change_carrying_the_register_re_stacks_on_a_register_move` (R6):** with the check on changes still in the train temporarily disabled, the train reached `done` without stacking B again. I restored the code.
- **`test_a_register_only_move_racing_close_closes_next` (R5):** failed against the committed `landing.py`, which printed `moves: 1` and no `register_only`.
- **`test_a_register_only_move_outside_a_train_still_stops` (R8):** passes on both the old and the new code, which is the point: that behaviour must not change.
- **`test_the_land_question_names_register_moves` (R7):** failed before the clause was added.
- **`checks.md`:** one acceptance check, that the skill's quoted question includes R7's clause.

The broader run of `test_train.py`, `test_land.py` and `test_skills.py` (815 passed, 1 skipped) went to the background, so I don't cite it below. The script's gate runs the whole suite anyway.

## plan.md

I wrote it before any code. The only addition since is a note on how the R6 test is set up and how I showed the R4 and R6 tests can fail. Nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_is_told_from_any_other
$ uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
$ uv run --group dev pytest -q tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once
$ uv run --group dev pytest -q tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move
$ uv run --group dev pytest -q tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops tests/test_land.py::test_a_move_racing_close_reads_as_moved
$ uv run --group dev pytest -q tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
$ uv run --group dev pytest -q -n 4 tests/test_train.py::test_a_register_only_move_is_told_from_any_other tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops tests/test_land.py::test_a_move_racing_close_reads_as_moved tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
$ rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py
