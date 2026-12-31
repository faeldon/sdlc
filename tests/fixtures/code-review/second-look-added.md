I found two new issues on the second look and have added them below the first six.

5 findings:

1. `plugins/factory/scripts/factory.py:2431`: Retiring a nit can delete only part of its entry. In `retire_nits()`, any line that starts with `#` ends the deletion, including body text such as `#123 is related` or a `### Notes` subheading, so the rest of the entry stays in the register and ends up under the entry before it. Fix: stop deleting only at a real entry heading, i.e. a `## ` line or a line matching the register's entry heading regex.

   Failure scenario: Nit `## [2026-01-01-1] [nit] foo` has a body line `### Context` followed by more text. Landing a change that names it removes the heading and first lines, but `### Context` and everything after it stay in inbox.md as a broken entry with no heading.

2. `plugins/factory/scripts/factory.py:2531`: If the land commit fails after ship and the nit retirement, the change can no longer be landed. `cmd_land` has already stamped the change shipped and staged the edited `inbox.md`. On a rerun, stage is `shipped`, so it goes to the new `_amend_record` branch, which refuses because `inbox.md` is uncommitted outside the change folder, and because HEAD isn't the landing commit. Fix: retire and stage the nits only after the commit succeeds (or undo them on failure), and handle a shipped but uncommitted change on rerun.

   Failure scenario: A commit hook rejects the commit, giving `the commit failed`. Rerunning `land` returns `uncommitted outside the change's folder: .sdlc/work/inbox.md`. The landing is stuck, and the composed message's `Retired nits:` paragraph is gone for good.

3. `plugins/factory/scripts/factory.py:2346`: Landing a change a second time is now refused under `--by auto`. `land_signals` now runs `resolution_signals`, whose `conflicts.md` check compares the resolved files with the last build snapshot. The landing's own rebase can change those files even when nothing new was resolved. `cmd_land_close` deliberately skips this check for exactly that reason, but `cmd_land` and `land-check` still apply it. Fix: compare against the content as last reviewed or landed, or apply the same exclusion in `land_signals` when the change already has a landing commit.

   Failure scenario: A change with an earlier `sdlc.py resolve` lands and is rebased onto a base that touched a resolved file. Rerunning `land --by auto` after the base moves again is refused with `the gate is the person's: a conflict resolved by sdlc.py resolve after the last review round: <file>`. `land-check` also never reports the batch as `clear`.

4. `plugins/factory/scripts/factory.py:2612`: The close guard can pass on an old review. `resolution_signals` only checks the round named in `runs/land-resolved`, and it reads that round with `settled=True`. If the change is landed again and a later clean rebase opens round n+1, the marker still names round n, which passed. So `land --close` on a `by=auto` landing goes ahead while the n+1 review (which needs every reviewer because the marker exists) hasn't passed. Fix: in the close guard, also require `land_verdict` for the current `land_round(folder)` to be `pass` when the marker exists.

   Failure scenario: Round land-1 resolves a conflict and its review passes. The base moves, `land` rebases cleanly and creates land-2. `land --close` is called before the land-2 reviewers run, and the guard doesn't refuse.

5. `plugins/factory/scripts/factory.py:2413`: Nit retirement uses the change branch's copy of the register, which can be out of date. `named_nits` and `retire_nits` read and edit `inbox.md` in the change's worktree, not the register on the base branch. Nits filed on the base after the branch forked are never retired, and the deletion rides on the change branch. AGENTS.md says the register is committed on the base branch so that `an entry never rides on a change's branch`. Fix: check the named ids against the base branch's register, and confirm a branch-side deletion can't conflict with or undo base-side edits during `sdlc.py base`.

   Failure scenario: Nit 2026-01-02-1 is filed on main after the change branched, and the change's spec names it under Requirements. `land` reports `retired_nits: []` and the nit stays open. Separately, a base-side edit next to a retired entry makes the landing rebase conflict on inbox.md.