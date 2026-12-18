# Plan

> How 443 is built, written after reading the code: three slices, each tested on its own.

## What reading the code showed

- A builder's (and the resolver's, and a landing fix's) prompt carries the worktree's path only
  through `check_line()`, which names `factory.FACTORY_SCRIPT`. The spec, review, arbitrate and
  approve prompts carry no path of the checkout.
- A slug is `slugify()`'s: lowercase `[a-z0-9-]` only. So a guard a slug can hold is one made of
  those characters alone. A phrase with a space (`two things`, `name it`), a capital (`R2`, `D3`,
  `Reconsider`) or a `:`, `/` or `.` (`Reworked:`, `src/b.py:2`) can't come from a slug.
- The guards a slug can hold today are the register ids the nit-offering tests guard
  (`NAMED_NIT`, `OFFERED_NIT`, `ELSEWHERE_NIT`, `N_FILE`) and the commit id
  `test_a_landing_review_reads_the_change_from_its_rounds_own_base` guards (`moved`). None of
  them is on a prompt that carries the path yet, so none is red today; each would go red the day
  its prompt gains `check_line()` and a slug holds the id.
- All three readers of `mode` (`_stalled_changes()`, `cli_status()`'s loop, `board.py`'s
  `_entry()`) already compute it by one rule, `"factory" if runs/ else "manual"`, in three copies.
  The nit's premise (the non-JSON path reads it from the reading) doesn't hold: the literal wins
  the dict merge. The outcome, one helper, still holds as a cleanup.
- `MACHINE.md` drifted in two places: the strip and `status`'s `Machine` line now say `slots by
  measured fit` (411), and the cores message can end `; CPU is stalled`. The hand gate's slot and
  memory lines add `, up to <wait>`, and a step with no CPU reading says so once; the page names
  neither.

## Files to change

- `tests/factory_helpers.py`: `slug_holding(monkeypatch, *words)`, which points
  `factory.FACTORY_SCRIPT` at a worktree whose slug holds the words, and `unpathed(prompt)`, the
  prompt with that path (as `check_line()` quotes it) taken out. Reuses `sdlc.slugify()`.
- `tests/test_factory_decisions.py`, `tests/test_factory_seed.py`: the four exposed assertions
  read `unpathed(prompt)`, each test run under `slug_holding()` of its guards. `moved` in
  `tests/test_land.py` is left: a 40-hex commit id on a land-review prompt, which carries no path,
  in a file with its own copy of `factory.py` that `slug_holding()` can't reach.
- `tests/test_prompt_paths.py` (new): the proving test and the guard against a new exposed
  assertion (its own file, since `tests/test_prompts.py` loads a script under test of its own).
- `plugins/factory/MACHINE.md`: the strip, the `Machine` line, the cores message, the hand gate's
  suffix, the no-CPU-reading line.
- `tests/test_gate_queue.py`: the page's quotes rendered from the code's own helpers.
- `scripts/sdlc.py`: `run_mode(folder)`; `_stalled_changes()` and `cli_status()` call it.
- `scripts/board.py`: `_entry()` calls `sdlc.run_mode()`.
- `tests/test_stalled.py`: `status`, `status --json` and the board agree, and no copy is left.

## Work order

1. **The sweep.** Red: `test_a_slug_never_reaches_a_swept_assertion` builds a builder's rework
   prompt under `slug_holding()` of every guarded word and asserts the raw prompt holds each and
   `unpathed()` none (fails: no helper). Green: the two helpers. Then the meta test that scans
   `tests/` for a slug-holdable literal guarded `not in` a prompt not read through `unpathed()`
   (red on the four constants), and the sweep that turns it green.
2. **`MACHINE.md`.** Red: the test rendering `_slots_text()`, `_use_text()`, `_place_line()`,
   `ROOM_LINE` and `status`'s `Machine` line and finding each in the page (fails on the `Machine`
   line). Green: the page's quotes.
3. **`run_mode()`.** Red: the agreement test and the no-copy check. Green: the helper, three
   callers.

## Tests

- `test_a_slug_never_reaches_a_swept_assertion`: a slug's words reach a builder's prompt only
  through its path, and `unpathed()` takes exactly that out (Outcome 1).
- `test_no_prompt_assertion_guards_a_word_a_slug_can_hold`: every guard a slug could hold is
  checked on `unpathed()` (Outcome 1, for tests yet to come).
- `test_the_guard_finds_an_exposed_assertion`: the scan can fail.
- The four swept tests, each under `slug_holding()` of its guards (Outcome 1).
- `test_the_machine_doc_quotes_what_the_code_prints` (Outcome 2).
- `test_status_json_and_the_board_read_mode_as_status_does` (Outcome 3).

## Rollback

Nothing outside the repo: `git revert` undoes it all.
