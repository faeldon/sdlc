VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:251: "reads it too, and waits on memory rather than on a slot" leaves out the condition that the README states, "while the machine reports pressure". The preceding sentence implies it, but this one alone reads as if every gate behind the head waits on memory. Line 252 also wasn't re-wrapped after the insertion. {docs S low}

**Done well:** The README's gate queue bullet and REFERENCE.md's *The machine's share* were both updated with the new behaviour of gates behind the head. It matches `gate_slot()` and `_hand_slot()`: memory is read only when a slot is held or was found free. The hand gate's paragraph in REFERENCE.md points to *The machine's share* and needs no separate edit.

The `LOCK_UN` change makes no doc false. I found no text in the docs or scripts I searched that still says closing the descriptor is what releases these locks.

**Read:**
- The change's `intent.md`, `plan.md`, `decisions.md` and `notes.md`. It is Tier 1, so there is no `spec.md`.
- `git status` and the diff of `docs/`, `plugins/` and `scripts/`.
- Searches of AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and the factory README for memory, slot, queue and unlock wording.
- REFERENCE.md around lines 236–259 and 930–951.

I checked the docs by those searches and targeted reads, not by reading each one end to end. I did not run the gate.
