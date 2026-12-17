# Plan

> How 413 is built: the Approach touches four files, so the slices are written down.

## Files to change

- `scripts/sdlc.py`: `cmd_context()` defaults `base` from `load_config(main_root(root))`, the
  same reader 367's commands use; `_context_report()` is untouched (it is passed the base).
- `scripts/closing.py`: `_lock_path()` calls `sdlc.git_common_dir(home)` and keeps its
  `main_root(home) / ".sdlc" / "lock"` fallback on None.
- `scripts/board.py`: `_common_dir()` returns `sdlc.git_common_dir(home)`; its two callers stay.
- `tests/conftest.py`: `git_identity` writes empty `ignore` and `attributes` files beside its
  `gitconfig` and names them as `core.excludesFile` and `core.attributesFile` in it.

## Work order

1. **Context base.** Test in `tests/test_sdlc.py`: a repo on `main`, a change worktree whose
   uncommitted `.sdlc/config.toml` names `[git] base = "other"` (a branch that exists);
   `cmd_context(tree)` reports `base == "main"`. Red first, then the one-line fix.
2. **One reader of the common dir.** Test in `tests/test_git_reads.py`: no `--git-common-dir`
   constant in `closing.py` or `board.py`; `_lock_path()` and `board._common_dir()` give the same
   path as `git_common_dir()` from a worktree, and the lock path outside git is unchanged
   (`test_windows.py` already pins `.sdlc/lock` outside git).
3. **The fixture's ignore and attributes.** Test in `tests/test_suite_shape.py`, beside the
   fixture's 353 tests: a stand-in `$XDG_CONFIG_HOME/git/ignore` naming `*.hidden` and
   `attributes` marking `*.txt`; a new `x.hidden` still shows in `git status` and `y.txt` has no
   attribute, and both stand-ins bite once the fixture's config is swapped out. Red before the
   fixture change.

## Tests

- R (context base): `test_context_takes_its_base_from_the_main_checkout`.
- R (one reader): `test_closing_and_the_board_read_the_common_dir_through_sdlc`.
- R (global ignore): `test_a_global_ignore_never_reaches_a_test`.

## Rollback

Nothing outside the repo: `git revert` undoes all of it.
