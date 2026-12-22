VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:235: "A guard is a key named for a step, holding the states" doesn't fit `STAGE_LIFECYCLE`'s `starts` and `holds`, which hold (tier, stage) pairs. {docs S low}

The change kept last round is made. `plugins/factory/README.md` now says `start --for build`, `patch` and `restart` refuse, naming the train, and that `fresh` leaves the branch where it is, `held` or refused. This matches `cmd_fresh()`: every `held` return and the `train_refusal()` refusal come before `fresh_branch()`. The builder used different words from my round-2 edit, and theirs are more accurate. `held` also covers a run at `stage: build` and one upgraded to Tier 2 part way, which "where a patch round is on offer" left out. The `cmd_fresh()` docstring now agrees.

I found no doc made false by the rework.

Done well: the rework fixes the same gap in the `cmd_fresh()` docstring, not only in the README.

What I read:
- `build/round-3.md` and `build/round-3.gate.md` (PASS).
- My round-2 review.
- The diffs of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/PROCESS.md` and the factory README.
- `cmd_fresh()` and `STAGE_LIFECYCLE`.

I ran no tests; the behaviour of `fresh` comes from reading the code.
