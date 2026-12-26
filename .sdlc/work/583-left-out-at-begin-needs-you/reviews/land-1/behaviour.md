VERDICT: PASS

The change does what the intent asks. A change that `train --begin` leaves out is recorded as a stop, and the needs rule words that stop from its reason and way on. I found no CHANGE or DECISION.

- FINDING: The landing's rebase merged 580's behaviour with this change's. A conflict git can't settle now stays in the train (580) instead of being left out. So begin's need text and its `refusal` ejection row apply only to the other refusals from `fresh_branch`, such as `refused`. The intent already says to build on that.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command, so I ran the closest path the change's own tests exercise. I didn't run the full suite, because the landing gate's record is green.
- The Landing pointer: the intent asked for it to name the way on. It disappears instead, because `_close_line` drops `rebase and ship again` whenever the change has a need. The need carries the way on. The approver already listed this under "SHOWN", so I'm not raising it.
- The board's next-step line for a begin stop still offers close by hand. That is filed as a seed, so I'm not raising it.
- D1 and D2 are answered in `decisions.md`, so they are settled.

## Evidence
- I read `build/land-1.md`, `build/land-1.gate.md` and the diff from the rebase point.
- The gate record shows `./check.sh --remote` with exit 0 on this build and `GATE: PASS`.
- The rebase merged 580's and 583's additions to `train.py` and the factory README, and kept both. The diff has no conflict markers. `_record_left_out` reads only `left`, so it doesn't touch the changes 580 keeps in the train (`kept`).
- I ran `uv run --group dev pytest -q -n 0 tests/test_land.py tests/test_board.py tests/test_sdlc.py -k "left_out or begin_stop or begin"`. It gave 7 passed and 1435 deselected.
- The tests cover three things:
  - the left-out change needs you, at both `test` and `shipped`;
  - the stop is recorded in `runs/land-step.md`;
  - the stop names its way on.
- By reading the code, `_record_land` with `after=` writes the `eject` record. `_record_ejection` adds the `refusal` row. `needs_of()` words the need as `landing stopped at begin: <reason; way on>`, with commas turned into `;` so `status` can join needs.
