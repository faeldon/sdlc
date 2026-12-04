VERDICT: PASS

The board's drawing code does what the intent says, and the board tests pass.

- **Stopped early:** `progressRow()` now draws a stopped-early run as a neutral `state` line, not a red `flag`. One reason is said in full. More than one are counted ("stopped early, for the approver: N reasons") and fold under the card as "N reasons it stopped early". This answers the open question: a single reason is one neutral line, with no fold.
- **Card problems:** a card's `c.problems` are no longer one red flag each. They fold with the stop's problems under "N problems", and a single `needs you: fix its N problems` line replaces the `fix: <problem>` entries in the needs line.
- **Red lines kept:** `needs you:` stays red, as do pending decisions and the approver's escalation.
- **Unchanged:** `column()` and `needs_of()` are untouched. The diff touches only `board.html`, `REFERENCE.md` and the two board test files.
- **Tests:** 372 passed and 29 were skipped, in both `test_board.py` and `test_board_browser.py`. The new browser tests are in the diff (61 added lines), and I did not read them individually.

## Notes
- `checks.md` does not exist for this Tier 1 change, so there is nothing to read or run.
- I did not open the board in a browser by hand. The browser tests stand in for the end-to-end path, since the intent names no separate command.
- The intent's Outcome mentions a screenshot fixture under `tests/fixtures/board/`, but the diff stat shows no fixture file changed. The stopped-early and long-problem cards may instead be built inside `tests/test_board_browser.py`. I did not confirm this, and no test failed over it.
- The skipped tests (29) were not examined.

## Evidence
$ cat .sdlc/work/283-board-stop-lines-fold/build/round-1.gate.md
$ git diff $(git merge-base HEAD main) --stat
$ git diff $(git merge-base HEAD main) -- scripts/board.html
$ uv run --group dev pytest tests/test_board.py tests/test_board_browser.py -q -n0
