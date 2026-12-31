# 783-a-filed-entry-shows-at-once — entries

## [2026-12-31-56] [idea] Lock the register copy's read-modify-write of `wrote` and `holders`

Left undone by 783-a-filed-entry-shows-at-once, carried forward when it landed: code: scripts/register_github.py:253: `_touched()` loads the whole cache, adds `wrote`, and saves it all back with no lock. A `fresh()` that saves new `holders` between that load and that save gets overwritten with the older holders. The same thing can happen in reverse: `fresh()` reloads `wrote` before its own save, so a `_touched()` from another process in that gap is lost. Fix: update only the `wrote` key under a lock, such as `_main_lock()` or a file lock on the cache, or keep `wrote` in a file of its own. Failure scenario: A `status` call in the main checkout runs `fresh()` and saves the new holders while a write in a worktree is inside `_touched()`. The write saves its stale `kept` holders over them, and readers show the older register until the copy expires. (minor: the lost-holders case only lasts until the same write's own closing `fresh()` (`write()`, `adopt()`, `give_back()`), which saves the right holders again. The lost-`wrote` case needs another process's `_touched()` to land between two adjacent statements in `fresh()`. Both are rare and only make the copy lag, as it did before this change. The cache had no lock before either.)
See .sdlc/work/783-a-filed-entry-shows-at-once/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-57] [nit] `_wrote()` filters keys with `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects, so a damaged copy's `wrote` raises `ValueError` out of `fresh()` instead of being read as none.

Raised by the security review of 783-a-filed-entry-shows-at-once, round 1: scripts/register_github.py:236: `_wrote()` filters keys with `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects, so a damaged copy's `wrote` raises `ValueError` out of `fresh()` instead of being read as none. Use `n.isascii() and n.isdigit()`, or a `\d+` match under `re.ASCII`

Theme: robustness
Paths: scripts/register_github.py
Cost: S
Value: med
Raised by: 783-a-filed-entry-shows-at-once (contract)

## [2026-12-31-58] [nit] `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783).

Raised by the code review of 783-a-filed-entry-shows-at-once, round 2: scripts/trackers/github.py:1107: `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783). Add that one to the list

Theme: docs
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 783-a-filed-entry-shows-at-once (correctness)
