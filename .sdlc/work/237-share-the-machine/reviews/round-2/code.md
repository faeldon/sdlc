VERDICT: PASS

The kept change from round 1 is made. `checks.md` now matches each literal with `grep -qF`, and the comment above the block says why. I ran the check's block through `sh` and it exits 0.

The rework changed nothing else, and the gate record for round 2 shows green.

- NIT: scripts/sdlc.py:3433: the hand gate checks the bound before it prints the "waiting for memory" line, while `factory.py` prints first. A hand gate that is still short of memory at the bound says nothing before it refuses. This is harmless, since the refusal names memory. Matching the order would keep the two copies identical. {refactor S low}

## Notes
- The round 1 nit about the long retro `wait` line in `docs/REFERENCE.md` no longer holds. No added line in the diff is over 140 characters.
- Done well: the memory wait releases the slot it just took before it sleeps, so it never holds a slot while it waits. The acceptance check is now portable across BSD and GNU grep.
- Ran: the acceptance check's `sh` block. I read `build/round-2.gate.md` and did not run the gate.
