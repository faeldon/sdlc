VERDICT: PASS

## Notes

**End-to-end, in a scratch repo whose `.gitignore` held `runs/` on line 1:**
- **`new`:** exited 1 and named `.gitignore:1`, `runs/` and `.sdlc/work/000-probe/runs/builder.sessions`. It left no branch, no worktree and no `.sdlc/` folder.
- **`config`:** `work.ignored` was false, `work.ignores` held three hits, and the same sentence appeared in `warnings`.
- **`vet`, `vet --strict` and `status`:** each listed the one `ignored` problem, and `--strict` exited 1.
- **`readiness`:** `ready` was false, and `work` was `missing` and required.
- **After narrowing the rule to `/runs/`:** `new` opened changes as usual, with no extra output.
- **`ship` with `runs/` back in the change's worktree:** exited 1, named the ignored paths and the rule, and ended `Not stamping.` Nothing was staged and the stage stayed `plan`.
- **`ship` after narrowing again:** stamped the change and staged `runs/builder.sessions`. The ignored `runs/.DS_Store` did not get in the way.

**This repo:** `vet` reports no problems, and `config` shows `work.ignores: []` with no warnings.

**The factory's landing:** I did not drive `land` by hand. Its named test and the new test file passed (15 tests).

**Gate:** the record in `build/round-1.gate.md` is a pass, with round scope.

**checks.md:** the change has none, so there were no acceptance checks to read.

**D1** (ship skips the check outside a git checkout) is already an open default in `decisions.md`, so I haven't raised it again.

**Not run:** the person's check on the Windows host in the spec's Verification.

## Evidence

$ mktemp -d /tmp/beh335.XXXXXX
$ git init -q -b main /tmp/beh335.2iwcnQ/repo && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335.2iwcnQ/repo/.gitignore && git -C /tmp/beh335.2iwcnQ/repo add -A && git -C /tmp/beh335.2iwcnQ/repo -c user.name=t -c user.email=t@t commit -qm init
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
$ git -C /tmp/beh335.2iwcnQ/repo branch --all
$ ls -a /tmp/beh335.2iwcnQ/repo
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py config
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet --strict
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py status
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py readiness
$ printf '/runs/\n.claude/worktrees/\n' > /tmp/beh335.2iwcnQ/repo/.gitignore && git -C /tmp/beh335.2iwcnQ/repo -c user.name=t -c user.email=t@t commit -qam narrow
$ cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new other --tier 1 --worktree
$ cd /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other && sed -i '' 's/^impact:.*/impact: none/' .sdlc/work/002-other/intent.md && printf 'runs/\n.claude/worktrees/\n' > .gitignore && mkdir -p .sdlc/work/002-other/runs && echo s1 > .sdlc/work/002-other/runs/builder.sessions && echo x > .sdlc/work/002-other/runs/.DS_Store
$ cd /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other && uv run --quiet --script <path-to-clone>/scripts/sdlc.py ship 002
$ git -C /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other diff --cached --name-only
$ grep -n '^stage:' /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.sdlc/work/002-other/intent.md
$ printf '/runs/\n.claude/worktrees/\n.DS_Store\n' > /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.gitignore
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
$ uv run --quiet --script scripts/sdlc.py vet
$ uv run --quiet --script scripts/sdlc.py config
