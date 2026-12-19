VERDICT: PASS

Both docs changes kept from round 1 are in, and I found nothing new.

- **`docs/REFERENCE.md:973-976`:** The third park line is there. It reads "An agent step that finds the machine short of memory because of a process outside the factory parks the same way and says `memory held outside the factory`, with the retry and deadline." This matches the kept change.
- **`docs/REFERENCE.md:1288-1294`:** The `Machine:` paragraph now covers the culprit line. It says `status` prints `Machine` with its age even when no slot is held, and gives `memory held by <name>, <x> GB; the factory's own steps hold <y> GB` under it. It adds the board's strip line, muted once stale. It points to the factory README's *Parked under memory held outside the factory*, which exists at `plugins/factory/README.md:548`, and doesn't repeat the rule.

The two `ux` changes kept from round 1, on `board.html`, aren't docs findings. I didn't judge them, and no doc depends on them beyond the "muted once stale" wording, which the new paragraph now has.

## Notes
- NIT: docs/REFERENCE.md:419: the memory-wait paragraph describes only waits for the factory's own pressure. A pointer to the factory README's *Parked under memory held outside the factory* would help. {docs S low}
- Done well: the new `status` and board wording uses the same words as `culprit_line()`, and the rule is said once, in the factory README.
- Read: `docs/REFERENCE.md` (the changed regions, plus lines 412-425), `plugins/factory/README.md:548`, and the diff of `docs/REFERENCE.md`. I also read `culprit_line()` and its use in `scripts/sdlc.py`, and `culpritLine()` in `scripts/board.html`. I ran no commands beyond reading and grep.
