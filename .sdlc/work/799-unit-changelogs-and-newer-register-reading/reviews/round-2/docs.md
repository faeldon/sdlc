VERDICT: PASS

The code fix is in. `_add_section` now refuses a directory before anything is written or added to `created`, and only adds a path to `created` when `not path.exists()`. I didn't run it; I read the code. `docs/REFERENCE.md` still has the round-1 nit, repeated below.

## Notes
- NIT: docs/REFERENCE.md:2817: the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap (that line is 133 columns). Rewrap it. {docs S low}
- Done well: the REFERENCE.md unit-changelog paragraph covers `{name}`, the shared-file headings and the failure behaviour in one place.
- Read: the `docs/REFERENCE.md` release-unit section and `_add_section` in `scripts/sdlc.py`. I didn't read the other named docs in full, and I didn't read `tests/test_release_units.py`.
