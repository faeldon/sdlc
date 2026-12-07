VERDICT: PASS

## Notes

- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

The third nit's sentence is now at `plugins/factory/README.md:254-255`. I kept the earlier wording so it matches the earlier rounds.

**The rework:** the change in `landing.py` narrows when a shipped but uncommitted change shows its checks as `passed`. Its latest accept attempt must now also be `PASS`. The comment above that code says so, and the `land_parts()` docstring still holds. A search of the docs and the land skill for failed or refused commits found nothing, so nothing there became false. `tests/test_land.py` needs no doc change.

**Done well:** the new comment in `land_parts()` explains why a shipped change is read differently, and says a later failed `accept` removes `passed`.

**What I read:**
- The diff of `AGENTS.md`, `docs/`, the factory README, both factory skills and `landing.py`.
- `build/round-5.md`, the round-4 docs review and `decisions.md`.
- R12 in `spec.md`.
- Targeted greps of the docs for `ready-waits`, the "refuse to add" sentence and failed commits.

I didn't reread the unchanged docs from start to finish, since earlier rounds covered them. I didn't run the gate or any tests.
