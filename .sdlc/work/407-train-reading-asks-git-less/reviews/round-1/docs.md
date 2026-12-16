VERDICT: PASS

The diff is internal. It cuts git calls in `_rebasing`, `_landing_commit` and `_change_checkouts`, and it lowers the git bounds in the tests. It changes no command, flag, key, path or default that the named docs state. The grep of the docs found no mention of the `READING_GIT_BOUND` bounds or of how many git calls a reading makes. Docs lines are therefore unaffected, and nothing the diff adds is something a reader would need to find in a doc.

## Notes
- Done well: the new rationale sits in the docstrings of the three functions it changes, so no doc needs to repeat it.
- I read the diff (`factory.py`, `landing.py`, `tests/test_train.py` by stat only) and `intent.md`. I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md` and `plugins/factory/README.md` for the bounds and for git-call counts. I ran no gate.
