DECISION: ESCALATE

**Why**: Both skills now read `--retire <id> <reason> [why]` ahead of a bare id. The three reviewers all passed it, and each requirement is covered by the skill text and `test_retire_is_a_flag_in_both_skills`. No Critical or High finding is open, and the single WAIT, the approval question and the `Retire <id>` commit are unchanged. The one thing stopping a READY is D2, which concerns scope and so is the person's call.

**Open items**
- NIT (code reviewer): `tests/test_skills.py:353`, `RETIRE_WORDS` pins only the first half of the shared description wording, so the tails can drift apart between the skills.
- NIT (docs reviewer): `docs/REFERENCE.md:565`, the new sentence would be easier to find as a short paragraph of its own.

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome says "A bare id still edits (or retags)", and its Constraints keep the existing paths. The diff leaves the bare-id edit-or-retire question as it was, and README, FEATURES and REFERENCE say the same. Nothing asked for retire to be removed from a bare id.
- ESCALATED: D2: Adding or leaving out `--retag` on `/sdlc:bug` is a question of scope, which only the person can decide. The build left it out, as the intent's Outcome and Affected sections name only `--retire`.
  - OPTION: leave it out (the default) — matches the intent's Outcome, and retagging stays on the bare-id path.
  - OPTION: add `--retag` now — every action besides filing gets a flag, but it widens the change past the intent.
  - WHY: the intent raises this only as an open question and its Outcome names only `--retire`.

**Every other reason you escalate for**
- None beyond D2.

**For the person at ship**
- Look first at `skills/idea/SKILL.md` and `skills/bug/SKILL.md`: the "what the argument is" order and the Step 2 `--retire` bullets.
- Then look at `test_retire_is_a_flag_in_both_skills` and the doc lines in README, FEATURES and REFERENCE.
- The gate's attempt 1 failed in `test_autopilot_run_lands_a_seed_through_real_subprocesses` (`tests/test_train.py`), a file this change didn't touch. The reviewers read it as timing on a loaded machine. Attempt 2 passed.
- No published interface is touched. `sdlc.py` is unchanged and there is no new `Bash` rule.

- IMPACT: minor — someone holding the previous release can newly retire an entry with `--retire <id> <reason>`. A bare id still works as before.

**Undone items**: `notes.md` doesn't exist for this change, so there are none.
