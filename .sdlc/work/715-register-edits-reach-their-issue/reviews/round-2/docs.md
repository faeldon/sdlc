VERDICT: PASS

The kept change was made. `docs/REFERENCE.md:1510` now reads "…rewritten too, except on an issue someone filed or one a…". That matches the code, which leaves those issues alone.

## Notes
- NIT: docs/CONTRIBUTING.md:634: `edit_holder(number, add, remove, body, title)` hides that all five are optional. The next line does say body and title are optional. {docs S low}
- Done well: the reworked sentence now says what the code does, and the change touched no other doc line that needed a fix.
- Read: `docs/REFERENCE.md` around line 1510, and the `edit_holder` lines in `docs/CONTRIBUTING.md` (grep only, so I did not re-read the whole doc). I did not re-read `AGENTS.md`, `README.md` or the diff this round, because the rework changed only `docs/REFERENCE.md`.
