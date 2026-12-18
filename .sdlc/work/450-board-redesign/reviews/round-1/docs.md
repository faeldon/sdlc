VERDICT: PASS

The docs match the diff. I found no false line, and no new fact missing from a context doc.

## Notes
- NIT: docs/REFERENCE.md:~1105: the new Seeds-drawer sentence runs into "A seed group `/sdlc-factory:build <register id>` is drafting…" with no paragraph break, so the paragraph is now hard to scan. {docs S low}
- NIT: docs/REFERENCE.md:~1123: a very long line holds the Machine strip description, plus the existing "A card whose change has a step…" sentence. Splitting it would read better. {docs S low}

Done well:
- The diff updates the REFERENCE.md board paragraphs, the factory README, MACHINE.md and FEATURES.md together.
- The old "last column" and "strip above its columns" wording is gone from every doc I grepped.
- The `cpu` text is documented as shown only when the reading holds both figures. This matches the `run_span` and `file_notes` behaviour in `factory_records.py`.

I read AGENTS.md (board sections), README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and the diffs of FEATURES.md, the factory README, MACHINE.md, `board.py` and `factory_records.py`. I grepped the docs for leftover mentions of the old layout.

I did not check each behaviour claim against `board.html`. That covers the localStorage keys and the collapse and theme switches.

AGENTS.md's board paragraph is still true. REFERENCE.md and the factory README carry the board's layout, so adding it there would only repeat them.
