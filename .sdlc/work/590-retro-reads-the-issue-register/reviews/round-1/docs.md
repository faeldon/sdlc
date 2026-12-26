VERDICT: PASS

- NIT: docs/REFERENCE.md:~512: the added `Sdlc-Seeds` sentence makes the paragraph's line run past the wrapped width, so rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:~2559: "*A drop makes no commit*" is a cross-reference, and the section it names does exist at line 519. No change is needed. {docs S low}

## Notes
Done well:
- The diff updates AGENTS.md's Dropping and Retrospectives paragraphs, REFERENCE.md's *A retrospective's window* and drop paragraphs, and FEATURES.md's trailer list (the new `Sdlc-Seeds` entry). These match the code I checked.
- It replaces the old line saying "The retrospective can't count such drops yet", which would otherwise have been false.
- The new REFERENCE.md section, *Where the register was*, is the one place that holds the detail. AGENTS.md only points to it.

I checked these claims against the code:
- `DROP_LINE_RE` and the `sdlc:dropped` drop line exist in `scripts/sdlc.py`.
- `SEEDS_TRAILER` exists in `scripts/retro.py`.
- The cross-referenced section headings exist.

I read the docs the prompt named (AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md), the diff of AGENTS.md, REFERENCE.md and FEATURES.md, and `intent.md`. README.md and CONTRIBUTING.md need no change. I didn't read the full diff of `scripts/` line by line, so I haven't checked the REFERENCE.md claims about each retro figure's null behaviour against it.
