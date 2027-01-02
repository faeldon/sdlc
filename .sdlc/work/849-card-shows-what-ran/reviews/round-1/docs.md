VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~2150: the board's card paragraph is now one very long run of prose. Splitting it into a short list would be easier to read {docs S low}.
- Done well:
  - REFERENCE.md's board paragraphs were rewritten for every behaviour the diff changes: the `✗ gate` cell, `✗ gate, then P<k>`, `landing <dur>`, the `stopped:` and `now:` marks on the landing row, the patch rows in the drawer table, and the `· unattended` suffix.
  - The old `running unattended: train --run takes each step` wording is gone from every doc and from the code. Only tests and the change's own work files still mention it.
  - No other doc I was given (README.md, docs/CONTRIBUTING.md, AGENTS.md) restates the card's cells.
- I read intent.md, the REFERENCE.md diff and the run_records.py diff. I grepped README.md, docs/, plugins/factory/README.md and the scripts for the old wordings.
- I did not check each REFERENCE.md claim against `board.html`'s rendering. The builder's tests pin those, so that is where to check if you want more.
