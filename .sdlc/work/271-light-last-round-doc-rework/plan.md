---
id: 271
slug: light-last-round-doc-rework
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 271 — A light run's last round can rework a doc-only kept change · plan

> Written by the builder after reading `run_state.py`'s `loop_state()`, `factory.py`'s `depth()`,
> `_rounds_at_depth()`, `answer_round()`, `reviewed_docs()`, `reworked()`, `build_question()`,
> `build_preview()`, `PROMPT_PARTS` and `agent`'s rework task, and the depth tests.

## Files to change

- `plugins/factory/scripts/factory.py`
  - `docs_round()` (new), beside `answer_round()`: round `n`'s reading as the docs round, or None.
    `n` is always `first + [light] rounds`, so a run gets one at most (R5). It reuses
    `reviewed_docs()`, `_change_path()`, `reworked()` and `build_round()`, and
    `run_state.early_stop()` (a named `run_state` entry, so the module line allows the call) for
    the stuck and untestable checks.
  - `depth()`: two keyword arguments. `excused` leaves that round out of `beyond` (R6). `strayed`
    makes the run full, with its own `why`, when the docs round's build left the docs before any
    reviewer replied (R7).
  - `_rounds_at_depth()`: works out `first`, `docs` and `listed` first. It reads the depth with the
    docs round excused and judges `complete` as today, then asks `docs_round()`. If the reading
    fails while that round is built or reviewed, it reads the depth again without the excuse
    (`strayed` when it was due) and judges `complete` again. The reading goes into
    `run["docs_round"]`, and a taken docs round is complete once `docs` has replied (R6).
  - `build_question()` and `build_preview()`: the docs-round clause, only with a sensitive list
    and `[light] rounds < rounds` (R11). `build_preview()` gains a `sensitive` argument;
    `cmd_start()` passes it.
  - `PROMPT_PARTS["rework"]`: a `docs` part, placeholder `paths` (R9). `agent`'s rework task sends
    it when `state["docs_round"]`.
- `plugins/factory/scripts/run_state.py`: `loop_state()`. The docs round being due keeps
  `exhausted` False and takes the `rework` branch. `limit` gets +1 while the docs round is due or
  taken. `expected` at review reads the reading. A new `docs_round` output field is set, and
  `handed` is `[]` on that rework and on the docs round's review (R1, R5, R6, R9, R10).
- `plugins/factory/prompts/rework.md`: the new `## docs` part.
- `plugins/factory/skills/build/SKILL.md`: the question template's light parenthesis (R11).
- `plugins/factory/README.md`: the *Depth follows risk* bullet (R13).
- `tests/test_factory_depth.py`: the new tests named in the spec. The question and preview
  assertions are updated: `test_the_build_question_names_the_base_branch_s_gate_and_light_depth`
  and `test_start_build_previews_the_run`. The spec doesn't name the second, but its `Rounds:`
  line gains the clause at the defaults.
- `tests/test_skills.py`: `test_the_build_verifies_before_rework_and_states_its_depths`'s
  template string (R11).
- `tests/test_prompts.py` and `tests/prompts/rework-docs.txt` (new): a golden case for the new
  `docs` part, since `test_every_prompt_part_is_rendered` needs every declared part sent by some
  case, and a `PROSE` line so the sentence never drifts back into the script.
- Found while building: `test_the_build_question_carries_on_an_upgraded_run` gains the clause
  too. An upgrade starts a new run, which can take its own docs round (R5), so the clause belongs
  in its question.
- How it was built: `_rounds_at_depth()`'s reviewer and `complete` judging moved into a helper,
  `_judge_rounds()`, so it can run again when the depth is read again. `run_state.py` gained
  `_docs_at()`, the reading when a given round is the docs round. `factory.py` gained
  `DOCS_ROUND_CLAUSE` and `_docs_round_can()`, shared by the question and the preview.

## Work order

1. **The docs round is offered and reviewed light.** Write `docs_round()`, the `depth()`
   arguments, `_rounds_at_depth()` and `loop_state()`. Tests: R1, R2 (both cases), R3, R4, R5, R6,
   R7, R8 and R10, all driven through `cmd_verdicts` on a scratch repo with snapshots.
2. **The builder is told.** Add the `docs` part of `rework.md`, its `PROMPT_PARTS` entry and the
   `agent` rework task. Test: R9.
3. **The question names it.** Update `build_question()`, `build_preview()`, the skill template
   and the two updated tests, and add the omission test. Tests: R11.
4. **The bound and the docs.** Add the `max_runs` arithmetic test (R12) and the README bullet
   (R13).

## Tests

All in `tests/test_factory_depth.py` unless noted:

- R1: `test_a_light_run_whose_last_round_keeps_only_a_doc_edit_gets_one_more_round`.
- R2: `test_a_light_run_whose_last_round_keeps_a_code_edit_exhausts`, parametrised with a
  doc-plus-code case.
- R3: `test_a_full_run_s_last_round_never_gets_a_docs_round`.
- R4: `test_no_docs_round_when_light_rounds_equal_full_rounds`.
- R5: `test_the_docs_round_s_own_kept_change_exhausts`.
- R6: `test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone`.
- R7: `test_a_docs_round_that_strays_from_the_docs_turns_the_run_full`, covering a stray delta
  and a missing snapshot.
- R8: `test_the_docs_round_is_gated`.
- R9: `test_the_docs_round_rework_prompt_names_only_doc_paths`.
- R10: `test_the_docs_round_raises_the_limit_by_one`.
- R11: the two updated assertions, `test_start_build_previews_the_run`, and
  `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full`.
- R12: `test_a_light_run_with_its_docs_round_stays_within_max_runs`.
- R13: `test_readme_names_the_docs_round`.

## Rollback

`git revert` undoes everything. The change writes no new record and no state file, and the docs
round is read from the files a run already leaves. A run that is part-way through its docs round
when the change is reverted reads that round as beyond `[light]`, so it turns full and gets the
full review. Nothing else needs undoing.
