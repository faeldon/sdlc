Both kept changes are covered by the rework. Docs check: the README bullet is still long.

VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:251: the new bullet is long and carries a lot of detail (the full list of conditions that bring back the whole reviewer list). It could be split into two bullets. {docs S low}
- Done well: the README bullet and the new `build/round-<N>.answered.md` line in the file listing match the diff. The record's vouching, the `ANSWER_DELTA_PATHS` cap of 5 and the always-full restart round are all stated.
- Read: plugins/factory/README.md diff, the round-2 test diffs, and the docs the prompt names. I did not re-check the other root docs beyond what the diff touches. None of them mention `agent --task decided` or round reviews.
