Change 264 is built and left uncommitted on its branch, with `plan.md` written first. A reply that still won't read after its role's one mend now names `reask` (ask that agent once more, in a fresh paid session, behind the person's yes), then `hand` (ship it by hand). It never names `rerun`. This round changes no code. Two of last round's cited commands had run in the same shell call as an edit, so their record didn't match what I cited. I ran both again on their own, and the other cited test commands too; all passed. My one full gate run (`factory.py check 264`) waited behind another gate's slot and was stopped at its background time limit, so the script's own gate on this build is still to run.

## Slices built
1. **The rule (R1–R4, R7).** `loop_state()` and `land_verdict()` now pick their way in this order:
   - `mend` while any role with a reply problem still has its mend;
   - then `reask`, naming those roles in a new `reask` list;
   - then `hand`.

   Any other cause still gives `rerun`, and `ship` and `parked` are unchanged. A reask is recorded in `runs/mended` as `<role> <round> reask`, and the new `reasked()` and `land_reasked()` read only those lines. The old readers already skip them.
2. **The command (R5, R6).** `agent --task reask --role <role>` runs a fresh session, never `--resume`, and never adds it to the role's `.sessions` file. It:
   - writes over the same file the mend writes;
   - records its step as a `mend`, and puts the record back if the session fails;
   - tags its cost `rerun`, writes the evidence record, and appends its `reask` line.

   It refuses before anything is written when there's no `--role`, when `verdicts` doesn't name that role, when the role was already asked afresh this round, or under autopilot. The builder's text is in a new `prompts/reask.md`.
3. **The landing and the train (R8, R9).** `land-reask` works the same way for a landing round, which keeps its own count. After it, the round stops with a problem naming `/sdlc:ship NNN`. The train loop stops at `reask` rather than ejecting the change, and runs nothing: the stop names each role, says it is a paid run, and gives the `land-reask` command for each.
4. **What the person sees (R10–R12).** `WAYS`, `WAYS_WHY` and both copies of `STOPPED_RE` now include `reask` and `hand`. In `sdlc.py`, `FACTORY_STOP_NEEDS` gains "rerun to ask an agent afresh" and "ship it by hand", and a reask in progress shows as mending. `start --for build` adds `reask` (its round and roles) to its output, question and preview only when the run's stop calls for one.
5. **Skills and docs (R13–R15).**
   - The build skill runs each reask after the yes and before step 2, and its stop section names `reask` and `hand`.
   - The land skill's *Resuming* asks a three-answer dialog: ask afresh, leave it out, or stop the train.
   - The factory README and AGENTS.md now cover the new allowance, and autopilot's list says it "reasks an agent" never.

## Tests
- **New:** `test_a_spent_mend_names_reask_not_rerun` and `test_a_spent_reask_names_hand` (each run over builder, behaviour, code reviewer, approver and arbiter), `test_a_mixed_stop_mends_first_then_reasks`, `test_a_spent_mend_beside_another_cause_stays_rerun`, `test_mend_and_reask_lines_are_counted_apart`, `test_a_reask_runs_a_fresh_session_and_writes_over_the_reply`, `test_a_reask_is_refused_out_of_turn`, `test_start_names_a_reask_in_its_question`, `test_a_landing_round_reasks_once_then_stops`, `test_a_train_stops_at_a_reask_and_never_ejects_for_it`, `test_stop_text_writes_every_way`, `test_a_card_being_reasked_is_building_and_a_hand_stop_needs_you`, `test_only_build_and_land_name_a_reask`, `test_the_readme_names_every_way`.
- **Red first:** the slice 1, 3, 4 and 5 tests each failed for the expected reason before their code was written. I wrote the slice 2 tests after the code, so I broke the code on purpose: both failed, and I restored it.
- **Updated:**
  - the old `rerun` assertions for a spent mend now say `reask`;
  - the ways tables and the train's pinned stop list now include the new ways;
  - the train test driver handles a `reask` step;
  - the landing test that expected an eject right after the mend now expects a reask first;
  - two board fixture stop records are regenerated, because I reworded the `mend` sentence.
- **Runs:**
  - the reask and mend tests in `test_factory_agent.py`: 28 passed;
  - the board tests: 367 passed, 29 skipped;
  - the train tests by name: 4 passed;
  - the Windows encoding and R5 tests: 85 passed;
  - the landing tests by name: 6 passed;
  - the portable suite: 1269 passed, 30 skipped;
  - ruff check and the format check are clean.
- **Not cited below:**
  - The loop, decisions, sdlc, modules, skills and docs files ran together before my last fixes: 1524 passed, with the one board fixture failure since fixed. I didn't rerun those other files after the fix.
  - `claude plugin validate --strict` passed, but I ran it piped, so it isn't cited.
  - An earlier run of the land, train, park and agent files had one failure, the pinned train stop list, since fixed and rerun by name.

## What changed in plan.md
- The land skill gets no new `agent` rule. Its rules are pinned to the four commands it runs itself, and its other paid runs (`accept`, `cases`) run behind the harness's own prompt, so `land-reask` is written inline and runs the same way.
- `start`'s new helpers are listed, and the test file list is corrected.

## Left in notes.md
- `- [ ]` An approver's reask gets the `approve` prompt as it reads at the stop, which doesn't say the run had used up its rounds.
- `- [ ]` A reviewer's reask gets only the main `review` prompt, not the parts its first reply had about what was reworked.

No decisions raised.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart or reask or mended or verifier or disagreeing or start_names"
$ uv run --group dev pytest -q tests/test_board.py -n 4
$ uv run --group dev pytest -q tests/test_train.py -k "only_its_named_commands or reask or every_step_a_reading or unreadable_after_its_mend"
$ uv run --group dev pytest -q tests/test_windows.py tests/test_factory_agent.py -k "encoding or reask_runs"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -m portable -n 4
$ uv run --group dev pytest -q tests/test_land.py -k "reasks_once or mend_is_once or mend_writes_into or missing_an_exit or disagrees_is_mended or names_its_mend"

The gate's one failure is fixed: `tests/test_prompts.py` now passes (80 tests), with ruff and the format check clean. I haven't rerun the whole suite; the gate runs it again on this build.

**The failure:** `test_every_prompt_part_is_rendered` (1 failed, 4594 passed). It requires every prompt part to be sent by at least one recorded golden prompt, and the `builder` part of the new `prompts/reask.md` had none.

**The fix, all in `tests/` (no plugin code changed):**
- `tests/test_prompts.py` gains three cases:
  - `reask-builder`: the builder's reask part plus the evidence it owes;
  - `reask-verdict`: a code reviewer whose verdict lines disagree;
  - `land-reask-evidence`: a landing behaviour check missing its evidence.
- `PROSE` gains a sentence from the new file, so prompt text left in `factory.py` would be caught.
- The three recorded copies are new files under `tests/prompts/`. I read each before keeping it; each says what the role is asked and nothing extra.

**Red first:** the three new cases failed with no recorded copy, and the check that every case has a copy failed. The part-coverage test passed once the cases rendered the part.

No change to `plan.md` or `notes.md`, and no decisions raised.

## Evidence

$ uv run --group dev pytest -q tests/test_prompts.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
