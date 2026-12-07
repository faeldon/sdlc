VERDICT: PASS

## Notes

The reworked hold path does what the spec says when run with the real scripts in a scratch repo.

- **Kept change from last round:** it is made, so I don't raise it again. AGENTS.md now says "Eight", names the `start --for build` write on an approving hold that doesn't start, and says "outside the eight above".
- **A same-code change opened while the question was up (291):**
  - The record said `SEEN: 289` alone.
  - After 288 closed, `hold --wait` gave `starts: false`, naming 291 as a new wait the yes didn't weigh.
  - `hold --release` refused for the same reason.
  - `start` then spent the yes (`released.voided`) and asked a new question that offered a hold on 291.
- **Mixed wait with no newcomer:**
  - The change held on 292, with 289 still overlapping as one the train absorbs.
  - After 292 closed, `hold --wait` and `start` gave `starts: true`.
  - `hold --release` spent the yes, and the next `start` gave `released: null`.
- **`status`:** while waiting, it read `waits on 288 to land, then builds on its approved run`.
- **Closes in the scratch repo:** these were empty `Close <change>` commits, not a real ship and close. I ran no real train, so the landing's report rests on its named tests.
- **Not run:** I started no agent session. The build skill's background wait and builder start are the person's paid check in the spec's Verification section.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** `build/round-4.gate.md` reads PASS, and I didn't rerun it. The 68 named hold tests passed.

## Evidence

$ S=$(mktemp -d) && cp <tmp>/tmp.PyfRDKS2sJ/e2e.py $S/e2e.py && python3 -I $S/e2e.py $S "$PWD"
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or mixed_wait or seen_names or past_where_it_stands or released_holds or holds_it_released or docs_name_the_approving or held_step_names or starts_a_released or waits_out_a_hold or held_record or stop_that_asks or land_skill_reports"
