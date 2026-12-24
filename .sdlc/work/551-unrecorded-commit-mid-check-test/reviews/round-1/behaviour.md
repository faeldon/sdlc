VERDICT: PASS

## Notes

- **No spec or `checks.md`:** this is a Tier 1 change with only the intent's Approach, so there were no acceptance checks to read. The path I ran is the test the change adds to.
- **Outcome 1 holds:** all three cases pass in the worktree. The new `_unmerged` case commits from inside `_step_unrecorded()`'s `_unmerged()` call. It asserts that close exits 1 with `delete branch failed` and that the branch still holds the commit.
- **Outcome 2 holds:** in a scratch copy I moved the `c.verified` read in `_step_unrecorded()` below the `_unmerged()` call. Only the `_unmerged` case went red (close exited 0 with no refusal), and the two older cases still passed.
  - The traceback in that run names the worktree's path for the test file, probably from bytecode copied along with the tree. The run still picked up the scratch mutation, since the same case passes against the unmodified worktree.
- **Constraint holds:** `scripts/closing.py` is unchanged in the worktree, and the diff touches only `tests/test_pull_request.py`.
- **The builder's D1:** the test commits after the real `_unmerged()` has read the branch, not before as the Approach words it. This is what lets the test meet the Outcome. It is already on the ledger, so I haven't raised it again.
- **Suite:** I didn't rerun it. The round 1 gate record shows PASS with `Scope: round`.

## Evidence

```
$ uv run --group dev pytest -p no:cacheprovider -v tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
$ git diff --stat HEAD
$ mktemp -d "${TMPDIR:-/tmp}/beh551.XXXXXX"
$ rsync -a --exclude .git --exclude .venv --exclude .claude --exclude .sdlc/reports ./ <tmp>/beh551.D8gvNe/repo/
$ cd <tmp>/beh551.D8gvNe/repo && python3 -c '
p="scripts/closing.py"
s=open(p,encoding="utf-8").read()
read="    c.verified = sdlc._git(c.main, \"rev-parse\", f\"refs/heads/{c.branch}\")\n"
assert s.count(read)==1
s=s.replace(read,"")
i=s.index(read.join([""]) if False else "    if left := _unmerged(c):", s.index("def _step_unrecorded("))
j=s.index("\ndef ", i)
body=s[i:j].rstrip("\n")
s=s[:i]+body.replace("\n    return", "\n"+read+"    return",1)+"\n"+s[j:] if "\n    return" in body else s[:i]+body+"\n"+read+s[j:]
open(p,"w",encoding="utf-8",newline="\n").write(s)
' && sed -n '/^def _step_unrecorded(/,/^def _[a-z_]*(/p' scripts/closing.py
$ cd <tmp>/beh551.D8gvNe/repo && <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/.venv/bin/python -m pytest -p no:cacheprovider -q --tb=line tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
$ git diff --quiet HEAD -- scripts/closing.py
```
