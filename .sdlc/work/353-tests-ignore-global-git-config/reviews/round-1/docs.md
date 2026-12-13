VERDICT: PASS

## Notes

No doc the prompt names became false with this diff, and there are no stale lines. I checked these:

- **The gate section:** `docs/CONTRIBUTING.md`, *The gate*, describes `conftest.py`, the offline fake `gh`, the memory reading and CI. All of it still holds.
- **The git-config mention in the reference:** `docs/REFERENCE.md:232` mentions `init.defaultBranch`. It is about how the plugin picks a host's base branch, and the scripts are unchanged.
- **The new test convention:** tests read no global or system git config, and a test that needs a setting sets it itself. The `git_identity` docstring in `tests/conftest.py` says this, and so does the new test's docstring, so no doc needs a new line.
- **Wider-scoped fixtures:** no module- or session-scoped fixture in `tests/` runs git ahead of the autouse override. The only session-scoped one I found is the new `empty_git_config`.

No nits.

**Done well:**
- The docstring in `tests/conftest.py` states the rule where someone writing a test would look for it.
- The `tests/test_adoption.py` docstring now points to `conftest.py` instead of describing an override that was removed.

**What I read:**
- **Change folder:** `intent.md`, `decisions.md` and `build/round-1.md`, plus the top of `build/round-1.gate.md` (PASS, scope `round`). This is Tier 1, so there is no `spec.md` or `plan.md`.
- **Diff:** `git status` and `git diff`.
- **Docs:** the `docs/CONTRIBUTING.md` gate section, lines 76–120. For the rest of `docs/CONTRIBUTING.md`, `AGENTS.md`, `README.md` and `docs/REFERENCE.md`, I relied on searches for git-config, `conftest` and test terms. `AGENTS.md` was also already in my context.
- **Commands:** `grep` only, over the docs, `tests/` and `.github/`. I did not run the gate or any test.
