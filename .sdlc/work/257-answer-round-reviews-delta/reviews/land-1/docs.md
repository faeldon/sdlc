VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:251: the new bullet runs long and could be split in two, with the conditions that bring back the whole reviewer list as the second. {docs S low}
- Done well: the README bullet and the new `build/round-<N>.answered.md` line in the file listing match the code. `ANSWER_DELTA_PATHS = 5` in `factory.py` is the cap the README names. The record's vouching, the `answered` field in `verdicts` and the always-full restart round are all stated. The README is where the factory's rules live, so no pointer is needed in AGENTS.md.
- Read: the README and `prompts/review.md` diffs, the round-2 docs review, and the `ANSWER_DELTA_PATHS` and `answered.md` references in the scripts. I searched AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md for rules on reviewing a round after an answer or on `reworked`, and none states one that this change makes false. I did not read those four docs in full. The stale-lines list was empty.
