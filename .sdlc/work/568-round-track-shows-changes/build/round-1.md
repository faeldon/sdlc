A past round that sent work back now shows amber on the board's round track. When any reviewer said CHANGES, that round's reviews cell takes the changes tone, and the arbitrate cell does too when the arbiter kept anything. A clean round stays green, and the words don't change: every cell still reads `✓ reviews n/n` or `✓ arbitrate`.

I built nothing new this session. The four changed files are as round 1 left them, and nothing is committed. I reran each command the report rests on, one by one with no pipe, and each exited 0. The full `factory.py check 568` ran last and nothing was edited after it: 9907 passed, 89 skipped, ruff clean and both plugin validations passed.

## What changed

- **The track** (`scripts/board.html`): a new helper, `saidChanges(r)`, says whether any of a round's reviewers said CHANGES. `stepCell()` takes an optional `tone`, which is added as a class next to the state class, never in place of it. Four places use the tone:
  - `pastRow()`'s reviews and arbitrate cells, for both `B<n>` and `L<n>` rounds;
  - `patchRow()`'s reviews cell;
  - the reviews cell of the round in progress in `roundRows()`, once it is done.

  The CSS rule `.step.done.changes` uses only the existing `--changes` and `--changes-bg` colours, so it works in light and dark mode.
- **The drawer's rounds table**: a reviewer's `CHANGES n` cell gets `class: "changes"`, and so does the arbiter cell when it kept anything. A `.rounds-table td.changes` rule colours them.
- **`docs/REFERENCE.md`**: the paragraph on the board's round track (line 1543) now says what the tone means. I searched the docs for places that describe the track or the rounds table, and this was the only one that needed changing. No count or list changed.

## Tests

- `test_a_round_that_sent_work_back_takes_the_changes_tone` (`tests/test_board.py`, run under node): puts a round that sent work back next to a clean one in every kind of row and in the table. It also checks that the words and the clean round's classes are unchanged.
- `test_a_round_that_sent_work_back_reads_amber` (`tests/test_board_browser.py`, in a real browser): uses fixture 008, where round 1 said CHANGES and the arbiter kept it, and round 2 passed. B1's reviews and arbitrate cells show the changes background and B2's reviews cell the plain green one. In the drawer, the `CHANGES 1` cell is amber too.

## Proof each test can fail

In round 1, I broke each piece of code with an Edit, saw its test fail on the assertion, then put the code back with an Edit:
- **Past round, reviews cell:** passing `null` as the tone made the node test fail on `sent["✓ reviews 2/2"]`.
- **Past round, arbitrate cell:** changing `kept > 0` to `kept > 9` made it fail on `sent["✓ arbitrate"]`.
- **Patch round, reviews cell:** passing `null` made it fail on the reviews cell of `patched[0]`.
- **Round in progress:** making the `state === "done"` check never match made it fail on `now[0]`'s `✓ review`.
- **Tone added beside the state, not replacing it:** making `stepCell` put the tone in place of the state failed with `'step changes' == 'step done changes'`.
- **Table, arbiter cell:** forcing the class to `null` made it fail on the table cells.
- **Table, reviewer cell:** matching `"CHANGED"` instead of `"CHANGES"` failed the same way.
- **Track colour:** renaming the `.step.done.changes` rule made the browser test fail on B1's reviews background.
- **Table colour:** renaming the `.rounds-table td.changes` rule made it fail on the `CHANGES 1` cell.

## Runs this session

- **Board tests:** the two new tests and four existing ones (`test_the_drawer_shows_a_rounds_table`, `test_a_cards_rounds_are_one_block_of_rows`, `test_a_patch_row_says_each_step`, `test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech`) all passed, 6 of 6.
- **Doc tests:** `test_feature_map.py` and `test_nothing_local.py` passed, 23 of 23.
- **Lint:** ruff check and ruff format are clean on both test files.
- **Full check:** green, 9907 passed and 89 skipped.

## Plan and notes

- **`plan.md`:** this is a Tier 1 change, but it touches four files, so it has a short `plan.md`. The only difference from it is that `docs/REFERENCE.md` was added to the files to change.
- **Notes:** nothing left in `notes.md`.

I raised no decisions this round, and there are no `- UNTESTABLE:` lines and no `- PERSON:` steps.

## Evidence

```
$ uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber tests/test_board.py::test_the_drawer_shows_a_rounds_table tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows tests/test_board.py::test_a_patch_row_says_each_step tests/test_board.py::test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
$ git grep -n -i "rounds table\|round's row\|amber\|changes tone" -- README.md docs plugins/factory/README.md
$ git grep -n 'B<n>\|`B1`\|round row\|one row a round' -- README.md docs plugins/factory/README.md
$ uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
$ uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 568
```
