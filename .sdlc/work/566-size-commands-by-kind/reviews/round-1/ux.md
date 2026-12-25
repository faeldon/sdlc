VERDICT: PASS

This change is a wording change to a wait's cause. The board and `status` now say `cores reserved` where they said `cores busy`. Two shared strings carry it, and they match.

- `scripts/board.html:1403` sets `cpu: "cores reserved"`.
- `scripts/sdlc.py:8257` sets `"cpu": "cores reserved"`.

The board's cause line and gate-queue row both read the word from that one table (`board.html:1411`, `board.html:1539`). `status` reads it from `CAUSE_WORDS` too (`sdlc.py:15365`). The cause icon's accessible label (`icon("cause-cpu", …)` at line 1414) is the same text. An unknown cause still falls back to `cause unknown`.

## Notes
- **Read:** both screenshots (1280 and 390 wide), `intent.md`, and the cause-word code in `board.html`, `sdlc.py` and `machine_pool.py`. I did not read the rest of the diff, `spec.md` (this is Tier 1, so the intent's Approach stands in) or the gate record.
- **Not seen:** both screenshots show the gate queue empty ("no step waits for a slot"), so no `cores reserved` wait appears in them. I judged that state from the code. The empty and phone-width layouts both look fine: the machine, gate queue and waiting-on-others blocks stack at 390 wide and nothing is cut off.
- **The stderr line:** I didn't read the new `waiting for cores` text in full. The `machine_pool.py:517` docstring says it gives the reserved cores and the load, which is what the intent asks for.
- **What it does well:** the cause word is one table, so `status` and the board say the same thing. `cores reserved` also fixes the misleading "cores busy", which sent people looking for load in `top` that wasn't there.
