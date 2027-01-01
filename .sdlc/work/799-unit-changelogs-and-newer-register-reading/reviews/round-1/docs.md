VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:2817: the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap. Rewrap it. {docs S low}
- Done well:
  - The REFERENCE edits match the diff. `{name}` in a unit's `changelog` is now filled, and `_add_section` puts the files back on a write failure. A later `register_github` save keeps the reading that asked GitHub later.
  - No false claim is left in the docs. Line 87's "each with {name}" is now true for `changelog`.
  - `docs/REFERENCE.md` is the only doc that needed an edit. AGENTS.md, README.md and CONTRIBUTING.md don't mention these behaviours.
- Read: `intent.md`, the full diff of `docs/REFERENCE.md` and `scripts/sdlc.py`, and the `changelog` lines in REFERENCE. I did not read the `register_github.py` or test diffs line by line. The register claim in REFERENCE rests on the intent's wording.
