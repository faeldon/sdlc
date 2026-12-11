VERDICT: PASS

## Notes

**End to end, in a scratch repo whose `.gitignore` holds `runs/`:**
- `new` exited 1 and named `.gitignore:1`, `runs/` and the probe path. No branch was made and the tree stayed clean.
- `config` listed three hits in `work.ignores`, with `work.ignored` false and the same sentence in `warnings`.
- `vet --strict` exited 1 with the one `ignored` problem, and `status` printed it.
- `readiness` gave `ready: false`, with `work` marked `missing` and required.
- With the rule narrowed, `new` opened `001-thing`. With the rule back and a `runs/builder.sessions` file present, `ship` exited 1, named each ignored path and ended `Not stamping.` Nothing was staged and `stage:` stayed `test`.
- With only `.DS_Store` ignored, `ship` stamped and staged the intent and the session file, and left both `.DS_Store` files out.

The earlier `ship` refusals in that scratch repo (wrong argument, no `impact:`, missing `updated` and `shipped`) came from my hand-written intent, not from this change.

**Tests:** the new test file and the factory landing's named test passed (16 tests). `vet` on this worktree, rebased onto main, reports no problems.

**Gate:** `build/land-1.gate.md` records a pass of `./check.sh` at full scope.

**checks.md:** the change has none, so there were no acceptance checks to read.

**D1** (`ship` skips the check outside a git checkout) is already answered in `decisions.md`, so I haven't raised it again.

**Not run:** the factory's `land` by hand (its named test covers it), and the person's check on the Windows host in the spec's Verification.

## Evidence

$ mktemp -d /tmp/beh335land.XXXXXX
$ git init -q -b main /tmp/beh335land.F5JsfS/repo && printf '.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo config user.name t && git -C /tmp/beh335land.F5JsfS/repo config user.email t@t && git -C /tmp/beh335land.F5JsfS/repo add -A && git -C /tmp/beh335land.F5JsfS/repo commit -qm init && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo commit -qam ignore
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
$ cd /tmp/beh335land.F5JsfS/repo && git branch --list && git status --short && uv run --quiet --script <path-to-clone>/scripts/sdlc.py config
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet --strict
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py readiness
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py status
$ printf '.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo commit -qam narrow && cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
$ cd /tmp/beh335land.F5JsfS/repo && git switch -qc 001-thing && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git add -A && git commit -qm open && printf 'runs/\n.claude/worktrees/\n' > .gitignore && git commit -qam rule && mkdir -p .sdlc/work/001-thing/runs && echo s > .sdlc/work/001-thing/runs/builder.sessions
$ cd /tmp/beh335land.F5JsfS/repo && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\nimpact: patch\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git commit -qm impact .sdlc/work/001-thing/intent.md
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py ship 001
$ cd /tmp/beh335land.F5JsfS/repo && git diff --cached --name-only && grep '^stage:' .sdlc/work/001-thing/intent.md && printf '.DS_Store\n.claude/worktrees/\n' > .gitignore && git commit -qm narrow .gitignore && touch .sdlc/work/001-thing/.DS_Store .sdlc/work/001-thing/runs/.DS_Store
$ cd /tmp/beh335land.F5JsfS/repo && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\nupdated: 2026-12-11\nshipped:\nimpact: patch\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git commit -qm fields .sdlc/work/001-thing/intent.md
$ cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py ship 001
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
$ uv run --quiet --script scripts/sdlc.py vet
