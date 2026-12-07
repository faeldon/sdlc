- KEPT: code: C1: scripts/sdlc.py:10746: the new comment credits `/sdlc:update` with `update --installed`'s `restart_first`. The skill runs plain `update`, whose `restart_first` comes from `update_report()`, so the comment should say `update`'s `restart_first`.
- KEPT: code: C2: plugins/factory/skills/build/SKILL.md:425: `open-seed` can wait up to 15 minutes on the host's `worktree_setup` but has no `run_in_background` instruction, which the intent's Outcome asks for on every script step that can take minutes.
- KEPT: behaviour: C3: plugins/factory/skills/build/SKILL.md:425: the same gap as C2. The `open-seed` step needs to say to run it with `run_in_background` and read its JSON when it exits, before carrying on.

## Notes

- I ran only read commands (`git status`, `git diff`, `grep`, `sed`, `cat`) and no tests. The gate record `build/round-1.gate.md` shows PASS, with `./check.sh` exiting 0. The part of it I read did not include the test count.
- C1: `installed_check()`, behind `update --installed`, is what `cmd_update()`'s docstring calls setup's restart check. `skills/setup/SKILL.md` is the skill that runs it.
- C2 and C3 are one defect, so one sentence fixes both. The intent's Approach names only `gate`, `cases` and `accept`, but the Outcome's "every other script step that can take minutes" covers `open-seed`.
- C2 and C3: the hold path at line 408 reaches `open-seed` through "as below", so a sentence after the block at line 425 covers it too.
