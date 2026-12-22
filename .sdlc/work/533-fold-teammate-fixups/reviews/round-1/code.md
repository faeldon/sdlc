VERDICT: CHANGES

- CHANGE: [correctness] scripts/closing.py:2162: `_read_fixups()` ignores the result of `git fetch`, both in the run (line 2162) and in `--check` (lines 2170-2173). When `ls-remote` succeeds but the fetch fails, the tip's objects aren't here. Every `merge-base --is-ancestor` in `_sort_fixups()` then returns None, so `start` is None and `rows` is empty. For a proposed change, close then says "Somebody rewrote <branch> on <remote> since close pushed it" and prints `git push --force-with-lease=…`. That tells the person to force away what may be a teammate's plain fixup, for a cause that is false. Fix: check `returncode` in both places. On failure, set `c.foreign` to `couldn't fetch <branch> from <remote>: <stderr>. Nothing was changed; close again once it can be read`, with no `_by_hand()` command and no `_sort_fixups()` call. Add a test that makes the branch fetch fail while `ls-remote` works, for `--check` and the run. It should assert there is no "rewrote" and no `--force-with-lease` in the refusals.

## Notes

- **Done well:**
  - `--check` reads a teammate's commits through a temporary object directory, and the test compares repo state before and after.
  - The branch moves before the record says so, so a stopped fold asks again instead of dropping commits.
  - `.sdlc/work/` paths are read commit by commit, so a touch that was later reverted is still refused.
  - The R11 and R5 tests use a real bare remote and a second clone.
- **Tests and commands:** I ran no tests. The one finding rests on reading the code. I relied on `build/round-1.gate.md`, which records `./check.sh --round`, `Scope: round`, exit 0, PASS. Its saved tail shows no test count. I used `git status`, `git diff`, `grep`, `sed` and file reads, and ran no `checks.md` section.
