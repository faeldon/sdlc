VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:"The factory" paragraph (the sentence "a reply whose evidence fails, holding verdict or decision lines that disagree, none of them first (`opening()`, …), a READY decision that leaves an open default it may not carry to the landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends"): this list of mended stops is now incomplete. The diff adds `NO_REASON`, an ESCALATE with no reason the script reads, which is mended once a round through `mend.md`'s `reason` part. Add it to the list after the `uncarried()` clause, for example "an ESCALATE with no reason the script reads (`NO_REASON`)". Also add a clause saying the reply reader unwraps a one-pair backtick `- ESCALATED:` line (`unwrapped()`, copied in `factory_records.py` and pinned by a test), or point to `factory.py`.

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:208-210: the edited bullet leaves a long line, and `to \`entries.md\`` now runs past the wrap. {docs S low}
- Done well: REFERENCE.md's `preflight` paragraph names `untracked`, `--add` and `--leave` and the refusal rule in one place. The ship SKILL.md Step 0 and Step 6 edits agree with it, and the land skill states the snapshot rule.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read plugins/factory/README.md by grep, the diff of REFERENCE.md, ship and land SKILL.md, mend.md and the `factory.py` hunks, and `intent.md`. I did not read the `sdlc.py` and `landing.py` hunks in full, so I could not check that the `land` skill's snapshot wording ("with no snapshot it refuses") matches the code.
- Unsure: whether REFERENCE.md's ESCALATE bullet needs a line about backtick-wrapped reasons. I judged not, since it only names the reason line format.
