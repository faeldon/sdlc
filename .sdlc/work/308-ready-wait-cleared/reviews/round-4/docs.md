VERDICT: PASS

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

The third nit's sentence is now at `plugins/factory/README.md:254-255`. I kept the earlier wording so it matches the round-3 nit.

**Kept change:** the docs one is done. The README's list of risk signals now says "acceptance checks not already passed on the build as it stands", which matches the land skill's list.

**Rework:** `landing.py` now also treats checks as passed when a change is shipped but its commit failed (`_shipped_uncommitted()`, and the `land_parts()` docstring says so). This is a rerun of a landing whose checks had already passed, so it makes no doc I read false. `tests/test_land.py` needs no doc change.

**Done well:** the README edits give the same account of `precheck` in the landing paragraph, the question's description, the loop-states table and the command summary.

**What I read:**
- The round-4 diff of `plugins/factory/README.md`.
- The relevant parts of `landing.py`.
- `decisions.md`.
- Targeted greps and line ranges of `docs/REFERENCE.md`, `docs/FEATURES.md`, `README.md`, `docs/CONTRIBUTING.md` and the land skill, for acceptance checks, failed commits and `ready-waits`.
- `AGENTS.md`, as loaded in my context.

I didn't reread the docs the rework left unchanged from start to finish, since earlier rounds had covered them. I didn't run the gate or any tests.
