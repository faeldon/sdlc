VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:282: the lists of host commands here and at line 314 ("the factory's other host commands") don't name the landing probe. The probe does get the same environment and no `SDLC_CPUS`. {docs S low}

**Kept change and nits**
- **AGENTS.md:295-299:** the sentence now says scope and the probe are "the only host commands a read-only reading (`preflight`, `land-check`) runs, each with no prompt". The false claim about commands granted with no prompt is gone, and no line in `AGENTS.md` is over 100 columns.
- **Factory README nits:** both are done. The risk-signal list now names the probe refusing or not reading, and autopilot's holds list names a change the probe refuses or can't read.
- **REFERENCE.md:282 nit:** still true, so it's raised again above.
- **Round 1 `PREEXISTING` line** (the risk-signal list leaves out `behind` and a person's step): already filed, so I haven't repeated it.

**Done well**
- The rework makes `run_probe()` read the base branch's name from the main checkout. The docs' claim that a change can't edit its own probe's answer now matches the code, and `run_probe()`'s docstring says why.

**What I read**
- **Change folder:** `spec.md`, `plan.md`'s build departures, the build's round 2 report and gate record, and my round 1 review. I only saw the start of `intent.md` this round.
- **Diff:** the diffs of `AGENTS.md`, `docs/REFERENCE.md`, the factory README, the land skill, `landing.py`, `factory.py` and `autopilot.py`. I didn't review the test diffs.
- **Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for the probe and host-command claims, and read the matching passages.
- **Commands:** `git status`, `git diff`, `grep`, `sed` and an `awk` line-length check. I didn't run the gate or any tests.
