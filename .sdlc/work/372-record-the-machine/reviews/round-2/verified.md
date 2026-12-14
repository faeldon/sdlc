- KEPT: docs: C1: docs/REFERENCE.md:1813: the `gates.mix` passage says `mix` is true when no class moved as far the same way, which also reads as covering no class in both windows. `_mix_notes()` sets it to null there. Document true, null and false, and say every note carries `shares`, which the report prints unless `mix` is false.

## Notes

- **The code bears C1 out:** `scripts/retro.py` sets `"mix": (not followed) if compared else None` and puts `shares` on every note. `_mix_text()` leaves the shares out only when `mix` is false, so the proposed wording matches the code.
- **One refinement for the edit:** `compared` is also false when a class ran in both windows but its last-window median is 0, because `_move()` then returns None. This is a corner case, and "null when no class has a move in both windows" would cover it exactly.
- **What I ran:** I read the intent, spec, plan, `decisions.md`, the round 1 `verified.md`, the round 2 build report and reviews, the `docs/REFERENCE.md` diff and the mix code in `scripts/retro.py`. I ran no tests and not the gate. `build/round-2.gate.md` records PASS with `Scope: round`.
- **For the person at the landing:** directions R1 and R2 (CPU model and OS name in the class hash) are not built. `decisions.md` D1 is answered "follow R2 over R1", whose option text means the spec's requirement R2 over both directions. The directions are also numbered R1 and R2, so it is worth confirming that this is what was meant. C1 doesn't touch either one.
