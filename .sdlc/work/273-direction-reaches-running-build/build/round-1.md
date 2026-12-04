# 273: build report, round 1

I built all 13 requirements; nothing is committed and HEAD hasn't moved. The 17 test files the change reaches pass: 1696 passed, 29 skipped. The full suite was not run: my `factory.py check 273` hit the 10-minute background limit and was stopped before it printed anything. The script's own gate is the first whole-suite run.

## Slices built (in `plan.md`'s order)

1. **The ledger (R1, R5).**
   - `read_directions()` reads `- [x] R<n> (person, direction): …` lines. `read_ledger()` never returns them, and `decisions` files nothing for them.
   - `reraise_of()` matches a raise to a line the person or autopilot decided. It must be the same raiser role in any round and the same kind, with either the line's words or the same 2+ options and why.
   - `decisions` files a match as nothing and names it in a new `reraised` list. The raise that created the line never counts as a re-raise of itself.
2. **Delivery (R2, R3, R7).**
   - Every builder prompt in the build loop (build, rework, fix, decided, direct, builder mend) gets a new `common.direction` part before `check_line()`, listing the directions not yet sent to the current session.
   - After the reply is filed, `agent` writes the vouched `build/round-<N>.directed.md` record; it is now in `RECORD_GLOBS`.
   - A session counts from the restart's round, else round 1; an upgrade continues the same count. A missing or unvouched record means the words are sent again.
   - The `decided` prompt now says every other ticked line is settled.
3. **The step (R4, R6).**
   - `direct` is added to `STEPS`, `TASKS`, `TASK_ROLE`, `TASK_STEP`, `RESUMES` and `ROUND_PURPOSE`. Its reply goes where a `decided` reply goes.
   - `loop_state` names `direct` in two places: while the newest build has no review started, ahead of `parked`, `gate` or a first `review` (never ahead of `fix`, whose own prompt carries the words), and ahead of `approve`.
   - For R6, `_reanswered()` collects decided lines the builder raised again in the newest unreviewed round, if that round's record doesn't name them yet. Each is sent as a `decided.again` part.
4. **The readers (R8).** The review, arbitrate and approve prompts each get a `directed` part. It lists only directions a vouched record shows were sent, up to that round (all of them for the approver).
5. **Autopilot and board (R11, R12).** `autopilot.py` is unchanged; its existing "can't take the step" hold covers `direct`. The board places `direct` at the rework position, labelled `directed`.
6. **The docs (R9, R10, R13).**
   - `builder.md` and the `direction` part both say: a direction that contradicts a numbered requirement becomes a blocking decision with `follow R<k> over R<n>` as its first option, never an edit to `spec.md`.
   - The build skill has a `direct` bullet and a new section, *Words for a running change*.
   - README, AGENTS.md and the `run_state.py` docstring are updated, and `checks.md` holds R13's check.

## Tests added

- **R1:** `test_a_direction_line_is_read_and_never_a_ledger_entry`
- **R2:** `test_a_direction_written_mid_run_is_in_the_next_builder_prompt`, `test_a_restarts_fresh_builder_is_told_every_direction`
- **R3:** `test_a_delivered_direction_is_recorded_and_vouched`, `test_an_unvouched_directed_record_delivers_nothing`
- **R4:** `test_verdicts_names_direct_for_an_undelivered_direction`, plus the `direct` row that `test_every_step_has_a_row_and_a_bound` requires
- **R5:** `test_an_answered_decision_raised_again_is_not_filed`, `test_a_reraise_matches_only_its_own_raiser`
- **R6:** `test_a_blocking_reraise_resumes_the_builder_with_the_answer`
- **R7:** `test_the_decided_prompt_says_every_answer_stands`
- **R8:** `test_reviewers_arbiter_and_approver_are_told_the_directions`
- **R9, R10:** `test_the_direction_part_says_a_departure_is_a_blocking_decision`, `test_the_build_skill_writes_directions_as_the_persons_line`
- **R11:** `test_autopilot_holds_a_change_at_direct`
- **R12:** `test_a_direct_step_sits_at_rework`

All failed before their code existed, each for the reason I expected, with two exceptions:
- **The R11 autopilot test passed at once.** That is what R11 expects, since `autopilot.py` was not to change.
- **I never saw the R9/R10 docs tests fail,** because I wrote them after the text they check.

Two failures came up along the way and are fixed:
- The module-boundary test failed until R8's prompts in `factory.py` also called `directed_ids()` and `read_directions()`.
- One AGENTS.md line ran past 100 columns; I rewrapped it.

## Departures and notes

- **`plan.md`:** the build skill needed no new `Bash(...)` rule, because its existing `factory.py agent *` rule already covers `--task direct`.
- **No gate configured:** `direct` also comes before a review that hasn't started yet. I read R4's "a build no review has started on" as covering this case.
- **`notes.md`** has two open items: re-raises are matched by words or options only, never by meaning; and the `again` part lives in `decided.md`, which means an extra prompt-file check runs.

- UNTESTABLE: none
- PERSON: the spec's Verification item: a paid factory run in a host where you give a direction mid-review, then check the rework prompt, the directed record, and that `decide` never asks an answered question again, the maintainer

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_autopilot.py tests/test_board.py tests/test_evidence_headings.py tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_feature_map.py tests/test_modules.py tests/test_records_ledger.py tests/test_skills.py
$ uv run --group dev pytest -q tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ grep -q '(person, direction)' plugins/factory/README.md && grep -q '| `direct` |' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md`), and the clock only for a park' AGENTS.md && grep -q 'vouched directed records (`build/round-<N>.directed.md`' plugins/factory/scripts/run_state.py

# 273: fix for round 1's red gate

The gate is fixed: it failed on three tests in `tests/test_prompts.py` (out of 4541 that passed), and that file now passes in full (80 tests). Lint and format are clean, and nothing is committed. I ran no full suite; the gate's next run is that check.

## What the gate showed and what I did

- **`test_every_prompt_matches_its_recorded_copy[decided-builder]` and `[decided-other]`.** R7 adds a sentence to the `decided` prompt on purpose ("Every other ticked line in decisions.md is settled: build on it, never raise it again."). I re-recorded the two saved prompt copies with `SDLC_RECORD_PROMPTS=1`, limited to those cases. The diff of each is only that sentence.
- **`test_every_prompt_part_is_rendered`.** The five new prompt parts had no saved-prompt test case. I added four:
  - `direct` covers `common.direction` (two directions) and `decided.again` (the `D1` answer).
  - `review-directed`, `arbitrate-directed` and `approve-directed` cover the three `directed` parts. In them a record marks R1 as sent and R2 as not yet sent, and each saved prompt names R1 only.

  I recorded their copies under `tests/prompts/` and read each one. They say what R2, R6 and R8 ask for.

Nothing changed in `plan.md` or `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_prompts.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
