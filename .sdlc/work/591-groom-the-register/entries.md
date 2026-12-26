# 591-groom-the-register — entries

## [2026-12-26-48] [idea] Refuse an option-shaped or invalid `git.base` in `_resolve_trunk()`

Left undone by 591-groom-the-register, carried forward when it landed: pre-existing: scripts/sdlc.py:832: `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally. Refuse a base that `git check-ref-format --branch` rejects, or that starts with `-`, as a config problem.
See .sdlc/work/591-groom-the-register/notes.md in its commit.
Raised 2026-12-26.
