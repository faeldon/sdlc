VERDICT: PASS

Both changes kept from round 1 were made, and the tests for the refusal pass. I have no `checks.md` to read: the change folder holds only `intent.md`, `build`, `reviews` and `runs`.

## Notes
- **`docs/REFERENCE.md`, about line 645:** the new sentence sits right after the agent's-session clause. It says `train --begin --by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads. It also says nothing moves and that part of the batch still begins, as `leave one out` leaves.
  - The following line, "It never falls back to proposing: …", still runs past the file's wrap width. The kept change didn't cover that line, so I'm not raising it.
- **`plugins/factory/README.md`, about lines 47–52:** "The difference is only a way to read the terms: the yes approves them whole." now follows the agent-sessions sentence again. The new refusal sentence comes after it and wraps at the file's width.
- **Gate record:** `build/round-*.gate.md` shows the gate passed with `./check.sh --round --remote`. I did not run the gate again.

## Evidence
- **Diff:** I read the diff of `docs/REFERENCE.md` and `plugins/factory/README.md` against the pre-change commit. Both kept changes are there, and the `signals=` rewrite text in REFERENCE.md from round 1 is unchanged.
- **Tests:** I ran `tests/test_train.py` with `-k "asked or covered or question or record"` (16 passed in 10.32s). The two tests this change added for the end-to-end path were in that set:
  - `test_begin_by_person_refuses_a_change_its_question_didnt_cover`
  - `test_begin_by_person_takes_part_of_its_questions_batch`

  Together they show that `train --begin --by person` refuses a change the last question didn't cover, and that a subset of the batch still begins.
- **Not run:** I didn't run a live `train --begin` against a real landing question, so the refusal's output is checked only through these tests.
