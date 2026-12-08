DECISION: READY

**Why:** Round 2's reviewers all pass, the three changes the arbiter kept are made and tested, and the round-2 gate is green. Nothing in the reviews suggests the spec was wrong. R8's timing is judged as done at the landing, as the builder's `PERSON:` line asks; it is already a `checks.md` section, and a wall-clock limit would not be reliable in the suite.

**Open items**
- No unresolved CHANGE. What remains are nits that `findings.md` records as minor.

**Decisions to confirm**
- SETTLED: D1: R1 counts the whole of `cmd_train(root)`, so the memo has to cover its preamble too. `landing.cmd_train()` opens it only when no flag is given, and the code and security reviews had no objection.
- SETTLED: D2: `load_config()` only reads, and its memo is dropped when the call returns (`factory.py: git_memo()`), so no git answer can go stale across a step. The security review checked this in round 1, and `plan.md` records the departure from the Design's wording.
- SETTLED: D3: the spec's Verification says M24 is read from real factory rounds after landing, not from these notes. Both round figures were measured the same way, `notes.md` says how and under what load, and the code review had no objection.
- SETTLED: D4: this keeps R8's 15-second line exactly as the spec wrote it. The spec's Boundaries require asking only before lowering it.

**For the person at ship**
- **Run `Slow train tests` on a quiet machine first.** No quiet-machine timing exists. At load 50 to 60 the two reworked loop tests took 20 to 23 s. The reviewers' expectation that all six pass is an estimate, with little margin. If it fails, do not lower the 15 s line without deciding to.
- **The seconds in `notes.md` show no speed-up.** The suite sum went from 6,484 to 15,258 s under heavy load. The round figures (556 and 488 s) are pytest's own time, not R13's wall time of `./check.sh`. The git counts are the solid result: 743 down to 352.
- **The memo goes further than the spec's Design says.** The Design says nothing else opens one and no landing step does. Steps that call `load_config()` now open one for the length of that call.
- **Diff to read first:** `factory.py`'s `_git_class()` and `_git_call()`, then `landing.py: cmd_train()`, which is a sensitive path.
- **Stacked in a train:** `Removed tests are accounted for` and `Nothing newly skipped` diff from `main`, so they would also judge any changes stacked below this one.

**Release impact**
- IMPACT: patch — the train's reading starts far fewer git processes and returns the same JSON; nobody has to do anything differently.

**Undone items**
- UNDONE: No test drives `gate --land` into a landing gate record it didn't write (`factory.py`'s `_unvouched_refusal()` on `land_gate_path`); only the verdict's stop on one is pinned. → seed: Test that gate --land refuses an unvouched landing gate record
- UNDONE: `test_windows.py`'s encoding and `shell=` scans read `subprocess.run` calls alone, never `Popen`; both `Popen` calls keep the rules today. → seed: Windows scans cover Popen calls too
- UNDONE: The steps a train takes (`land`, `gate --land`, `land-verdicts`, `land --close`) still ask git the same questions within one call; a memo per step is a design question the spec ruled out here ("no step of the landing opens one"). → seed: Weigh a git memo for each landing step
