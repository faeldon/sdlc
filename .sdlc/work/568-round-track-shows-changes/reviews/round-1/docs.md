VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1543: "as the table's cells do" doesn't say which table. It means the drawer's rounds table, which the diff also tones. Say "as the drawer's rounds table does" {docs S low}.
- NIT: docs/REFERENCE.md:1543: the new sentence is about build and landing rows. `patchRow()`'s reviews cell takes the tone too. Add "and a patch round's reviews cell" {docs S low}.
- Done well:
  - The REFERENCE.md addition is short and states the user-visible rule: the cell keeps its `✓`, and the tone is added beside it.
  - It sits in the paragraph that already describes the round track, so nobody has to hunt for it.
  - No command, key, flag or path changed. AGENTS.md, README.md and CONTRIBUTING.md stay true. Nothing there describes the track's colours.
- I read `intent.md`, the full diff and AGENTS.md. I read the REFERENCE.md paragraph around line 1540, and grepped the docs for other mentions of the rounds table. I ran no commands beyond git and grep.
- I didn't read README.md or CONTRIBUTING.md in full. I only searched them for the rounds table.
