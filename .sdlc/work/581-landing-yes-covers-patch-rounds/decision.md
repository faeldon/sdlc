DECISION: READY

**Why:** Every reviewer in round 2 returned `VERDICT: PASS`. The round-2 gate passed, including `./check.sh --round --remote`. The only open `notes.md` items are minor follow-ups, and the rest sits in `decisions.md`. R1 is ticked, and D7 is a finding, not a blocker. I judged D1–D6 from the decision lines and the requirement numbers they cite, and I did not open `spec.md`. I checked the reviews only for verdicts and open Critical or High findings, not their content.

**Open items:** none. No CHANGE is unresolved in round 2.

**Decisions to confirm:**
- SETTLED: D1: R15 in the spec keeps each change's own patches, and the stacked tip would also carry other changes' work, so per-round diffs follow the spec.
- SETTLED: D2: R10 asks for one regate, and halting on the second empty round in a row keeps the train from looping on a flaky red. Rounds 1 and 2 and the passing gate found no fault.
- SETTLED: D3: R16 and R2 apply here, and the kept-lines rounds open whether or not the base branch has a check. The ungated question therefore has to say so, or the yes would cover a patch it never named.
- SETTLED: D4: AGENTS.md and `tests/test_modules.py` keep every commit in `landing.py`, so a put-back refuses while a round is unamended. The gate's test run passed.
- SETTLED: D5: ejection still runs in autopilot's train and on every other stop. The tests switch patching off to keep testing that path, and R1/R2's own tests cover the patch path.
- SETTLED: D6: round 2's docs review passed. The AGENTS.md block limit leaves no room beside the hook sentence, so the sentence goes beside `NO_PATCH_AUTOPILOT` in the Autopilot block.

**What the person should see at the landing:**
- SHOWN: D7 (README.md:238-246 wrapping) — wrap only, so it is no blocker. Fix it with the next doc edit.
- SHOWN: the `land` skill is at 32,992 of its 33,000 bytes — the next addition to Step 3 needs a side file.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py` and `train.py`, which are sensitive paths. Check the patch-round stop rules (R10, the cap, loop and terms halts) and the question wording (`PATCHED_KEPT_SAID`).
- No published interface is touched beyond what R1 in `decisions.md` approved.

- IMPACT: minor — a landing yes now covers patch rounds, so someone holding the previous release can newly have patches applied under a single yes.

- UNDONE: A train round whose arbiter writes a `verified.md` the script can't read stops the train (`cause` `patch`) rather than mending it once, as a landing round's `mend` does. A `patch-mend` for the arbiter's own reply would keep the train going. → seed: patch-mend for a train round's unreadable arbiter verified.md
- UNDONE: The land skill sits at 32,992 of its 33,000 bytes: the next addition to Step 3 needs another side file, or the `commit` bullet's disposition list moved to one. → seed: move the land skill's commit-bullet dispositions to a side file
