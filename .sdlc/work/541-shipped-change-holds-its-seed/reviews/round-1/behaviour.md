VERDICT: PASS

## Notes

- **No `checks.md`:** the change folder has none (Tier 1), so there were no acceptance checks to read.
- **End-to-end path:** the Approach names no command, so I ran the closest one. It was this worktree's `sdlc.py status --all` and `status --json` on a new scratch repo, with a `shipped`, not yet closed change in a worktree whose `idea:` names seed `2026-10-01-1`.
  - That seed reads `building` with `009-reopen-drafts`. It is in no ready group and is listed under `1 being built` beside the change.
  - `startable` is 1, counting only the other seed.
  - The seed after it (`After:`) reads `ready` with `depends_on: ['009']`. This is what `decisions.md` D1, a default the builder is going ahead with, describes. The Outcome's "stays `waiting`" wording conflicts with it, and D2 already records that, so I haven't raised it again.
  - The four `Problems` lines in the output come from my minimal scratch `intent.md`, not from the change.
- **Board and dropped change:** I didn't start the board server. The named tests cover `register()`'s count and groups, and show that a dropped change frees its seed. All 5 passed.
- **Suite:** the gate record for round 1 is a PASS with `Scope: round`. I didn't rerun it.
- **Refused for lack of slots:** a few of my read-only calls exited 75 and never ran. Everything the verdict rests on ran afterwards.

## Evidence

```
$ S=$(mktemp -d) && cd "$S" && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\nAfter: 2026-10-01-1\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: 2026-10-01-1\n---\n\n# 009\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md && W=<path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && uv run --quiet --script "$W"/scripts/sdlc.py status --all && uv run --quiet --script "$W"/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; d=json.load(sys.stdin); n=d["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
$ uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py::test_status_json_carries_each_seeds_standing
```
