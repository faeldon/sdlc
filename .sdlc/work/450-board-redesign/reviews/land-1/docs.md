VERDICT: PASS

The diff changes how the board looks and works, and the docs now match it. I found no false line and no gap.

## Notes
- NIT: docs/REFERENCE.md:~1138: the line "A seed group `/sdlc-factory:build <register id>` is drafting before" is now much longer than the file's wrap width after the rewritten sentence above it. {docs S low}
- Done well:
  - REFERENCE.md, MACHINE.md, the factory README and FEATURES.md were all updated together. They describe the same header, Machine strip, attention band, collapse switch and drawer groups.
  - The `cpu` text is stated as shown only when the reading holds both the load and the cores, and that is the same in every doc.
  - The old "Needs you, the board's last column" claim is rewritten.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, docs/FEATURES.md, plugins/factory/README.md and plugins/factory/MACHINE.md.
- Commands run: `git diff` against the rebase commit, and a grep of the docs and skills for stale phrases (last column, seven columns, strip above, header counts). The grep found none.
- I did not open `board.html` to check each claim against its rendering. I read the `board.py` diff and the docs' own consistency.
