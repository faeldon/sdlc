# Plan

> How 415 is built: a Tier 1 whose Approach touches more than a couple of files, so it gets a plan.

## Files to change

- `plugins/factory/scripts/landing.py`
  - New `_unlanded(root, base, paths)`: of `paths`, those outside the change's tracked diff
    against its fork (`git diff --name-only -z --no-renames <fork>`: committed and worktree edits
    of tracked files, deletions included) that the base's committed ignore rules ignore, by 405's
    `_base_ignored()`. Empty with no fork or a git read failing, so everything counts as today.
    A tracked path always counts: it lands.
  - `land_unreviewed()`: drop `_unlanded()` paths from the paths that differ from the snapshot.
  - `cmd_land_fix(--commit)`: before the amend, write a vouched marker `build/land-<n>.fixed`
    (the fixed paths, one a line; `factory._vouch()` first, as `land-<n>.untracked` is) that is
    amended in with the fix. With nothing changed, a vouched marker means the fix was amended in
    by an earlier run: `_say_fixed()` (once, as it already is), and report the marker's paths as
    `fixed`, never `already_made`. With no marker, the `FIX: ALREADY MADE` path is as before.
  - `land_signals()`: the `behind` signal says the change is brought up to date on the base
    before its first stack, not `leave one out`.
  - `cmd_land_check()`: an entry with the `behind` signal carries `"behind": true`;
    `land_question()` adds a clause for it when any change has it.
  - `_train_begin()`: for each picked change at or past `[land] behind` (`_behind_base()`), run
    `factory.fresh_branch()` in its worktree before the state is written (so the train's `pre`,
    taken at its first commit step, is the freshened commit, and an ejection keeps it). A refusal
    (a real conflict, aborted) leaves the change out of the train, recorded as ejected at begin
    with fresh's reason (cause `refusal`), the worktree as fresh left it; the rest begin. Every
    change refused: begin refuses.
- `plugins/factory/scripts/factory.py`
  - Extract `fresh_branch(root, name, base)` (its state, undo, and refusal or None) from `cmd_fresh()`'s `base`/`resolve`/`resolve --abort`
    tail, so `fresh`'s rules stay in one place; `cmd_fresh()` calls it after its stage checks
    (which a ready change at `stage: test` would fail, so the train calls the tail directly).
  - `cmd_snapshot()`: leave `landing._unlanded()` paths out of `build/round-<N>.files`.
- `plugins/factory/agents/resolver.md`: a side that deletes lines is a deletion to keep, never
  "keep both".
- `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md` (where they describe
  `behind`), `docs/` where `[land] behind` is described.
- Tests: `tests/test_land.py`.

Reused, not re-derived: `_base_ignored()`, `_behind_base()`, `factory._vouch()`/`vouched()`,
`_say_fixed()` (already idempotent), `sdlc.py base`/`resolve` through `fresh`'s tail.

## Where a far-behind change is brought up to date (the intent's open question)

At `train --begin`, after the yes, not at `land-check`. `land-check` is a read-only reading by
contract (AGENTS.md: `preflight` and `land-check` run no write and no prompt), and its batch is
also read by autopilot and the board; making it move a branch would change what a reading is.
`train --begin` runs only on the person's yes (or autopilot's own run, whose single WAIT
approves its landings), so the question names it: the signal says so per change, and the
question gains the clause `its far-behind changes brought up to date on <base> first (one git
can't settle left out for you to resolve by hand)`. A conflict git can't settle is aborted by
fresh's own rule and never handed to the resolver: the change is left out, for the person's way
(`/sdlc:ship` or `sdlc.py resolve` in its worktree).

## Work order

1. **Ignored paths not unreviewed.** Test: a snapshot taken, the base then ignoring `out/`, the
   worktree writing `out/gate.log` (untracked, not ignored by the branch's older rules) and a
   plain new file: `land_unreviewed()` names only the plain file; a fresh snapshot leaves
   `out/gate.log` out. Then `_unlanded()`, `land_unreviewed()`, `cmd_snapshot()`.
2. **A retried fix keeps its paragraph.** Test: `land-fix --commit` with `_say_fixed()` failing
   once refuses after the amend; a rerun adds the paragraph once, reports the path as fixed; a
   third run leaves the message as it was. Then the marker.
3. **A far-behind change brought up to date at begin.** Test: a ready change 25 commits behind;
   `train --begin` leaves its branch on main's tip before any stack, `land-check`'s signal and
   question say so. A second test: a conflicting far-behind change is left out at begin as
   ejected, its worktree unchanged, the other change begun. Then `fresh_branch()`, the begin step,
   the wording.
4. **The resolver's deletion rule**, and the docs.

## Tests

- Slice 1 proves the first Outcome bullet (ignored gate output not unreviewed; a non-ignored path
  still counts).
- Slice 2 proves the second (paragraph added once on a retry; nothing on a rerun after both).
- Slice 3 proves the third (brought up to date before the first stack; named in the question; a
  conflict refused, not resolved by an agent).
- The resolver's rule is prose: an acceptance check in `checks.md`.

## Rollback

`git revert` undoes it all. Nothing is published or migrated; a `build/land-<n>.fixed` marker
written meanwhile is an extra file in a change's folder that nothing reads after the revert.
