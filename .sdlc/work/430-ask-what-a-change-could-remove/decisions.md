# Decisions

- [x] D1 (builder round 1, blocking): Who refreshes `.sdlc/setup.json` for the guide edit? The guard refuses `sdlc.py record` to the builder because it is a `/sdlc:setup` step. Recommend the person runs `uv run --quiet --script scripts/sdlc.py record` in this worktree. → decided: the person runs `record` in this worktree, or `/sdlc:setup`
  - OPTION: the person runs `record` in this worktree, or `/sdlc:setup` — the gate goes green and the record is made by the step meant to make it; it needs the person to act before the gate reruns
  - OPTION: the builder edits `setup.json`'s guide hash by hand — no wait; but it does what the guard reserves for the person
  - OPTION: drop the guide block and state the principle elsewhere — no record needed; it breaks R5
  - WHY: R12 asks for `record`, and the guard's refusal says only the person may run it
