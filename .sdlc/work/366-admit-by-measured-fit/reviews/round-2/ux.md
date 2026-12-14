VERDICT: PASS

## Notes

**Read**
- Both round-2 screenshots, at 1280x800 and 390x844.
- `intent.md`, `spec.md`, `decisions.md` and my round-1 review.
- `plugins/factory/scripts/factory.py`: the `machine_slots()` wait loop, `_cpu_busy()`, `_waiting_cores()`, `_note_ticket()` and `read_ticket()`.
- The machine-budget passages in `plugins/factory/README.md` and `docs/REFERENCE.md`.
- Where `scripts/board.html` and `scripts/sdlc.py` word the cause and the split between measured fit and fixed weight.

**States the screenshots don't show**

Neither screenshot has a held slot or a waiting step, so I judged the machine line, the queue strip and `cores busy` from code only, including how the longer line wraps on a phone.
- **Nothing held or waiting:** there is no machine line or strip.
- **Held:** `status` and the board split the slots into measured fit and fixed weight.
- **Waiting on cores:** the terminal gives the cores in use, the target and what the step needs. It now adds `CPU is stalled` when that is the reason, which answers my first smaller finding from round 1.
- **Nested check:** it never waits on cores (D3, an open default), so it can't sit behind another session's check.
- **Wait runs out:** it ends with the same slot-wait error as before.

**Smaller findings (none required)**
1. `factory.py:5653-5667`: the "in use" figure in `waiting for cores` now includes cores that steps ahead in line are only waiting for. It can exceed what is really running, even `12.0 of 10 in use`. Wording such as `in use or owed to steps ahead` would be clearer.
2. `factory.py:5642-5651`: a reading that fails mid-wait still switches to the fixed weight without saying so. The last line printed can still say `waiting for cores`, or give the old slot count.
3. `docs/REFERENCE.md:314-322`: the summary says a step starts once its cores fit, but omits that a lone step and a check inside an agent's session never wait on cores. The README says both.

**Done well:** `measured fit`, `fixed weight` and `cores busy` mean the same thing in the terminal, on the board and in the docs. The README also says plainly when a step waits, when it never does and what it falls back to.
