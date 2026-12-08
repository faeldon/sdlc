VERDICT: PASS

## Notes

No named doc says anything false after this diff, and none needs an addition.

- **Nothing to update:** `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't describe the git memo or how the landing starts git. The change leaves every command, flag, key, record and step output as it was, as far as the diff shows.
- **The new rule is already written down:** `landing.py` may start git only through `_git_run()`, and a test enforces it. `_git_run()`'s docstring says so, so `AGENTS.md` doesn't need to repeat it.
- **Done well:** the docstrings changed with the code. `git_memo()` names its new openers and `_git_forget()` lists its callers, and both lists match a grep of the call sites. Each of the four steps' docstrings says how long its memo lasts.

**What I read:**
- The change's `intent.md`, `spec.md`, `plan.md` and `notes.md`. There is no `decisions.md`.
- The diff of `plugins/`. I didn't review the new tests in `tests/test_train.py`.
- `landing.py`'s module docstring and the head of `build/round-1.gate.md` (PASS, round scope).
- The four named docs, searched by grep for the memo, the changed functions and git calls rather than read end to end. I also searched `plugins/factory/README.md`.
- Commands: `git status`, `git diff` and `grep`. I found no `CLAUDE.md` or `AGENTS.md` under `plugins/` or `tests/`.
