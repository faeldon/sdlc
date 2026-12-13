DECISION: ESCALATE

**Why**
The build meets R1–R17 by the reviewers' account, round 2 is all `VERDICT: PASS`, and nothing Critical or High is open. It waits only on two open defaults that are yours to decide: how far the change reaches (D1) and what close writes into the `Sdlc-Lead` trailer (D2).

**Open items**
None: no reviewer has an unresolved CHANGE.

**Decisions to confirm**
- ESCALATED: D1: this is about scope, whether the board covers the hand gate. The spec's Design leaves it out, but `runs/spec-questions.md` left that question to you and no answer is recorded. Keeping it out means the band undercounts while a hand gate runs; adding it means core writes two more factory-shaped files.
- ESCALATED: D2: this sets what the `Sdlc-Lead` trailer, a published format kept in history, holds for a change with no wait rows. The build writes the four machine fields as 0; the other option leaves them out, which would change how the retrospective shares the causes.
- SETTLED: D3: `status` splits every park line at `; ` (`scripts/sdlc.py:12166`), so R9's literal `, retry` would break that two-line layout. `plan.md` explains the departure, and the words naming the machine and the cause are unchanged.

**For the person at ship**
- **Read first:** `machine_slots()` in `plugins/factory/scripts/factory.py`, which now publishes the cause, hold, reading and wait row inside the slot wait. Then the splits in `scripts/closing.py`; `landing.py` changes only the `precheck` call and wording.
- **Browser test never run:** `tests/test_board_browser.py::test_a_machine_wait_shows_on_its_card` skipped in the build for lack of Chromium. The behaviour reviewer did see the `slots full` card and band lines in real Chrome. The `memory pressure` line has not been seen rendered; CI installs Chromium, or run the test locally before landing.
- **Your look (R8):** neither UI screenshot shows the new lines, so check them at both widths and in dark mode during the two-build look.
- **Full gate:** both build rounds ran `round_check` only, so the full `./check.sh` is still to come at landing.
- **Interfaces the approved spec already covers:**
  - The `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory` trailer fields (R12, *Contracts touched*), apart from the zero-or-absent point in D2.
  - The narrowing of `idle_slot` for changes with wait rows (R13, *Contracts touched*).
  - `machine` and `machine_wait` in `/state.json` (R7, R8).
  - The ticket's `cause`, the hold and reading files, and `runs/machine-waits.jsonl` (R1, R4, R5, R10).

**Release impact**
- IMPACT: minor — a person can now see on the board, in `status` and in the retrospective when and why a change waits for the machine.

**Undone items**
- UNDONE: The hand gate (`sdlc.py`'s `_hand_slot()`) still takes slots with no hold and writes no → seed: Count the hand gate's slots and wait cause on the board
- UNDONE: `machine_slots()` writes `MACHINE_READING` on every memory read (every `SLOT_POLL` for a step → dropped: R5 asks for each reading to be written, and nothing shows the write costing any load
- UNDONE: A row of `runs/machine-waits.jsonl` keeps seconds per cause, not spans; close lays a row's → dropped: the plan chose this layout, the retrospective reads the exact seconds, and only close's split of an alternating wait is approximate
