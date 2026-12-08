VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1736: The list of what the report's *Quality* section holds ("red gates, depth and unreviewed landings") leaves out the new round-check misses line. {docs S low}
- NIT: AGENTS.md:335: "`child_env()` strips from every other child" is slightly broad, since git and `sdlc.py` don't get their environment from `child_env()`. "From every other host command and agent session" is exact. {docs S low}

The first nit's text is now at `docs/REFERENCE.md` lines 1694 and 1738.

**Kept docs changes:** all four were made.
- The `SDLC_CPUS` list now includes `round_check`.
- The `gate_fail` text separates the build-round gate from the landing gate.
- `builder.md` now describes both gates, in both places.
- The gate paragraph is updated in `arbiter.md` and all seven reviewers. It matches `cmd_gate()`, where only a build round can run `round_check`.

**Done well:**
- The three reviewers that called the gate record "the whole suite's result" now say a `Scope: round` record covers only the tests the round check picked.
- The rework adds `round_check` to `run_digest()`. The factory README's "the base branch's factory config or gate changed since the yes" still holds.

**Read:**
- **Change folder:** `decisions.md`, the round 2 builder report and gate record, and my round 1 review. D1 and D2 are open defaults, and I haven't raised them again. I didn't reread `intent.md`, `spec.md` or `plan.md` this round.
- **Diff:** `git status`, and the doc, agent prompt, build skill, config, `retro.py` and `factory.py` diffs. Part of the `factory.py` diff was cut off in one output and read in a second. I didn't read the test diffs.
- **Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for gate, check and run-digest wording and read the matching passages, not each file end to end.
- **Commands:** only `git`, `grep`, `sed`, `cat` and `ls`. I didn't run the gate or any tests.
