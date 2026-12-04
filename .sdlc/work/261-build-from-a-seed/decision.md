DECISION: READY

**Why:** Every requirement is built and tested by the reviewers' account. Round 2's code, test, behaviour and docs reviews are all `VERDICT: PASS`, and the round-2 gate is `GATE: PASS` (`./check.sh`, exit 0). Both changes kept from round 1 are done. Only nits remain, and no Critical or High finding is open. The two open defaults are small and the spec's own assumptions cover them.

**Open items:** none. The remaining nits are in the round-2 reviews:
- The `opened` write could be made atomic (code reviewer).
- A comment is needed where the rerun reuses the change's `intent.md` as the scaffold (code reviewer).
- Two test-structure nits (test reviewer).
- README wording nits (docs reviewer).

**Decisions to confirm:**
- CONFIRM: D1: The build added the clause `, and run the factory on it: the builder plans and builds it` to the seed question, one clause beyond R4's list, so the yes visibly starts a build, as `build_question()`'s opening does. The person's yes at the landing is enough because the question is shown to them verbatim and the clause adds no new write.
- SETTLED: D2: The spec's assumptions say `_reports()` writes `.sdlc/reports/.gitignore`, the same file autopilot and shots already write. The R1 test allows it by name.

**For the person at ship:** Look first at `cmd_seed()` and `cmd_open_seed()` in `plugins/factory/scripts/factory.py` (the nits point at about lines 8042 and 8131). Then look at `tests/test_factory_seed.py`, in particular the refusals-write-nothing tests and `test_open_seed_refuses_a_seed_taken_since_shown`. No published interface beyond what the spec approved is touched.

- IMPACT: minor — someone holding the previous release can now run `/sdlc-factory:build <register id>` to build from a seed, with the intent drafted privately and the change opened only after one yes.

There is no `notes.md` in the change folder, so there are no undone items to dispose of.
