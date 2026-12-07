VERDICT: CHANGES

- CHANGE: plugins/factory/README.md:274: `factory.py urgent <NNN>` is the only way to mark a change urgent, but it can't be typed as written: `factory.py` is not on a terminal's PATH, and the README never says where it is or how to run it. Give the runnable line (`uv run --quiet --script <path to the sdlc-factory plugin>/scripts/factory.py urgent <NNN>`, and the same with `--clear`), say how to find that path, and say to run it from the repo.

## Notes

**What I read**
- Both screenshots (1280x800 and 390x844). Neither has a gate waiting, so the new strip is hidden in both. The board looks as expected with an empty queue.
- `intent.md`, `spec.md`, `decisions.md` and the round 1 gate record (PASS).
- The queue strip in `scripts/board.html`.
- `gate_queue()`, `_hand_slot()` and `print_status()` in `scripts/sdlc.py`.
- `gate_slot()`, `cmd_urgent()` and the command routing in `factory.py`.
- The queue text in the factory README and `docs/REFERENCE.md`.

**States judged from code, not seen**
- **Empty:** `status` and the board both leave the queue out.
- **Populated:** the board strip wraps, so at phone width each gate should take its own line or more.
- **Unreadable ticket or urgent file:** the ticket is skipped, or the marks read as none, with no raw error.
- **`urgent` refusals:** each one says why.

**Smaller findings**
1. `sdlc.py:12157`: `status` prints "1 open changes wait on it" and raw seconds ("waited 3362s"). The board says "1 change waiting on it · waited 56m" for the same gate. Using the board's forms in `status` would read better. The stderr line's wording is fixed by R13.
2. An urgent mark lasts until cleared, but it shows only while that change has a gate waiting. A forgotten mark keeps putting later gates ahead, with nothing to remind you.
3. A gate held by memory pressure is listed under "Gate queue" in `status` and on the board with nothing saying memory is the reason. Only its own stderr says so.
4. `board.html:228`: `aria-label` on a plain `div` is generally ignored by screen readers. The visible "gate queue: N" still names the strip, but a list element would also convey the order.
5. `board.html:735`: with many gates on a phone, the strip sits above "Needs you" and pushes it down.

**Done well:** the waiting gate's place line is printed only when its place or level changes, so a long wait stays readable. The queue also disappears completely from `status` and the board when nothing is waiting.
