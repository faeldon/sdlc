All four kept changes and both nits are done, and the work is uncommitted. The full gate is green: 8235 passed, 109 skipped, with lint, formatting and plugin validation passing.

## Kept changes

- **C1, code (R17):** a setup that times out now ends its `⚠` line with the last 300 characters of what it printed, or `no output`. The `times out` test row echoes `still-going` and asserts it's on that line. It was red before the fix.
- **C2, security (R19):** `_write_state()` now removes whatever is at the temp path and creates the file new, so it never writes through a symlink. `test_a_link_the_branch_holds_is_never_written_through` pushes a branch with `.sdlc/last-id.tmp` linked to an outside file. Before the fix that file was overwritten with `001`. A second row links `.sdlc/last-id` itself, which was already safe.
- **C3, test (R18):** the counter is now set on the second machine after cloning, so change `001` is checked out against `000` and `009`. The code was already right, so I made `checkout` write the change's number to the main counter: both rows went red, and I restored the code.
- **C4, docs:** `docs/REFERENCE.md` now lists `commands.worktree_setup` under `sdlc.py checkout` among the commands `sdlc.py` runs itself.

## Nits

- **Next step for a hand-pushed branch under `land = "pr"`:** it now says to take the branch off the remote, with the exact command, then `/sdlc:close NNN`. The command's lease makes git refuse if the branch has moved since. The test was red first. It now runs the printed command and checks that close then proposes the change. `docs/REFERENCE.md` mentions it too.
- **Dropping a merged change (`_undroppable()`):** the reviewer had this from reading only, and it is a real bug. In `test_a_change_refreshed_there_then_merged_isn_t_dropped_here`, the first machine refreshes the pull request and it merges, and the second machine then tries to drop the change. Before the fix, that drop succeeded. It now refuses and says the pull request merged.

`tests/test_checkout.py` now has 73 tests, all passing, and both acceptance checks pass. `plan.md` lists the `_write_state()` change and the new tests. There is no `notes.md`. I left the reviewers' other nits alone, since you didn't ask for them.

I have no new decisions to raise. D2 is still open, and the build still follows its default: `drop` refuses when it can't read the pull request.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 535 > /tmp/check535.log 2>&1
$ uv run --group dev pytest -q tests/test_checkout.py
$ uv run --quiet --script scripts/sdlc.py accept 535
$ git grep -n -e "commands.worktree_setup" -e "commands.land_deploy\`," -- docs AGENTS.md README.md
```
