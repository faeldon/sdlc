VERDICT: PASS

The kept change was made. `docs/REFERENCE.md:1509-1511` now reads "…rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs." That matches what `_Run.retitle()` does. The round 2 gate record is `GATE: PASS`.

## Notes
- NIT: scripts/register_github.py:489-494: `SETS` and `_supersede()` parse keys by splitting on `:`. A target containing a colon would break this silently, because only keys with exactly two colons count. {robustness S low}
- Done well: the reworked sentence is now unambiguous about which issues keep their words, and the rest of the change was not touched in this round.
- I ran no tests or commands beyond reading the files and the gate record.
