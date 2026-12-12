VERDICT: PASS

## Notes

The end-to-end path does what the spec says. I ran the change's scripts on a scratch clone of the rebased HEAD, with `[retro]` removed and `archive.target` set to `none`.

- **Older retrospective (2026-12-11):** `follow_through.intents` is null, `missing` holds one line saying its intent titles weren't recorded, and the report says "intents unread".
- **Recording proposals:** `retro-commit` committed `I1`–`I4` under `## Proposed intents`, holding only the direction doc and the report. `status --json` listed all four under `direction.intents`, and none under goals.
- **Dropping an open id:** removing `I4` was refused with "carry it, or strike it with Done, Dropped or Revised". The same run also refused for the report already existing and for one retrospective a day.
- **Verdicts:**
  - An open change naming `I1` scored `done`, and still did after a scratch `Close` commit removed its folder.
  - A matching title alone stayed `carried`, with `same_title`.
  - A line struck Done scored `done`, one struck Dropped scored `dropped`, and a removed one scored `vanished`.
  - A change at `stage: dropped` naming `I4` scored `dropped`.
- **Report line:** it reads `intents 1 of 4`.
- **Tests and drift:** the named tests passed (7), and `drift` shows nothing under `breaking`, `refresh` or `report`. The whole suite's result is `build/land-1.gate.md`, a pass of `./check.sh`.

**checks.md:** the change has none, so there is nothing to predict.

**A spec wording slip, not a change to make:** the spec's Verification says `sdlc.py retro --json`, but `retro` has no `--json` flag and prints JSON by default. My first scratch script copied that and got "unrecognized arguments". I ran it without the flag after that.

**Not run:**
- I didn't run `/sdlc:retro`, `/sdlc:intent I<n>` or `run-cases`. They need a model session and a person's yes, and the spec leaves them to the person.
- The closed change in my scratch run was a hand-made `Close` commit, not one made by `sdlc.py close`.
- An earlier combined version of the scratch script overran the shell's timeout, was moved to the background and finished there. I reran it as the two foreground halves cited below.

D1 and D2 in `decisions.md` are settled, so I haven't raised them again.

## Evidence

$ bash <tmp>/tmp.u9eypK6G3b/part-a.sh

$ bash <tmp>/tmp.u9eypK6G3b/part-b.sh

$ uv run --group dev pytest -q -n 4 tests/test_skills.py::test_intent_skill_writes_proposed tests/test_skills.py::test_retro_skill_records_intent_titles tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count

$ uv run --quiet --script scripts/sdlc.py drift
