# Plan — 405

## Files to change

- `plugins/factory/scripts/landing.py`:
  - new `_base_ignored(root, paths)`: which of `paths` the base branch's committed ignore rules
    ignore. It reads every `.gitignore` in the base's tree (`git ls-tree -r -z --name-only
    refs/heads/<base>`, via `factory._base()`), writes each blob, by `git show <base>:<path>`, at
    its path in a `TemporaryDirectory`, and asks `git check-ignore --no-index -z --stdin` with
    that directory as `GIT_WORK_TREE` and the repo's own git dir (`rev-parse
    --absolute-git-dir`) as `GIT_DIR`, read and never written, through `_git_run()`. So the rules
    are git's own, nested `.gitignore` files included (the open question: nested ones count, as
    git applies them on the base's tree), and never the worktree's. A base that can't be read, or
    a check-ignore that fails, ignores nothing: the checks refuse as today.
  - Built differently from the first plan: a scratch `git init` repo and a runner of its own
    broke two invariants (`landing.py` starts git only through `_git_run()`; a write empties the
    step's git memo, which pushed a driven train past `STEP_GIT_BOUND`).
- `plugins/factory/scripts/factory.py`: `_git_class()` keeps `ls-tree` (a read of objects, like
  `show`) and passes `check-ignore` (a read of the working tree), so neither empties the memo.
  - `_untracked_outside()` leaves the base-ignored paths out, so `_ship_args()` neither stages nor
    refuses them, and a fix at landing (`land-fix`) neither lists nor counts them.
  - `_ship_args()` passes `--leave=<path>` for each base-ignored path, since core `ship` refuses
    any untracked path outside the folder that neither `--add` nor `--leave` names. `--leave`
    keeps it out of the staging and leaves the file where it is.
  - `_amend_record()` (behind `stack`, `land --close` and the train's other amends) reads
    `_status_entries()` and leaves out the untracked paths outside the folder that the base
    ignores before it judges strays, or whether there's anything to amend. `_dirty()` has no
    other caller and goes.
- `plugins/factory/skills/land/SKILL.md`: the `commit` step's account of the untracked refusal
  says a path the base branch ignores is left where it is.
- `tests/test_land.py`: one test.

Reused: `_status_entries()`, `_git_run()` (git_env, binary for a blob), `factory._base()`,
`factory._git_z()`.

## Work order

1. One slice: the test, then `_base_ignored()` and the three callers.

## Tests

- `test_a_landing_leaves_out_what_the_base_ignores` (tests/test_land.py): the base commits a
  `gen/` ignore line after the change branched. `gen/out.bin` untracked in the worktree: `land`
  commits (not staged, still on disk), and the train's `stack` goes on. `tool.lock` (not ignored)
  still refuses `land`, and `keep.bin` still refuses `stack`; a tracked file edited under `gen/`
  is still a stray at `stack` (the constraint that a tracked file stays a tracked edit).

## Rollback

Nothing but code: `git revert` undoes it. No data is written; the scratch repo is a temporary
directory removed when the check ends.
