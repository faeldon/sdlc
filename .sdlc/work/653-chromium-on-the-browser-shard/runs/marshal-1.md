I'm ruling CONTINUE, so the train bisects. The fault is almost certainly 652, but I can't give the evidence a FAULT ruling needs.

**Why it's red:** the tip fails one test, `test_the_factory_build_and_land_skills_stay_under_their_budgets`. The build skill's `SKILL.md` is now 31,716 bytes and its limit is 31,700, so it's 16 bytes over. Of the three changes in the train, only 652 edits `plugins/factory/skills/build/SKILL.md`. 654 touches `factory.py` and two test files, and 653 touches the CI and browser-shard files.

**Why I'm not naming 652:** a FAULT ruling needs either a red gate in 652's own folder or an output line naming a path only 652 edits. Neither is there:
- 652's only gate, `round-1.gate.md`, passed. My guess is that the base branch grew that file or tightened its limit since that gate ran, which would also explain why 652 passed then.
- The red output says "sdlc-factory:build's SKILL.md", not the file's path. The one path it does name, `tests/test_skills.py`, isn't edited by any change in the train.

Any line I could quote would be refused, and the train would bisect anyway. The bisect should land on 652, the only change that edits the file, and its patch round only needs to trim those 16 bytes (or move some text to a side file).

No change has become ready since the train began, so there's nothing to add.

RULING: CONTINUE
WHY: The red is the build SKILL.md budget, 31716 bytes against a 31700 limit, and only 652 edits that file. But 652's own gate passed, and no red line names a path only 652 edits, so the bisect has to find it.
