DECISION: READY

**Why**
Both outcomes in the intent are built, each with a test, and every round 2 reviewer passed with a green `./check.sh` on record. The one change the arbiter kept, a `docs/REFERENCE.md` sentence about older records, is in, and what is left is minor nits recorded in `findings.md`. Marking autopilot's `accept` runs goes slightly past the intent's wording, but `plan.md` explains it and it follows the outcome that only a person's run counts.

**Open items**
No unresolved CHANGE. These nits are recorded as `minor` in `findings.md`:
- code: `accept` on a shipped change whose commit was refused records the landing step `recheck`, not `checks`, so the board's label is off on that path (F1).
- security: the `_accept_by()` docstring doesn't say its label is self-reported (F3).
- code, docs, test: one line in `docs/REFERENCE.md` near line 1674 is still far longer than its neighbours (F2, F5, F6).

**Decisions to confirm**
None. The change has no `decisions.md`.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`, a sensitive path. `_land_readiness()` now asks for `accept` on a shipped change whose commit was refused, and `cmd_land()`'s rerun branch refuses before it ships or commits anything.
- Then `_accept_by()` in `plugins/factory/scripts/factory.py` and `landing_accepts()` in `scripts/factory_records.py`. A loop's attempt now carries `By: train` or `By: autopilot` and isn't counted as a stop.
- Loop attempts recorded before this change have no `By:` line and are still counted, so the retrospective can overcount older landings. `docs/REFERENCE.md` now says so.
- The behaviour check ran the train loop for real, but tested autopilot's mark by setting its marker on `accept`, not through a full `autopilot --run`.

- IMPACT: patch — the retrospective's accept-stop count is more accurate, and a person's rerun after a refused commit no longer commits with unpassed checks; nobody gains a new command or setting.

`notes.md` doesn't exist for this change, so there are no undone items to dispose of.
