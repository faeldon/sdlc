VERDICT: PASS

## Notes

- **No `checks.md`:** the change folder has none (Tier 1), so there were no acceptance checks to read.
- **End-to-end path:** the Approach names no command, so I ran `sdlc.py status` on a new scratch repo. It had a change in a worktree, shipped and not closed, whose `idea:` names seed `2026-10-01-1` and whose Approach takes in nit `2026-10-03-1`.
  - **Shipped, `idea:` line:** `status --all` lists the seed under `1 being built` beside `009-reopen-drafts`, and in no ready group. The seed after it reads `ready` with `009` in `depends_on`, which is D1's answer.
  - **Shipped, taken-in nit:** once the `Nits taken in:` line was added, `startable` was 2. That counts the dependent seed and the other nit only.
  - **Before the change:** the base commit's `sdlc.py`, run on the same repo before that line was added, offered the shipped seed as `ready` with `startable` 3.
  - **Dropped:** the seed reads `ready` again, the seed after it reads `waiting`, and `startable` is 3.
  - The `Problems` lines in `status --all` come from my minimal scratch `intent.md`, not from the change.
- **Board:** the five named tests passed, including the board's register leaving out a shipped change's seed and matching `status`. I didn't start the board server.
- **Callers after the rebase:** the search shows all three `next_up()` calls in `scripts/` passing `holding`. I ran it this time without the two pipes the earlier reply cited.
- **`■ Bugs` line:** it still reads the open changes only. That is already recorded as F1 and F3 in `findings.md`, so I haven't raised it again.
- **Suite:** the gate record for this landing round (`build/land-1.gate.md`) is a PASS of `./check.sh`. I didn't rerun it.

## Evidence

```
$ grep -rnE "next_up\(|\[.holding.\]|next_up\b.*seeds" scripts plugins/factory/scripts skills plugins/factory/skills
$ mkdir /tmp/b541-land1b && mkdir /tmp/b541-land1b/repo /tmp/b541-land1b/base && git archive 82a8eb078264c0fe9b12eeecdd734c7280e309df scripts templates defaults guide .claude-plugin | tar -x -C /tmp/b541-land1b/base && cd /tmp/b541-land1b/repo && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\nAfter: 2026-10-01-1\n\n## [2026-10-03-1] [nit] A small thing\n\nTheme: drafts\nPaths: `scripts/drafts.py`\nCost: S\nValue: low\nRaised by: 001-x (correctness)\n\n## [2026-10-03-2] [nit] Another thing\n\nTheme: drafts\nPaths: `scripts/drafts.py`\nCost: S\nValue: low\nRaised by: 001-x (correctness)\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: [2026-10-01-1, 2026-10-03-1]\n---\n\n# 009 — reopen\n\n## Approach\n\nDo it.\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md
$ cd /tmp/b541-land1b/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed/scripts/sdlc.py status --all
$ cd /tmp/b541-land1b/repo && uv run --quiet --script /tmp/b541-land1b/base/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; n=json.load(sys.stdin)["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
$ printf '\nNits taken in: 2026-10-03-1\n' >> /tmp/b541-land1b/repo/.claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md
$ cd /tmp/b541-land1b/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; n=json.load(sys.stdin)["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]]); print([r["id"] for g in n["all"] for r in g["items"]] if "all" in n else sorted(n))'
$ python3 -I -c 'import pathlib; p=pathlib.Path("/tmp/b541-land1b/repo/.claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md"); p.write_text(p.read_text().replace("stage: shipped","stage: dropped"))'
$ cd /tmp/b541-land1b/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; n=json.load(sys.stdin)["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
$ uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py::test_status_json_carries_each_seeds_standing
```
