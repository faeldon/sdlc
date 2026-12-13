VERDICT: PASS

## Notes

No doc the prompt names is made false by this diff, including the rework that moved the git isolation and the author identity into a session-scoped `git_identity` fixture. There are no stale lines and no nits.

- **The gate section:** `docs/CONTRIBUTING.md:85-100` covers the fake `gh`, the bare-repo adoption test, parallel runs and the memory-reading stand-ins in `conftest.py`. All of it still holds.
- **Tracker testing:** the `gh` fixture pointer at `docs/CONTRIBUTING.md:325` still holds.
- **The new convention:** tests read no global or system git config, a test that needs a setting sets it itself, and a test's own `monkeypatch.undo()` can't remove the isolation. The docstring of `git_identity` in `tests/conftest.py` says all of this, so no doc needs a new line.
- **The fixture's name:** the tests that request `git_identity` by name (`test_function_heat.py`, `test_comment_health.py`) still resolve. `test_board.py:686` calls it "set for every test", which is still true.

**Done well:**
- The `git_identity` docstring states the rule, and why the fixture has its own `MonkeyPatch`, where someone writing a test would look.
- `test_adoption.py`'s docstring now points to `conftest.py` instead of describing the override that was removed.

**What I read:**
- **Change folder:** `intent.md`, `decisions.md`, `build/land-2.md`, `entries.md`, `findings.md`, `decision.md` and the round-1 docs review. This is Tier 1, so there is no `spec.md` or `plan.md`.
- **Diff:** `git diff f5f949c7…HEAD -- tests`, the diff's file list and `git status`. The uncommitted files are only the run's records.
- **Docs:** `docs/CONTRIBUTING.md:76-100` and `318-330`. For the rest of that file, `AGENTS.md`, `README.md` and `docs/REFERENCE.md`, I relied on a search for git-config, `conftest`, `monkeypatch`, identity and signing terms. `AGENTS.md` was also already in my context.
- **Commands:** `rg`, `sed`, `cat` and `find` only. I did not run the gate or any test.
