VERDICT: PASS

No doc says anything false after this diff, and the change adds nothing a reader would miss. The docs you named (`AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`) don't describe how a hold reads a dependency that is mid-landing. I grepped `docs/*.md`, `README.md`, `AGENTS.md` and `plugins/factory/README.md` for "mid-rebase", "detached" and "names no open or closed change". The only match outside the factory README is `docs/REFERENCE.md:1677`, which is about the board's card and is unaffected.

## Notes
- NIT: plugins/factory/README.md:95-99: the new sentence sits in the middle of the line that still ends with the `hold until <numbers> land, then ask me` sentence. A paragraph break after it would read more easily. {docs S low}
- Done well: `holding.py`'s module docstring and the `dep_states()` and `_change_trees()` docstrings state the new rule once, with the 599 reference. The factory README adds one user-facing sentence and does not repeat the docstring text.
- Read: the diff (`git status`, `git diff` of the README and `holding.py`), `intent.md`, and the doc greps above. I did not read `docs/CONTRIBUTING.md` in full; I only grepped it. I did not run the gate, which is the script's job.
