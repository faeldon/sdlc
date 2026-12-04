VERDICT: PASS

The board now draws a stopped-early run as a neutral line that folds, and a card's own problems fold under it. The new browser tests pass against the built page.

## Notes
- **`checks.md`:** the change has none, so there is nothing to read or run.
- **Gate:** `build/land-1.gate.md` records `GATE: PASS`. I did not rerun the whole suite.
- **What I ran:** only the new and neighbouring browser tests, which drive the fixture board page.
  - A stopped-early card (014-draft-notify, two reasons) shows no red line. It has one `.state` line, `stopped early, for the approver: 2 reasons`, and a closed fold (`2 reasons it stopped early`) that opens to each reason.
  - A single reason shows as one neutral line in full, with no fold. This answers the intent's open question.
  - A card with problems (011-draft-preview) folds them under `2 problems`, each in full with a long command cut and whole on hover. Its only red line is `needs you: fix its 2 problems`, which sits under Needs you as the spec says.
  - A fold that is open stays open across a poll.
- **Not run by me:** I did not reproduce the code diff for `tests/test_board.py` in full. The truncated part of the diff only changed the assertion that pins the `needs you:` line, and the gate covers it.

## Evidence
$ uv run --group dev pytest tests/test_board_browser.py -q -k "stop_early or problems_fold or open_fold"
