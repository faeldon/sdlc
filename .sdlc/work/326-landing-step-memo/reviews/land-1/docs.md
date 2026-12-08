VERDICT: PASS

## Notes

No named doc says anything false after this diff, and none needs an addition. The prompt listed no stale lines.

- **Nothing to update:** I found no mention of the git memo, or of how the landing starts git, in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`. The diff only changes how often git is asked. It adds or removes no command, flag, config key or record.
- **The new rule is already written down:** `landing.py` starts git only through `_git_run()`, a test enforces it, and the function's docstring says so. `AGENTS.md` doesn't need to repeat it.
- **The landing's conflict resolution:** `_run_check()`'s docstring keeps the newer wording from main about which host commands it runs, and adds the memo sentence. `AGENTS.md`'s account of that function still holds.
- **Done well:** the docstrings changed with the code. `git_memo()` names its new openers and `_git_forget()` lists its callers, and both lists match a grep of the call sites.

**What I read:**
- The change's `intent.md`, `spec.md` and `plan.md`; there is no `decisions.md`.
- `build/land-1.md`, my earlier `reviews/round-1/docs.md` and the head of `build/land-1.gate.md` (PASS on `./check.sh`).
- The diff of `landing.py` in full. The combined diff of `factory.py` and the tests was truncated in the output, so I saw only part of it.
- The four named docs and `plugins/factory/README.md`, searched by grep rather than read end to end.
- Commands: `git status`, `git diff`, `grep` and `find`. There is no `CLAUDE.md` or `AGENTS.md` under `plugins/` or `tests/`.
