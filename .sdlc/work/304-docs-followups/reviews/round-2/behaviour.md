I'm checking the two reworked agent prompts against the land skill, and the checks are done; my review follows.

VERDICT: PASS

## Notes

**Kept changes from round 1: all made**
- **`arbiter.md`:** it no longer says the landing reviews the diff again. It says a dropped change gets no second review at `/sdlc-factory:land`, and only a change shipped by hand is reviewed again. That matches the land skill's "The factory's review rounds stand in for ship's review".
- **`approver.md`:** "its own review" now belongs to `/sdlc:ship` only. For `/sdlc-factory:land` it says a person is asked when the batch carries a risk signal, and otherwise it lands on its own. That matches the land skill, where a clear batch approves itself and an ESCALATE is a signal.

**What else held**
- **Rewrap:** `docs/REFERENCE.md`, the factory README and the build skill have the same words as `HEAD`, ignoring `>` quote markers.
- **Agent prompts:** all nine name `/sdlc-factory:land`, and none holds the old or the two rejected phrases. The lines over 100 characters in `builder.md` and `reviewer-ux.md` look like example lines, and the intent's line-length rule doesn't cover the agent files.
- **Tests:** the own-script list test and the two build-skill question tests pass.
- **Gate:** the round 2 gate record shows `./check.sh` passing.
- **End-to-end path:** the intent names none, since this changes only docs, prompts and tests. I used the comparisons and named tests above.

**Checks in `checks.md` (read, not run)**
- **"The three docs' prose stays within 100 columns":** I expect it to pass. The rework didn't touch those three files, and round 1 found every longer line in a place the check skips.
- **"The factory's agents name the landing…":** I expect it to pass. Each of the nine files names `/sdlc-factory:land` and none matches a rejected phrase. The pattern was narrowed to "and `/sdlc:ship` shows it", so the approver's new hand-ship clause, which follows a semicolon, doesn't trip it.

## Evidence

$ python3 -I <tmp>/tmp.YqnYUW8Ucn/v.py
$ grep -nE "review rounds stand in|the WAIT approves itself|an ESCALATE" plugins/factory/skills/land/SKILL.md
$ cd <path-to-clone>/.claude/worktrees/304-docs-followups; uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
