I made both kept doc edits, and the full gate passed again (`factory.py check 705`).

- **docs, `docs/CONTRIBUTING.md` line 43:** done, in the reviewer's wording. A change now reaches open sessions "when `main` in the clone holds it": close fast-forwards `main` for a direct landing, or pulls it once the pull request has merged (`land = "pr"`), and never while the change is still in its worktree.
- **docs, `.sdlc/SDLC.md` line 110:** done, in the reviewer's wording. A change is live for the owner "as soon as the change is on `main` in the clone (close's direct landing, or its pull after the pull request merges)".

I searched for other places that say close fast-forwards `main`. The only other one is `README.md` line 123. I left it as it is: it describes the default local close a user's own repo gets, and that is still true.

- UNTESTABLE: none

## Evidence

`git grep -n 'fast-forwards \`main\`' -- docs README.md .sdlc/SDLC.md AGENTS.md`: only `README.md:123` is left. `uv run --group dev pytest -q -n 1 tests/test_defaults.py tests/test_nothing_local.py tests/test_comment_health.py`: 157 passed. `uv run --quiet --script …/factory.py check 705`: passed, ending `✔ Validation passed`.
