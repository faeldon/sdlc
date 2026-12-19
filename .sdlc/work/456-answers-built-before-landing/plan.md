---
id: 456
slug: answers-built-before-landing
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 456 — Answers are built before landing, and the landing never edits code · plan

> Written by the builder after reading the code: the files it changes, the order it builds them
> in, the test that proves each requirement, and what `git revert` wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`
  - `unbuilt_answers()`, `built_lines()`, `answered_ids()` and `PATCH_REPORT_RE` (new, R1, R2).
  - `cmd_ask()` reads `unbuilt_answers()` over the whole ledger (R3).
  - `_start_out()` gives the `patch` object (R9) and records Fable's `first` round (R26).
  - The patch round, all new:
    - `patch_state()`, `patch_ask_path()` and the record names (R10, R14);
    - `cmd_patch()` (R10);
    - `patch_review_due()` and `PATCH` defaults in `DEFAULTS` (R13);
    - `cmd_patch_verdicts()` and `PATCH_STEPS` (R14);
    - the `patch`, `patch-fix`, `patch-review` and `patch-mend` tasks in `TASKS`, `TASK_ROLE`, `TASK_PURPOSE`, `RESUMES`, `PROMPT_PARTS` and `TASK_PROMPTS`, served by `_patch_task()` beside `_land_task()` (R11);
    - `gate --patch` in `_gate_step()`, its `SDLC_CHANGED` the paths that differ from `BASE-TREE` (R12).
  - Refusals of every `patch*` step under autopilot (R23).
  - The land-fix task, `land-fix` in `HELP_ORDER`, `FIX_RE` and `FIX_MADE` go (R20).
  - Reuse:
    - `_vouch()`, `vouched()`, `_unvouched_refusal()` and `_agent_refusal()`;
    - `autopilot_running()`, `risk_paths()`, `_sensitive()`, `_base_command()` and `_base_factory()`;
    - `_run_check()` and `machine_slots()`;
    - `evidence_problems()`, `edit_problems()`, `session_edits()`, `opening()`, `VERDICT_RE` and `CHANGE_RE`;
    - `landing._status_entries()`, `_untracked_outside()` and `kept_at_landing()`.
- `plugins/factory/scripts/landing.py`
  - `land_signals()` gives `unbuilt`, and `SIGNAL_KINDS` drops `fixed` and `kept` (R7).
  - `land_unreviewed()` reads a done patch's snapshot (R17).
  - `_land_step()` amends a done patch into a put-back's landing commit, and the train's step 1 names `commit` for it (R18).
  - `land_verdict()`: a kept landing names the patch round, and a full review runs only for a resolution (R19).
  - Removed (R20): `cmd_land_fix()`, `_say_fixed()`, `_fix_made_path()`, `_fix_untracked_path()`, `_not_already_made()`, `_train_fix()`, the `--fix` half of `_stored_fixes()`, `FIX_DOCS`, `LANDING_FIXED`, `CARRIED_SAID`, `fix` in `TRAIN_STEPS` and `RUN_STEPS`, `train --begin --fix`, and the fix clauses of `land_question()`.
  - Kept for what's in flight (R21): `carried_fix()` stays as a reader. `_carry_fix()` stays as a writer for a stored unmade fix, whose train reading stops.
- `plugins/factory/scripts/evidence.py`: `REPLY_RE` takes `patch` too, so a patch report gets an evidence record.
- `plugins/factory/scripts/autopilot.py`: `RISK_WEIGHTS` swaps `fixed` and `kept` for `unbuilt`, and a retired key gets a warning (R7). No step names a patch (R23).
- `plugins/factory/prompts/patch.md` and `prompts/patch-review.md` are new (R11). `prompts/land-fix.md` goes (R20). `prompts/decided.md` gains the `BUILT` rule (R8).
- `plugins/factory/agents/builder.md`: `- BUILT: D<n>` is written for every answer a round builds (R8).
- `scripts/factory_records.py`: `unbuilt()`, `patch_reading()`, and copies of `BUILT_RE`, `DIRECTED_RE`, `ANSWERED_RE` and `PATCH_REPORT_RE`. `reading(folder, ledger=None)` gives `unbuilt` and `patch` (R4). `LAND_STEPS` drops `fix`, so `landing()` reads an old `STEP: fix` as not in flight (R21).
- `scripts/sdlc.py`: `needs_of()` adds `build answers …` and `patch round <k> stopped: …`, `column()` gives `building` while a patch runs (R5), and `status` passes the records ledger.
- `scripts/board.py` and `scripts/board.html`
  - The card's `unbuilt` row, its hover lines and its next step (R6).
  - `LAND_AT["fix"]` and `LAND_LABEL["fix"]` go, and so does `fix` in `LAND_OPEN` (R20).
- Skills (R24):
  - `skills/build/SKILL.md` gets the patch form of its WAIT and the step loop, with `Bash(...)` rules for `patch` and `patch-verdicts`;
  - `skills/decide/SKILL.md`'s `rebuild` names the build for both decisions;
  - `skills/land/SKILL.md` loses `land-fix`, and `yes, with a change` is impact only.
- Docs (R23, R24):
  - `plugins/factory/README.md` gets the patch table, keyed by `PATCH_STEPS`, and loses the landing fix;
  - `docs/REFERENCE.md` describes the patch round;
  - `AGENTS.md`'s autopilot sentence names the patch round.
- Tests
  - New: `tests/test_patch_round.py`.
  - Extended:
    - `tests/test_factory_decisions.py`, `test_modules.py`, `test_board.py`, `test_land.py` and `test_train.py`;
    - `test_autopilot.py`, `test_prompts.py`, `test_skills.py`, `test_retro.py` and `test_factory_agent.py`.
  - Every land-fix test is deleted or rewritten to the patch round.
- `.sdlc/work/456-answers-built-before-landing/checks.md` (new): the five sections the spec names.

## Work order

1. **Nits R25 and R26.** `CLOSE_HIDDEN` gains `Cc`, and `fable.round` is `first`. Each nit has its test. (done)
2. **`unbuilt_answers()` and `ask` (R1–R3).** Fixtures on disk, plus a real `agent --task decided` run for R2. (done)
3. **Core reads it (R4–R6).** `factory_records.unbuilt()`, `needs_of()`, `column()`, the board's card, and `status` passing the ledger. The pinned copy is tested against the R1 and R2 fixtures.
4. **The landing signal (R7).** `unbuilt` in `land_signals()`, `SIGNAL_KINDS` and `RISK_WEIGHTS`, and the retired-weight warning. `fixed` and `kept` come out of the kinds here, while their producers still exist, read as `unbuilt`.
5. **The patch round's records (R9, R10, R13, R15, R16).** `patch_state()`, `start`'s `patch` object, `cmd_patch()` and the review-due rule. Tests drive `start`, then `patch`, on fixtures.
6. **Its steps (R11, R12, R14).** `patch-verdicts`, the `gate --patch` record, and the four agent tasks with their prompts, run with the fake `claude` the agent tests use.
7. **The landing loses the fix (R19–R22).** `land_verdict()` and the removal. Then the stored-fix stop, the carried fix offered as a patch, history readers kept, and the land-fix tests rewritten or removed.
8. **The landing keeps what a patch built (R17, R18).** `land_unreviewed()` and the amend into a put-back's commit.
9. **The builder's rule, autopilot and docs (R8, R23, R24).** The prompts, `builder.md`, the skills, the README, `REFERENCE.md` and `AGENTS.md`, plus `checks.md`.

## Tests

The test names are the spec's own.

- **R1:** `test_factory_decisions.py::test_unbuilt_answers_reads_both_halves_from_disk`
- **R2:** `test_factory_decisions.py::test_a_run_from_before_built_lines_reads_its_loop_answers_built`
- **R3:**
  - `test_factory_decisions.py::test_ask_reads_an_unbuilt_answer_it_was_not_passed`
  - `test_factory_decisions.py::test_ask_names_the_build_for_a_ready_too`
- **R4:** `test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`
- **R5:** `test_board.py::test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you`
- **R6:**
  - `test_board.py::test_the_card_names_its_unbuilt_answers`
  - `checks.md` `## The board shows the row`
- **R7:**
  - `test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`
  - `test_autopilot.py`'s every-kind test
  - `test_autopilot.py::test_a_retired_risk_weight_is_a_warning`
- **R8:** `checks.md` `## The builder is told to write BUILT for every answer`
- **R9:**
  - `test_patch_round.py::test_start_offers_a_patch_round_where_the_build_is_behind_an_answer`
  - `test_patch_round.py::test_start_keeps_restart_for_an_escalate_with_nothing_to_patch`
- **R10:** `test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else`
- **R11:**
  - `test_patch_round.py::test_patch_tasks_run_only_in_turn_and_never_under_autopilot`
  - `test_prompts.py`, extended
- **R12:** `test_patch_round.py::test_the_patch_gate_runs_round_check_on_its_own_paths`
- **R13:** `test_patch_round.py::test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size`
- **R14:**
  - `test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop`
  - `test_patch_round.py::test_every_patch_step_has_a_readme_row`
- **R15:** `test_patch_round.py::test_a_done_patch_builds_only_what_it_says_it_built`
- **R16:** `test_patch_round.py::test_the_decision_stands`
- **R17:** `test_land.py::test_an_unreviewed_patch_is_unreviewed_at_the_landing`
- **R18:** `test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit`
- **R19:** `test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review`
- **R20:** `checks.md` `## The landing's fix path is gone`
- **R21:**
  - `test_train.py::test_a_train_holding_an_unmade_fix_stops_and_carries_it`
  - `test_patch_round.py::test_a_carried_fix_is_offered_as_a_patch`
  - `test_board.py::test_a_landing_record_naming_fix_is_not_in_flight`
- **R22:** `test_retro.py::test_landing_asks_from_history_still_count`
- **R23:**
  - `test_autopilot.py::test_autopilot_never_runs_a_patch_round`
  - `checks.md` `## AGENTS.md names the patch round`
- **R24:**
  - `test_skills.py`, whose rule tests cover the new commands
  - `checks.md` `## The skills and docs name the patch round`
- **R25:** `test_land.py::test_a_close_key_shows_its_control_characters_escaped`
- **R26:** `test_factory_agent.py::test_fable_records_the_round_start_reads`
- **R27 (added by D8):** `test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal`.
- **R28 (added by D9):** `test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`
  (`built_after_raise()` in `factory.py`, core's `_built_after_raise()` copy, pinned over the same
  fixture in `test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`). With it, the
  end-to-end `test_autopilot_run_lands_a_seed_through_real_subprocesses` lands again: its builder's
  `decided` reply says `- BUILT: D1` in round 1, after the line that raised it.
  `autopilot.py`'s `land_batch()` holds a change with an `unbuilt` signal before
  `train --begin`, beside its `probe` and `commands` holds, and the factory README's *What it
  holds* says so.

## Where the build departed from this plan

- **Answered and directed records count as built (R1, R2).** `unbuilt_answers()` also reads the
  vouched `build/round-<N>.answered.md` records a `decided` round writes, so a run from before
  `BUILT` lines that answered a decision mid-run isn't read as unbuilt. This is raised as a
  `[default]` in the report.
- **R15 means done rounds only.** `built_lines()` and core's `unbuilt()` count a patch report's
  `BUILT` lines only for a round with a vouched ask and done record (`done_patches()`,
  `_done_patches()`). A stopped round's report builds nothing. The spec's Design says "any patch
  report", which R15 narrows.
- **`unbuilt_defaults()` moved to `autopilot.py`.** Only autopilot read it once the fix path went,
  so `test_the_line_between_script_and_module_holds` put it there.
- **Autopilot's carried-fix hold was removed.** A carried fix is now an `unbuilt` signal (R21), so
  the separate hold had nothing left to hold.
- **A fourth record, `build/patch-<k>.fixes`.** `patch-fix` appends a line to it, so
  `patch-verdicts` can tell a red gate the builder has already been sent back on from one it
  hasn't.
- **Where the patch code lives.** All of it is in `factory.py`, after `cli_restart`, except
  `patch_unamended()`, `_amend_patch()` and `patch_snapshot()`, which only the landing calls, in
  `landing.py`. The patch round reads four landing names (`kept_at_landing()`, `carried_fix()`,
  `read_fix_words()`, `_landing_commit()`), now named entries in `test_modules.py`.
  `worktree_tree()`'s temporary index is a pinned git override, and it empties the memo before
  each git child.
- **`start`'s `patch` key beats the `[patch]` config.** Both `start` forms spread the config into
  their JSON and then set `patch`, so a seed's start reads `patch: null`, not the config's table.
  A seed's `--model fable` was refused without this.
- **`fresh` holds a change offered a patch round.** The build skill runs `fresh` after `start`, and
  `fresh` refused a READY at `stage: test`. It now gives `held`, as for a run stopped part way:
  `test_patch_round.py::test_fresh_holds_a_change_a_patch_round_takes`.
- **The land skill lost `Write` and `Edit`.** It wrote only the fix line, so it writes no file now
  (`test_skills.py::test_the_land_skill_asks_for_no_code`).
- **Checks are read-only.** The `## The landing's fix path is gone` check greps for `"--fix"` in
  the scripts rather than running `train --begin --fix`, so `precheck`'s read-only list passes it.
  A `uv run` would hold it for `accept`.

- **Round 1's review.**
  - R7's named test now exists in `test_land.py`. It covers the answers bullet and the stopped
    patch round bullet of `unbuilt_signals()`. The kept bullet was already covered by
    `test_land_check_signals_or_excludes_a_kept_change`, and the carried bullet by
    `test_patch_round.py`.
  - `read_patch_ask()` reads only a record with exactly one `BASE-TREE:` line.
  - Every path landing.py stages goes through `_stage()`, which uses `--literal-pathspecs`.

## Rollback

`git revert` undoes the code. Two things it leaves behind:

- **Records a patch round wrote in a change's folder.** These are `build/patch-<k>.*` and `reviews/patch-<k>/`, plus their lines in the records ledger in the git common dir. A reverted factory doesn't read them, so they are inert. Remove them by hand if they trouble anyone.
- **A train state written after the change.** Such a state has no `fix` field to read. A reverted factory reads that as "no fix", which is safe.

Nothing is published, and no data outside the repo is written.
