VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:796-798: it says that while a landing train still has the change to land, "`start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train". `fresh` usually doesn't. `cmd_fresh()` returns `state: held`, exit 0, for a change that `patch_offer()` accepts (factory.py:10962-10969), and that return comes before `train_refusal()` (factory.py:10977). A live member with a READY at `stage: test`, or one at `stage: shipped` and not yet landed, takes that path, so it gets no refusal and no mention of the train. The branch stays where it is either way. Edit to: "While a landing train still has the change to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it first. `fresh` leaves its branch where it is: `held` where a patch round is on offer, and otherwise refused."

## Notes

- NIT: docs/CONTRIBUTING.md:235: "A guard is a key named for a step, holding the states" doesn't fit `STAGE_LIFECYCLE`'s `starts` and `holds`, which hold (tier, stage) pairs. {docs S low}

The three kept changes are all made:
- `docs/PROCESS.md` now says which states are stored.
- `docs/CONTRIBUTING.md` says the same, and no longer claims only the stage is stored.
- `AGENTS.md` now names `mark-spec`, `write-spec` and `tell` as commands that still compare the stage themselves.

Done well: the reworked text also names the train member's `landed` and `ejected` as stored, which my round-1 edit had missed.

On the CHANGE: I worked it out from the code and didn't run it. The `fresh` test in `tests/test_train_lifecycle.py` expects a refusal for a live member, so its fixture evidently isn't one a patch round is offered to. A run of `fresh` on a live READY member would settle it. The `cmd_fresh()` docstring already says such a change is `held`, but its "`refused` ... as for a change a landing train still has to land" reads wider than the code does.

What I read:
- The diffs of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/PROCESS.md` and the factory README.
- The diffs of `factory.py`, `landing.py`, `parking.py`, `patch_round.py`, `train.py`, `closing.py`, `run_records.py` and part of `sdlc.py`.
- `cmd_fresh()`, `patch_offer()`, the train guard tests and part of `tests/lifecycles.py`.
- `intent.md`, `spec.md`, `plan.md`, my round-1 review and `build/round-2.md`.
- Greps of `README.md`, `docs/REFERENCE.md` and the other docs for lifecycle and stage claims.

My first read command exited 75 (no machine slot). The same files read on later calls.
