
**Resolved**
- *How far should the map be cut?* By a rule, not a single paragraph: no paragraph over 30 lines, and the Architecture section 400 lines at most (R1). Today only the factory paragraph is over 30; the longest of the rest are *Closing* and *Retrospectives* at 26 each. Both numbers are a proposal for you to set. Thirty leaves every other paragraph alone. Four hundred leaves about 30 lines of headroom once the factory is cut to two paragraphs, so a later change that adds to the map has to cut something else. A higher cap delays that.
- *Point at a constant, or keep the list and pin it?* Keep the list and pin it, in both REFERENCE.md and the factory README (R7 to R9), because a host can't easily read the code. A count that stands in for a list becomes the list. Neither doc starts naming constants it doesn't name today, and R10 checks the spelling of any it does.
- *Where does the factory paragraph's detail go?* Where its subject's detail already lives: each module's docstring for that module's rules, the README *Mechanism* for the commands, and a new README section for what `sdlc` reads and writes of the factory's (R4), which only `AGENTS.md` holds today. `factory.py`'s docstring gets nothing new. See the table in Design.

**Nits**
- Took 2026-12-20-40 (the intent names it in its Problem), as R11. The grep for "core's copy" alone misses some stale lines: `tests/test_board.py:3140` says "a pinned copy" but calls `sdlc.run_records.read_land_stop`. So R11 also covers "the board's copy" and "board's pinned copy". `tests/test_gate_queue.py`'s module docstring, which the nit names, is already right. `tests/test_machine.py:170` ("core's copy" of `key_line()`) describes a copy that is still real, so it's reworded to name `sdlc.py` rather than dropped.
- No other nits were offered on these paths, and none was taken unasked.

**Left for you**
- The two caps in R1, 30 lines and 400 lines.
- Whether the factory map may be two paragraphs (factory and Autopilot) or must be one. I proposed two, because autopilot's limits are a boundary of their own.
- No design notes were named, so none were read.
