I'm putting 620 first and 615 last.

Neither change overlaps the other, neither depends on the other, and neither touches a sensitive path. That leaves size as the only tiebreak. 615 is the bigger change (+107 -88): it moves the land skill's loop into a side file and edits `tests/test_skills.py`. 620 is a small fix (+17 -5) to `factory.py` and the build skill's hint. Putting the larger change last means a fault in the smaller one shows up before the bigger one is stacked on it. There's one possible cross-effect: 615 edits the skill tests and 620 edits a skill, but the tip gate covers that in either order.

RULING: ORDER 620-factory-git-stderr-and-spike-hint, 615-land-skill-loop-steps-aside
WHY: no overlaps, dependencies or sensitive paths, so the smaller fix (620, +17 -5) goes first and the larger rework of the land skill and skill tests (615, +107 -88) goes last
