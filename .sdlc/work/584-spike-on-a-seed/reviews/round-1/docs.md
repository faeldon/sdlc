VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1141: the new sentence leaves the next line (`numbering never counts. sdlc.py status lists…`) well past the file's ~100-column wrap. Reflow it. {docs S low}
- NIT: AGENTS.md:~356: this change reflows the whole skills-that-write bullet, not just the added `spike`. The diff is noisy, but the content is correct. {docs S low}

Done well:
- The new facts are each said once, in the doc that owns them. The factory README holds the skill, the `runs/spike.jsonl` row and the `.sdlc/reports/spikes/<id>/` state layout. REFERENCE.md holds the host-visible parts: the notes table row, the `Sdlc-Spike` seed keys and the worktree line. FEATURES.md and PROCESS.md map them, and `guide/process.md` points to the skill.
- AGENTS.md's count of writes before a WAIT is now Eleven, and the later "outside the eleven above" reference is updated to match. The `spike` skill is added to the list of skills that write.
- I found no doc line the diff makes false. The prompt named no stale lines. The `branch-figures` command exists in `sdlc.py`.

Read: AGENTS.md, the docs diffs (FEATURES, PROCESS, REFERENCE, guide/process.md), the factory README diff, and `intent.md`. I did not read the spec, the plan or the code diffs, and I did not read CONTRIBUTING.md or the root README in full. I grepped them for other mentions of the factory skills and found nothing that needed updating. I ran no gate.
