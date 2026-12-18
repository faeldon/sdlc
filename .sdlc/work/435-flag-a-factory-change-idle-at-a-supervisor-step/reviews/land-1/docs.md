VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:910-912: the list of `status`'s columns still stops at `■ Landing`, and `■ Stalled` appears only in a later paragraph. Add `■ Stalled` after `■ Landing` in the list, or have the list point to that paragraph. {docs S low}
- Done well: the diff updates the docs it touches. `AGENTS.md` and `docs/FEATURES.md` get the sweep and Stalled entries. The factory README documents `runs/owed.md` and the busy locks. `REFERENCE.md` gives the stall rule and the `status --json` shape. The `status` skill and the build and land skills each get a short, matching paragraph. "sixth column" became "last column" in both places it appeared.
- Read: the full diff against 016f6b2 for the docs and skill files, and the five docs the prompt named. I grepped for leftover "sixth" and column-count wording and found none. `sweep` appears in the factory README only in prose, not as a command-table entry. I found no table of commands there, so I did not raise it.
