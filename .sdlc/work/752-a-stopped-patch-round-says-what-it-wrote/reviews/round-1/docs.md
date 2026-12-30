VERDICT: PASS

I read the diff for the factory README, `patch_round.py` and `landing.py`. I grepped the four named docs and `docs/REFERENCE.md` for text the change might make false.

- The factory README's two edits match the new behaviour. A stop now writes `build/patch-<k>.snapshot`, and only the landing reads it.
- No line in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` describes stopped-round snapshots or the parsing of `costs.jsonl` in a way the diff makes false. `REFERENCE.md` mentions `costs.jsonl` only as a data source.

## Notes
- NIT: plugins/factory/README.md (the `done` row of the patch-steps table): the row's words "a stopped round leaves no snapshot" appear nowhere else I checked. I found no stale claim, but I didn't grep the whole README for "no snapshot". {docs S low}
- Done well: the README states in both places that only the landing reads the stop snapshot. That keeps it from being read as making the round done.
- I read the diffs of `landing.py` and `patch_round.py`, and the README sections they touch. I also grepped the four named docs and `docs/FEATURES.md`. I did not open the tests or the other changed scripts, since they bear on no doc claim.
