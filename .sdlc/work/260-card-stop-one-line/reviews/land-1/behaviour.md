VERDICT: PASS

The change does what its Outcome says. In a real browser, a mending card shows one neutral state line and a stopped card shows one red `needs you:` line. Each card's problems sit in a fold that is closed by default, and a long command is cut to its first words with the full text in its `title`. No CHANGE or DECISION to raise.

## Notes
- `checks.md` does not exist for this change (Tier 1), so there is no check to read.
- The spec's Approach names no further end-to-end command. I ran the browser tests that exercise the card itself, `test_a_stop_is_one_line_and_its_problems_fold` and `test_an_open_fold_stays_open_across_a_poll`, along with the other tests in that file. All four browser tests passed, none skipped.
- The mending card (`013-draft-rename`) shows "mending the builder: asking it again for round 1's reply" with no `.flag` and no red text.
- The stopped card (`006-draft-purge`) has exactly one red line, its `needs you:` line.
- Each fold opens to its problems word for word, and opening one does not open the drawer. A fold the person opened stays open, with focus kept, after the board refreshes.
- The suite's result is the gate's record, `build/land-1.gate.md`, which reads `GATE: PASS`. I did not run the whole suite myself.
- The two open questions in the intent (linking `runs/stopped.md`, and whether a parked card is neutral) are not answered by the change. They are questions, not requirements, so I am not raising them here.

## Evidence
$ uv run --group dev pytest tests/test_board_browser.py tests/test_board.py -q -k "stop or fold or poll"
$ uv run --group dev pytest tests/test_board_browser.py -q -rs
$ cat .sdlc/work/260-card-stop-one-line/build/land-1.gate.md
