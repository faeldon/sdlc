VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~1277: it says the groom proposes a theme for "every idea and bug with none, moved or not". `cmd_groom`'s `themeless` leaves out an entry an open change takes and one tagged `[building]`. The same sentence in README.md, docs/FEATURES.md and docs/PROCESS.md has the same gap. Adding "that isn't being built" would make it exact. {docs S low}
- NIT: docs/REFERENCE.md:~1283: the line about what a groom refuses to change is now one very long line. Rewrapping it would match the file's other paragraphs. {docs S low}

**Done well:**
- Every place that named `--themes` or the status nudge is gone or now names the groom. A grep of the `.md` and `.py` files finds only the factory autopilot's unrelated `--themes` flag, plus tests and change records.
- The `groom` JSON keys the docs name (`themeless`, `themes`, `unranked`, `open_milestones`) match `cmd_groom` and `_groom_unranked`.
- The `_groom_refusals` change (a bug may change `Theme:` and `Priority:` only) matches the `RERANK_KEYS` sentence in REFERENCE.
- The new status wording in `skills/status/SKILL.md` and the revised pointer in `skills/bug/SKILL.md` are accurate.
- The FEATURES.md and PROCESS.md edits stay consistent with the README. The PROCESS.md node's call list now drops `status` from `/sdlc:idea`, which fits the removed `status *` rule.
- AGENTS.md and CONTRIBUTING.md need no change. Their only groom mention is the branch-file row, which is still true.

**Read:** AGENTS.md, README.md, docs/CONTRIBUTING.md (groom references), docs/REFERENCE.md, FEATURES.md and PROCESS.md diffs, the `skills/status` and `skills/bug` diffs, the `scripts/sdlc.py` diff, and the intent. I ran only `git diff`, `git status` and greps.
