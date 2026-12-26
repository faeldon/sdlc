VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1141: the new sentence leaves the next line (`numbering never counts. sdlc.py status lists…`) well past the file's ~100-column wrap. Reflow it. {docs S low}
- NIT: AGENTS.md:~356: the whole skills-that-write bullet is reflowed, not only the added `spike`. The content is correct, but the diff is noisy. {docs S low}

Done well:
- Each new fact is said once, in the doc that owns it:
  - The factory README holds the skill, the `runs/spike.jsonl` row and the `.sdlc/reports/spikes/<id>/` layout.
  - REFERENCE.md holds the host-visible parts: the notes table row, the `Sdlc-Spike` seed keys and the worktree line.
  - FEATURES.md and PROCESS.md map them, and `guide/process.md` points to the skill.
- AGENTS.md now says "Eleven" writes before a WAIT. That is the ten that were there plus the spike, and its later "outside the eleven above" is updated to match. `spike` is added to the skills that write.
- The rebase didn't make any doc line false. The prompt named no stale lines.

Read: AGENTS.md, and the diffs of FEATURES.md, PROCESS.md, REFERENCE.md, `guide/process.md` and the factory README. I also read `intent.md` and the round-1 docs review. I read none of the code diffs and ran nothing, so I didn't check that `branch-figures` exists in `sdlc.py`. The round-1 review confirmed it. If the rebase renamed it, that would settle it.
