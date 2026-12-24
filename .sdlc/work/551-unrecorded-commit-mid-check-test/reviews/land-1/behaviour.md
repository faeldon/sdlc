VERDICT: PASS

## Notes

- **No spec or `checks.md`:** this is a Tier 1 change with only the intent's Approach, so there were no acceptance checks to read. The end-to-end path is the test the change extends.
- **Outcome 1 holds:** all three cases pass in the worktree. The new `_unmerged` case commits from inside `_step_unrecorded()`'s own `_unmerged()` call. It asserts that close exits 1 with `delete branch failed` and that the branch still holds that commit.
- **Outcome 2 holds:** in a scratch copy I moved the `c.verified` read in `_step_unrecorded()` below the `_unmerged()` call. Only the `_unmerged` case failed (close exited 0 where 1 was expected), and the two older cases passed.
- **Constraint holds:** the diff from `48623cd1` changes nothing under `scripts/`. The uncommitted changes in the worktree are only the factory's run records.
- **D1:** the test commits after the real `_unmerged()` returns, not before as the Approach words it. The ledger already settles this.
- **Suite:** I did not rerun it. The landing's gate record, `build/land-1.gate.md`, shows `./check.sh` passing.
- **Scratch copy:** it is left in the temporary directory `beh551l.Ayvf3w`.

## Evidence

```
$ uv run --group dev pytest -p no:cacheprovider -v tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
$ mktemp -d "${TMPDIR:-/tmp}/beh551l.XXXXXX"
$ rsync -a --exclude .git --exclude .venv --exclude .claude --exclude .sdlc/reports --exclude __pycache__ --exclude .pytest_cache ./ <tmp>/beh551l.Ayvf3w/repo/
$ cd <tmp>/beh551l.Ayvf3w/repo && python3 -c '
p="scripts/closing.py"
s=open(p,encoding="utf-8").read()
read="    c.verified = sdlc._git(c.main, \"rev-parse\", f\"refs/heads/{c.branch}\")\n"
check="    if left := _unmerged(c):\n        return left[0]\n"
assert s.count(read+check)==1
s=s.replace(read+check, check+read)
open(p,"w",encoding="utf-8",newline="\n").write(s)
' && grep -n -A6 "^def _step_unrecorded(" scripts/closing.py
$ cd <tmp>/beh551l.Ayvf3w/repo && <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/.venv/bin/python -m pytest -p no:cacheprovider -q --tb=line tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
$ git diff --stat HEAD && git diff --quiet 48623cd1a5cd2599649bce7c4b4ac7f87e5e3b5e HEAD -- scripts
```
