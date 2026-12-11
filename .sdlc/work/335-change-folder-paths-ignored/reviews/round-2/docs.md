VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1128: "The main checkout stays on `main`" now trails the new ignore-rule text in the same paragraph, away from the `.claude/worktrees/` sentence it used to follow. Start it as its own paragraph. {docs S low}
- NIT: docs/REFERENCE.md:746: the edited line was not rewrapped and runs well past the width of the lines around it. {docs S low}

**Done well**
- The rework stays within `tests/test_folder_ignores.py`, and its new docstring says why the case exists: ship also checks the files actually in the folder, so a record no probe names is caught. That agrees with what `docs/REFERENCE.md` says ship refuses.

**What I read**
- `tests/test_folder_ignores.py`, my round 1 review, `decisions.md`, the `docs/REFERENCE.md` diff, and `git status` and `git diff --stat`. The larger combined diff output came back truncated, and I did not reread the rest of it or the spec.
- Both test changes kept last round appear in the file: the `build/round-2.md` ship test, and `Thumbs.db` in the R10 test. I did not run them.
- No doc needs a new edit for this rework. I did not run the gate.
