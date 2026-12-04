VERDICT: PASS

The diff fixes a rerun path in `landing.py`: a landing rerun at `stage: shipped` after a failed commit now reads what changed since the last review, as the first attempt did. It doesn't change what the docs claim. The `unreviewed=` lines in `docs/REFERENCE.md` (1540–1543, 1736) and `plugins/factory/README.md:128` describe the behaviour the fix now delivers on a rerun. No flag, command, key or path changed, so no doc line is false or missing.

## Notes
- Done well: the change is small and sits in one function, whose docstring now says why `shipped` with a failed commit counts. The test covers both the rerun and a landed change reading nothing.
- Read: `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, via a grep for `unreviewed` and "changed since its last review". I did not read `README.md` or `docs/CONTRIBUTING.md` in full. `README.md` came back clean in the grep. I did not grep `docs/CONTRIBUTING.md` separately.
- Ran `git status` and `git diff`.
