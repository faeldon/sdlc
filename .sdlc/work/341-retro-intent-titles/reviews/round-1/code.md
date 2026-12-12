VERDICT: PASS

I found code and a test for each of R1–R13, and nothing Critical or Required.

## Notes

- NIT: scripts/retro.py:664: nothing tests D2's branch, an open change at `stage: dropped` scoring `dropped` rather than `done`. `_open_change` in the follow-through tests only writes `stage: build`, so lines 664 and 667 could lose their stage filters and, as far as I can read the fixtures, those tests would still pass. Add a fixture with a `stage: dropped` change that names a proposal. {tests S med}
- NIT: scripts/sdlc.py:8694: only goals join indented continuation lines, so a hand-wrapped `- I<n>.` title is cut at its first line in `direction.intents` and in the `same_title` comparison. Join the lines for `intent` as well. {robustness S low}
- NIT: skills/intent/SKILL.md:72: the new proposed-intent paragraph was inserted before the existing "Note `docs.project.fields`…" sentences, so those notes about `config` now read as part of the `I<n>` case. Start them on their own paragraph. {docs S low}

**Done well:**
- A title match is only ever a `same_title` question and never changes a verdict.
- Intents are filtered out of `goals` and `uncited`, and a test compares the outputs with and without `I` lines.
- An old doc with no section (`null`, said once) is kept distinct from an empty section (`n: 0`), and both cases are tested.

**Checked:**
- **Gate:** the round-1 record is PASS under `./round-check.sh` (`Scope: round`). I did not run the gate or the whole suite.
- **Tests run:** `test_follow_through_scores_the_proposed_intents`, `test_an_older_retrospective_s_intents_are_unmeasured_once` (both cases) and `test_proposed_intents_leave_goals_and_milestones_alone`; 4 passed.
- **Read:** I searched the scripts for other readers of direction items and found none that would mistake an intent for a goal or milestone.
- **Decisions:** D1 and D2 are open defaults, and I have no objection to either.
