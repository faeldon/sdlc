VERDICT: PASS

## Notes

**Read**
- **Screenshots:** `index-1280x800.png` and `index-390x844.png`. The board looks intact at both widths, and "Needs you" comes first on the phone layout.
- **Change records:** `intent.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`.
- **Gate:** green (`./check.sh`, exit 0, 381 s after a 3297 s wait). The recorded tail shows no test count.
- **Code:** `gate_slot()` and `_take_place()` in `factory.py`, `_hand_slot()` and `cmd_gate()` in `sdlc.py`, `_release()` in `board.py`, and the gate-queue strip in `board.html`.
- **Docs:** the gate paragraphs in the factory README and the matching lines in `docs/REFERENCE.md`. I did not review the tests or `closing.py`.

**States the screenshots can't show**
I judged these from the code. Neither screenshot has a gate waiting, so no queue strip appears, and this change doesn't alter the strip.

- **Free slot, memory short, behind the head:** the gate now says it is waiting for memory instead of claiming every slot is in use. On timeout, the hand gate says nothing was judged and to run it again. A build round parks on `memory`.
- **Every slot held:** the messages are the same as before.

**Smaller findings (none needs rework)**
1. **Slot line after pressure eases:** a gate behind the head can then print `waiting for a gate slot (N of N in use)` while a slot is free but owed to the gate ahead (`factory.py:5382`, `sdlc.py:3760`). The wording predates this change.
2. **No place line during a memory wait:** a gate behind the head now prints only the memory line. The README still says "A waiting gate prints its place after its waiting line" (`plugins/factory/README.md:300`).
3. **Memory line printed once:** if a wait goes from memory to slot and back to memory, the last line on screen names the slot. The timeout message still names memory.

**Done well**
A person waiting on a gate now gets the real reason, in the same words the head of the queue already uses. The README and REFERENCE both say so.
