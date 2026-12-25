VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:595: the list of host commands the factory runs with `SDLC_CPUS` set names `check`, `round_check` and `build`, but not `bisect_check` or `land_rest`. The omission predates this change for `land_rest`. Add them if the list is meant to be complete. {docs S low}
- NIT: docs/REFERENCE.md:3066: `gate_fail` says the script gate runs `check` on each landing. A bisected prefix's `Scope: bisect` attempt isn't mentioned there. Whether it counts depends on how `gate_fail` reads the attempts, so I didn't verify it. {docs S low}

Done well:
- The new key is documented in each place a reader would look:
  - REFERENCE.md's config example and prose, which give the `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT` contract and say a bisect's pass never lands a change.
  - CONTRIBUTING.md, `.sdlc/SDLC.md` and `check.sh`'s header for this repo's `--failed`.
  - The factory README and the land skill, with the new `Scope: bisect` and `Bisects:` line.
  - The retro `gated` docs, which now say a bisect's seconds count in neither `check` nor `land_rest`.
- `CONFIG_KEYS` in `sdlc.py` has `bisect_check`, so REFERENCE.md's key list matches the code.
- Each doc says the same thing, with no contradictions between them.

I read the diffs for the docs, `check.sh`, `config.toml`, the `sdlc.py` and `retro.py` hunks, `intent.md`, AGENTS.md and the grep results for `round_check` and `land_rest`. I did not read `spec.md`, `plan.md`, README.md, `decisions.md` or the factory scripts' diffs, and I ran no gate or `--help` check.
