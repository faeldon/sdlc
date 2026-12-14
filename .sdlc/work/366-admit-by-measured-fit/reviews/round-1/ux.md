VERDICT: PASS

## Notes

**Read**
- Both screenshots, at 1280x800 and 390x844.
- `intent.md`, `spec.md` and `decisions.md`.
- The relevant parts of `scripts/board.html`, `scripts/board.py`, `scripts/sdlc.py` (`machine_use()`, `print_status()`), `plugins/factory/scripts/factory.py` (`machine_slots()`, `_cpu_busy()`, `cpu_reading()`, the wait lines), and the README and REFERENCE.md sections.

**States the screenshots don't show**

Neither screenshot has a held slot or a waiting step, so the machine line, the gate-queue strip and the `cores busy` wording never appear. I judged them from the code only, including how the longer line wraps at phone width.

- **Nothing held:** `status` prints no `Machine` line. The board shows no strip unless a step is waiting.
- **Held:** both surfaces give the split between measured fit and fixed weight (R13).
- **Waiting:** `status`, the queue strip and the card all say `cores busy`. The terminal prints the cores in use, the target and what the step needs.
- **No history or no reading:** the step behaves as it did before and is shown as `by fixed weight`.
- **Wait runs out:** it raises the same slot-wait error as today.

**Smaller findings (none required)**
1. `factory.py:5648-5656`: when the wait comes from Linux's stall veto, the line can read `waiting for cores (2.0 of 10 in use, this step needs 1.0)`. The numbers say the step fits, yet it waits. Adding `; CPU is stalled` in that case would explain it.
2. `factory.py:5638-5646`: a reading that fails mid-wait switches the step to its fixed weight without saying so. If it had already printed a slot or place line, the new slot count isn't announced, and the last line may still say `waiting for cores`.
3. `sdlc.py:12352` and `board.html:753`: in `by measured fit 1, by fixed weight 7`, the numbers are slots but could be read as step counts. `slots by measured fit 1, by fixed weight 7` would be clearer.

**Done well:** the same words, `measured fit`, `fixed weight` and `cores busy`, are used in `status`, on the board and in the docs. The split is added to the existing machine line, so there is nothing new to find or learn, and it stays hidden when no slots are held.
