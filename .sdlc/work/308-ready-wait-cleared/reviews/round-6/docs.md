VERDICT: PASS

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

The third nit's sentence is now at `plugins/factory/README.md:254-255`. I kept the earlier wording and line numbers so they match earlier rounds.

**The kept change:** it was made. `accept_build()` now keeps the uncommitted digest after a refused commit, and `land_parts()` no longer has the separate shipped branch. `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` is the test it asked for, according to the builder's report; I didn't run it.

**The rework and the docs:** nothing I checked became false.
- The docs say passed checks are those that passed "on the build as it stands". That now also holds after a refused commit.
- Moving `_commit_failed()` into `factory.py` follows the rule in `landing.py`'s docstring: a function `factory.py` also calls stays there.

**Done well:** `accept_build()`'s docstring says why a shipped but uncommitted change keeps the digest: ship writes only in the change's folder, so an unedited rerun still matches and a later edit doesn't.

**What I read:**
- This change's diff of `AGENTS.md`, `docs/FEATURES.md`, `docs/REFERENCE.md`, the factory README, both factory skills, `factory.py`, `landing.py`, `factory_records.py` and `test_modules.py`.
- `decision-2.md`, `build/round-6.md`, my round 5 review and the file hashes for rounds 5 and 6.
- Targeted greps of the docs for `precheck`, failed commits, `ready-waits` and the "refuse to add" sentence.

I didn't reread the docs from start to finish, since earlier rounds covered them. I didn't run the gate or any tests.
