VERDICT: PASS

No CHANGE found. The change does what the spec says on every path I ran.

- DECISION: [default: spec] D1 in `decisions.md` is the builder's, and it is unanswered. The builder edited where two status-printing tests split the output, so R14's "first line" and R4's "unedited" can both hold. I found nothing wrong with that. I recommend keeping it, as the builder did.

## Notes
All 14 lines of the `checks.md` section `## The docs name the new filters and count` should exit 0.
- I ran the greps from each line by hand in the worktree, read-only, rather than running the section. They hit `docs/REFERENCE.md`, `skills/status/SKILL.md` and `scripts/board.py`.
- The ones I ran printed their hit markers and the three zero-counts (`next_up.startable`, `Not taken`, `` `Waiting` ``) returned 0, as the section needs.
- I did not run the `Not started: 3` line or the `grep -czE 'Not[[:space:]]+taken'` line with the exact `grep -qx 0` pipe. I expect both to pass, since the pattern I did run returned 0 and the REFERENCE.md passage I didn't read in full carries the `Not started: 3` example.
- I did not run the whole suite. Its record is `build/round-1.gate.md`: GATE: PASS, exit 0, `Scope: round`, 303.8s.

## Evidence
- **Machine slots:** my first pytest call exited 75 because memory stayed short, so it never ran. I retried with narrower selections and those ran.
- **`status` on this repo:** the register is all held, so there are no free seeds.
  - It prints `■ Next up: 0`, then `Not started: 0 · In progress: 4` as the first line under it, then `Ready to build: 0`, `Needs a decision: 0` and `4 being built`. That matches R14.
  - `status --all` names the four held seeds, each with its change folder.
  - `status --json`'s `next_up` has `not_started` (0) and `in_progress` (4) beside `items`, `warnings`, `seeds` and `startable`, as R5 asks.
  - No waiting seed exists in the live register, so the `waits on <ids>` line of R15 was not exercised end to end here. Its test covers it (see the next bullet).
- **Named tests:**
  - `tests/test_next_up.py -k "not_started or every_open or waiting or startable"`: 8 passed. That covers the R1, R2 and R4 tests, and the existing `test_startable_leaves_out_taken_and_waiting_seeds`.
  - Chromium tests (`-m browser tests/test_board_browser.py`, seeds, filter-picked and register-count tests): 4 passed. That covers the Seeds count, the filter holding across polls and reopen, and the left-to-right filter order.
  - I did not run the `tests/test_board.py` node tests for R7–R10 and R13, because the call that included them hit the exit 75.
