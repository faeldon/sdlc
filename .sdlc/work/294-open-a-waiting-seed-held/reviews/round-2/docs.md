VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:864: a hold-only Tier 2 waiting on your yes shows on the board as "a Tier 2 has no spec draft yet", not "waits for your yes", because `seed_draft()` needs `runs/spec-draft.md` for `waits`. The sentence could say so; whether the card should instead read as waiting is a code question this pass doesn't settle. {docs S low}

**Done well:**
- The kept docs change was made. `plugins/factory/README.md` now limits the spec-writer skip, and the hold-only question, to a Tier 2 whose group holds no nit.
- The reworked `hold_only` text in the build skill and the nit-id rule in the intent skill don't contradict `docs/REFERENCE.md` or the factory README.
- The `taker` fix in `scripts/sdlc.py` fits what `docs/REFERENCE.md` already says: a dropped change builds nothing, and an `After:` seed's `change` is the open change taking it.

**Read:**
- The change's `spec.md`, `decisions.md`, the round 2 builder report and my round 1 review. I did not reread `intent.md` or `plan.md` this round.
- `git status`, and the diff of `docs/REFERENCE.md`, `plugins/factory/README.md`, both skills and `scripts/sdlc.py`.
- A grep of `docs/REFERENCE.md` for the seed-card sentence behind the nit. `AGENTS.md` was in my context.

I did not reopen `README.md` or `docs/CONTRIBUTING.md`, which passed in round 1 and which the rework doesn't make false as far as the diff shows. I did not run the gate or any tests.
