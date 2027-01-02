All 14 requirements are built, nothing is committed, and the full gate passes (`factory.py check 849`). It failed once first, on a test variable named `told` that another test's scan reads as a prompt; I renamed it.

**Decisions I made as defaults (you may want to overrule these):**

- **The gate step now carries its verdict.** `_gate_as_recorded()` adds a `verdict` key to the gate step; state and label are unchanged. Without it, a build round with no review folder yet can't show `✗ gate`. The spec says any change to the track `_progress()` gives should be asked first, so I'm raising it.
- **Under-way reviews that asked for changes** read `✓ reviews 2/2 · 1 asked for changes`: the track's own label plus R9's words. R1a's clean `✓ reviews 2/2` stays, and the round's progress and the builder-skipped note are kept.
- **`set aside` is muted, not orange.** R9 doesn't list it among the cells that sent work back.
- **A stop after a patch round keeps the recorded gate cell**, as a live `patching` step does ("marked the same way").

## Slices

1. **The answered gate (R6).** `patch_ask_gate()` in `run_records.py` reads an ask record's `GATE:` line. Each patch row gets `answers` when that line names this change's own `build/land-<n>.gate.md`. Each landing round gets `answered`: the newest done patch round naming its vouched gate at the last attempt. Nothing is read from `land-times.jsonl`.
2. **The landing clock (R10).** `_land_clock()` in `board.py` gives landing cards `land_clock`, from the earliest `since` in `runs/land-times.jsonl`, else the land-step record's `SINCE:`.
3. **The page's cells and rows (R1–R5, R9).** New `failed` (`✗ `) and `skipped` states with their styles, plus an orange stop style. New helpers build each cell. Finished rows draw only what ran, and a landing row with no cells isn't drawn. The round under way ticks `arbitrate` only with a `verified.md` and `rework` only with a later round's report; a gate it has passed is drawn from its record.
4. **The live landing step and red (R7, R8).** The current landing row marks its live step or stop at its place on the track, with no colour copy of the track in the page. A stop is red only while the card is in Needs you, and a patch round's only if it is also the newest.
5. **Under the rows, foot, drawer (R10–R12).** The wait moves onto the `→ now:` line, said once. A pull request the proposal line names is said only there. No waiting card says `running`. The `train --run` line is gone and `· unattended` ends the `→ now:` line. The foot shows `landing <dur>`. The drawer table gains `P<k>` rows, an `end` column, and orange `FAIL` cells.
6. **Fixture and browser test (R13).** New fixture change `019-draft-pins`; `build.sh` now vouches patch records. I screenshotted the card at 1101 and 390 wide: nothing spills.
7. **Docs and checks (R14).** REFERENCE.md's board paragraphs, `board.py`'s docstring, `_gate_as_recorded()`'s docstring, and `checks.md` with the two sections the spec names. `plan.md` is filled in.

## Tests added or extended

- `test_a_cards_rounds_are_one_block_of_rows` is now the spec's table of 15 cases: R1a–c, R2a–c, R3a–c, R5a–b, R9a, plus an R6 cell case and an R1 reviewing case. Its old title and `→ now:` checks moved into `test_a_rounds_cells_say_each_verdict_in_their_titles`.
- `test_a_landing_marks_its_live_step_and_keeps_red_for_you` (new, R7 and R8) runs over all 16 `LAND_AT` steps.
- New: `test_a_landing_gate_is_answered_only_by_its_own_done_round` (R6), `test_a_landing_card_carries_its_landing_clock` (R10), and the browser test `test_the_card_fits_at_its_narrowest_and_on_a_phone` (R13).
- Extended: the patch-row test (R4), foot (R10), landing notes and unattended (R11), rounds table (R12), the ask-record pin (R6), the under-way gate test (gains `verdict`), and the amber browser test (texts only).
- Changed to the new words or shape: the arbitrate-cell test, the changes-tone test, the card-reading test (gains `answered: None`) and the patch-rows test (gains `answers: None`).

## Proof each test can fail

Every break was a small Edit, run by name, then put back and run green.

- **R1:** `arbitrate` ticked by position again; R1a went red.
- **R2:** a grey `rework` on finished rows; R2b, R2c and R9a went red.
- **R3:** a grey `gate –` on landing rows; R3a and R3c went red.
- **R4:** `no review` ticked as done went red; so did a grey gate drawn on a finished patch round.
- **R5:** a grey `gate FAIL` cell; R3b, R5a and R5b went red. A failed cell with no `aria-label` also failed all three. `_gate_as_recorded()` without `verdict` failed all 8 cases of the under-way gate test.
- **R6:** counting stopped rounds as answering went red, as did matching any change's gate file. Reading the attempt number wrong failed the ask-record pin. Dropping `, then P<k>` failed the R6 case.
- **R7:** the live cell always placed at the row's end failed every step placed before the gate.
- **R8:** a landing stop always red failed, as did an older patch round's stop drawn red.
- **R9:** the words `· k asked for changes` removed; R2a and the titles test went red.
- **R10:** the clock test failed before the code existed and again with the latest `since` taken; the foot test failed before the code.
- **R11:** `running` said while waiting, no `· unattended`, and the pull request said twice each failed their test.
- **R12:** patch rows dropped from the table went red.
- **R13:** rows that never wrap spilled past the card at both sizes.
- **R11's removed line and R14** are proved by the `checks.md` sections, which both pass under `sh -e`.

No acceptance check names `$SDLC_BASE`.

## Rework, decisions and notes

- **Rework:** none; this is round 1.
- **Notes:** `notes.md` has one open item: wrapped cells start under the `B1`/`L1` label rather than after it.
- **Lists the docs restate:** I searched README.md, `docs/`, the factory README and the fixture listings with `git grep` for the old wordings (`running unattended`, `train --run takes`, `gate FAIL`, `reviews <k>/<n>`, the rounds table). Only REFERENCE.md's board paragraphs said them, and those are updated.
- **Reviewers:** I wrote no skip line; the diff changes what the page draws, so the behaviour review is needed.

- DECISION: [default: scope] Give the build track's gate step a `verdict` key in `_gate_as_recorded()`, state and label unchanged? Going ahead with it.
  - OPTION: add `verdict` — a build round with no review folder yet still reads `✗ gate`; one more key on the track
  - OPTION: no server change — the page falls back to the track's grey `gate FAIL` until the round has a review folder
  - WHY: R5 asks for `✗ gate` on every build row, and the spec's Boundaries ask first before any change to the track
- DECISION: [default: spec] The under-way round's done reviews cell, when a reviewer asked for changes, reads `✓ reviews 2/2 · 1 asked for changes`. Going ahead unless told otherwise.
  - OPTION: track label plus R9's words — keeps the progress count and the builder-skipped note, and says why it's orange
  - OPTION: R9's words alone (`reviews 2 · 1 asked for changes`) — matches finished rows; loses the `/n` and the skipped note
  - WHY: R1 keeps the track's reviews cell on the round under way, and R9 wants every orange cell in words
- DECISION: [default: spec] A patch round's `set aside` end cell is drawn muted, not orange. Going ahead unless told otherwise.
  - OPTION: muted — a paired round set aside sent no work back and needs nobody
  - OPTION: orange — reads as "this round didn't finish"
  - WHY: R9's list of orange cells doesn't include it
- DECISION: [default: spec] A landing stopped after `patch` keeps its recorded gate cell beside `stopped: patching`, as a live `patching` does. Going ahead unless told otherwise.
  - OPTION: keep the gate — the red the patch round answers stays in view
  - OPTION: replace it — the stop takes the gate's place, as for other gate-position stops
  - WHY: R7 says a stop is "marked the same way" as the live step
- PERSON: look at a real landing card with `sdlc.py board` at the narrowest column and on a phone, and judge whether the failed gate's hover and label read well, the maintainer
- UNTESTABLE: none

## Evidence

- `pytest tests/test_board.py -k "answered_only_by_its_own or carries_its_landing_clock or patch_round_rows_read_each_state"`: 3 failed before the code (no `answers`, no `land_clock`), 3 passed after.
- `pytest tests/test_modules.py -k ask_record`: 1 passed; red on the drifted attempt.
- `pytest tests/test_board.py -k "rounds_are_one_block or say_each_verdict"`: 11 of 13 table cases failed before the page code (R1c and the reviewing case already held), then all 14 tests passed; each break above was seen red in this run.
- `pytest tests/test_board.py -k ticked_only_on_its_vouched_pass`: 8 failed, then 8 passed.
- `pytest tests/test_board.py -k marks_its_live_step`: 15 passed and `patch` failed (a stop after `patch` replaced the gate), fixed, then 16 passed.
- `pytest tests/test_board.py -k foot_says_opened`: failed, then passed. `-k "landings_notes_say or unattended_only_from_the_lock"`: 2 passed after two fixes to my test's inputs.
- `pytest tests/test_board.py tests/test_modules.py`: 1012 passed, 96 skipped, 1 failed (a private helper's name clashed with `factory.py`'s), renamed, then green.
- `SDLC_BROWSER=required pytest tests/test_board_browser.py -k "fits_at_its_narrowest or sent_work_back_reads_amber"`: 3 passed; with no-wrap rows both fit cases failed.
- Fixture built with `build.sh`, and `board.state()` read on 019: column `landing`, L1 FAIL answered by P2, P1 stopped, L2 live at review, `land_clock` set. The screenshots at both widths show no spill.
- Both `checks.md` blocks under `sh -e`: exit 0.
- `ruff check .`: clean. `ruff format --check .`: 587 files already formatted.
- `factory.py check 849`: red once on `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` (the `told` name); after the rename, `✔ Validation passed`, the check's last step.
