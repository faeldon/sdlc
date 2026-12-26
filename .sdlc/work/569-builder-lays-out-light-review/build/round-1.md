# Build report: 569-builder-lays-out-light-review, round 1

The build is in place and uncommitted. The full `check` ran green after the last edit: the remote gate passed and `claude plugin validate --strict` passed on both plugins. This time I ran it on its own, without a pipe, after the format and lint checks and the acceptance run. Nothing has been edited since.

## Slices built

1. **R1, the parser.** `run_records.py` gains `skipped_reviews()` and `read_panel()`. They read `- SKIP REVIEW: <reviewer>: <why>` lines outside fences. A line with no reason, an unknown reviewer, no separator, or a reviewer named twice is refused with the line quoted.
2. **R2, the record.** `record_panel()` in `factory.py` is called by `cmd_agent` for the `build` task alone. It vouches `build/round-N.panel.md` and then writes it. A rework writes none.
3. **R3–R9, the panel.** `panel_reading()` and `_apply_panel()` sit in `_rounds_at_depth`, and only at light depth.
   - The floor and the skippable list come from the base branch (`base_config()`, `skippable_reviewers()`).
   - A record that is missing, unvouched or unreadable runs the panel whole.
   - Skips of floor reviewers, joining reviewers or reviewers not in the light panel are refused.
   - The restart round reads the newest round's record.
   - `depth()` still judges against the panel as it stood before any skip.
   - An answered round, the docs round and the landing's verdict all ask only the reviewers left (`landing.unskipped`).
4. **R10, step.md.** `step_text` writes `SKIPPED: role: why` lines, and a mend keeps them.
5. **R11, the board.** The review step reads `reviews k/n, builder skipped a, b`, with each reason in its title (`board.py`, `board.html`).
6. **R12, the landing.** `land_parts`/`land_blocks` show `Review: the builder skipped …`, read from step.md by `skipped_reviewers()`.
7. **R13, the question.** `skips_clause()` adds ", less any of X its builder's first report skips with a reason". It appears in the run's question, its preview and the digest (`light.skippable`).
8. **R14, the prompt.** A new `## skip` part in `prompts/build.md` (`skip_part()`). It goes only on a first, restart or upgraded build, only with no sensitive list on the base branch, and only when something is skippable.
9. **R15, the retro.** `window.by_panel` splits escapes by the introducing change's panel: chosen, light, full, by hand or unrecorded.
10. **R16, the docs.** The prose was added to builder.md, the factory README, REFERENCE.md and the build SKILL.md, and is proved by `checks.md`.

## Each requirement's broken run

Each break was made with Edit, its test went red on its assertion, and it was restored with Edit and run green again.

- **R1:** I read every line instead of the unfenced ones, and the fenced-example test went red. I then removed the twice check, and the twice test went red.
- **R2:** I let a rework write the record, and the rework test went red. I then skipped the vouch, and the vouched-record test went red.
- **R3:** I set the skipped set to empty, and the narrowing test went red.
- **R4:** I let floor reviewers be skipped, and both refusal tests went red.
- **R5:** I removed the vouched check, then the unread check. Each one's whole-panel test went red.
- **R6:** I applied the panel at full depth, and the full-depth test went red.
- **R7:** I made it always read round 1, and the restart test went red.
- **R8:** I made `depth()` judge the light reviewers minus `behaviour`, and the depth test went red.
- **R9:** I made three breaks, each turning its own test red:
  - the answered round no longer narrowed by `unskipped`;
  - the landing used `run["reviewers"]` instead;
  - the docs round was given `["docs","behaviour"]`.
- **R10:** I made the mend's panel empty, and the mend test went red.
- **R11:** I set the board's skipped value to `None`, and the label test went red.
- **R12:** I set `land_blocks`' skipped value to `None`, and the unit test went red. I then made `skipped_reviewers()` return `[]`, and the integration test went red.
- **R13:** I inverted `skips_clause`, and the question tests went red. I then dropped `skippable` from `light_fields`, and the digest test failed with a KeyError.
- **R14:** I inverted `skip_part`, and the `_first_prompt` test went red.
- **R15:** I made `_panel` always return `"light"`, and the by-panel test went red.
- **R16:** this is proved by the six `checks.md` sections, which all pass under `sdlc.py accept 569`.

## Tests run

- `tests/test_run_records.py`, `test_factory_depth.py`, `test_prompts.py` and `test_bugs.py`: 318 passed.
- 13 named tests across agent, board, land, retro, skills, modules and train: 13 passed.
- `ruff check .`: all checks passed.
- `ruff format --check .`: 487 files already formatted.
- `sdlc.py accept 569`: all six checks passed.
- The first full gate had 10 failures:
  - the SKILL budget;
  - `unskipped`, which belonged in landing.py;
  - a stand-in run with no panel;
  - the `by_panel` pins in test_bugs;
  - the train's git-call bound.

  All ten are fixed, and the final `check` passed.

## What changed in plan.md, and what is in notes.md

**plan.md** now names `base_config`, `skips_clause`, `skip_part`, landing's `unskipped` and `skipped_reviewers`, the REFERENCE.md edits and the `build-skip` prompt case. Its *Deviations from the spec* section records the defaults below.

**notes.md** has one unticked line: retro reads `pipeline_counts()` twice, and could read it once.

## Doc lists

The new `window.by_panel` key, the `SKIPPED:` line, the panel record file and the board label are each restated where the docs list them:
- `docs/REFERENCE.md`: lines 1542, 2293 and 2294;
- `plugins/factory/README.md`: lines 793, 1181 and 1323.

## Decisions

- DECISION: [default: spec] R15's `skipped` count is read from step.md's `SKIPPED:` lines, and only when a panel record exists. Going ahead unless told otherwise.
  - OPTION: step.md — what the run actually stood on; no second parse of the panel record
  - OPTION: the panel record — closer to what the builder wrote; counts refused skips too
  - WHY: an escape is about the panel that reviewed, not the one asked for
- DECISION: [default: spec] R4 also refuses a skip of a reviewer not in the light panel, as `not in the light panel`. Going ahead unless told otherwise.
  - OPTION: refuse it — the skip is shown as refused, and nothing is silently dropped
  - OPTION: ignore it — quieter; a mistyped skip passes unseen
  - WHY: the spec's refusals name a reason for every skip that doesn't stand
- DECISION: [default: spec] R1 reads a `- SKIP REVIEW: none` or `n/a` line as no line, and a line with no `:` separator as unreadable, so the panel runs whole. Going ahead unless told otherwise.
  - OPTION: as built — a builder that says "none" isn't punished; a garbled line fails safe
  - OPTION: every odd line unreadable — stricter; a plain "none" would mark the round unread
  - WHY: an unreadable record already runs the panel whole, so the safe side is kept
- DECISION: [default: spec] With `[review] sensitive` set, the build preview's light line also names the skippable reviewers. Going ahead unless told otherwise.
  - OPTION: name them — the yes sees everything it approves
  - OPTION: question only — a shorter preview
  - WHY: the preview is the approving text
- DECISION: [default: spec] The landing's `Review:` line reads step.md rather than working out the panel again. Going ahead unless told otherwise.
  - OPTION: step.md — keeps the train within its git-call bound (515); the step record is vouched with the verdicts
  - OPTION: work it out again — independent of step.md; went over the bound (527)
  - WHY: `TRAIN_GIT_BOUND` failed on the recomputation
- DECISION: [default: scope] I shortened the build SKILL.md's intro so the new clause fits its 31,500-byte budget. It is now 31,499 bytes. Going ahead unless told otherwise.
  - OPTION: shorten — the budget holds; the meaning is unchanged
  - OPTION: raise the budget — leaves the prose as it was; loosens a pinned limit
  - WHY: the budget is a pinned limit this change has no reason to move

- PERSON: on the next light run whose builder skips a reviewer, check that the board's review step reads `reviews k/n, builder skipped …` with the reasons on hover, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_run_records.py tests/test_factory_depth.py tests/test_prompts.py tests/test_bugs.py
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched tests/test_factory_agent.py::test_a_rework_s_skip_lines_write_no_panel_record tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped tests/test_board.py::test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading tests/test_board.py::test_the_step_record_is_a_pinned_copy tests/test_land.py::test_the_shown_text_names_the_reviewers_the_builder_skipped tests/test_land.py::test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review tests/test_retro.py::test_escapes_are_split_by_the_introducing_change_s_review_panel tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" tests/test_train.py::test_the_step_memos_change_no_step
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 569
$ git grep -n "by_panel" -- docs README.md plugins/factory/README.md
$ git grep -n "SKIPPED:\|round-<N>.panel.md\|builder skipped" -- docs README.md plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
```
