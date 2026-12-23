VERDICT: PASS

## Notes

- **Kept change from round 1:** the rework made it. The Seeds button sentence in `docs/REFERENCE.md` now reads "that no change holds, whether open or shipped and not yet closed", which matches the startable count in the run below.
- **No `checks.md`:** the change folder has none (Tier 1), so there were no acceptance checks to read.
- **End-to-end path:** the Approach names no command, so I ran this worktree's `sdlc.py status --all` and `status --json` on a new scratch repo. It had a shipped, not yet closed change in a worktree whose `idea:` names seed `2026-10-01-1`.
  - That seed reads `building` with `009-reopen-drafts`. It is in no ready group and is listed under `1 being built`.
  - `startable` is 1, counting only the other seed.
  - The four `Problems` lines come from my minimal scratch `intent.md`, not from the change.
- **Dropped change and board:** the three named tests passed. They cover the shipped hold, the dropped change freeing its seed, and the board's register leaving out a shipped change's seed. I didn't start the board server.
- **Suite:** the gate record for round 2 is a PASS with `Scope: round`. I didn't rerun it.
- **Slots:** my first run of the scratch command exited 75 (slots stayed short) and never ran. The second try ran and is the one cited.

## Evidence

```
$ S=$(mktemp -d) && cd "$S" && git init -q -b main . && git config user.email t@example.com && git config user.name T && mkdir -p .sdlc/work && printf '# Ideas\n\nSeeds.\n\n## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n## [2026-10-02-1] [idea] Share drafts\n\nWhy.\n' > .sdlc/work/inbox.md && git add . && git commit -qm init && git worktree add -q -b 009-reopen-drafts .claude/worktrees/009-reopen-drafts && mkdir -p .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts && printf -- '---\nid: 009\nslug: reopen-drafts\ntier: 1\nstage: shipped\ncreated: 2026-10-04\nupdated: 2026-10-04\nidea: 2026-10-01-1\n---\n\n# 009\n' > .claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts/intent.md && W=<path-to-clone> && uv run --quiet --script "$W"/scripts/sdlc.py status --all && uv run --quiet --script "$W"/scripts/sdlc.py status --json | python3 -I -c 'import json,sys; d=json.load(sys.stdin); n=d["next_up"]; print(n["seeds"]); print(n["startable"], [i["id"] for i in n["items"]])'
$ uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
```
