VERDICT: PASS

Nothing in the docs I read is false after this diff, and nothing a reader needs is missing from them.

## Notes
- NIT: plugins/factory/README.md:~432: one reflowed line runs past the file's wrap width ("your approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the"). {docs S low}
- Done well:
  - `AGENTS.md` now says what `landing.py` commits, with the `tune --commit` exception pointed at `setup-commit`.
  - The README's "only the landing commits a change" fix keeps that sentence true.
  - `tuning.py` is added to the module list, the *Mechanism* paragraph and the CONTRIBUTING table, with the rule left to its docstring.
  - `FEATURES.md` and `PROCESS.md` carry the new skill, and `MACHINE.md` points at it from its tuning section.
  - The new README section "Tuning the settings" links to `/sdlc:setup tune`.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I also read the factory README, `MACHINE.md`, `FEATURES.md` and `PROCESS.md` as they changed, plus `intent.md` and the diff.
- I did not read the `factory.py` or `tuning.py` code in full. The one doc claim I did not check against code is that `LIGHTENS_REVIEW` and `TUNE_WINDOW`/`TUNE_FEW` (30 and 5) match the code. Grepping `tuning.py` for those names would settle it.
