---
id: 516
slug: cards-say-whats-happening
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 516 — The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["land_deploy_handover"] = []` and one branch in
  `_apply_config()` (exit codes 2–125, never a bool); the comment above `DEPLOY_RECORD` names
  `waiting`; `deploy_line()` gets the waiting form, reusing `deploy_ended()`; `deploys_of()` copies
  `person_command`; `deployed`'s help names a waiting deploy. `status` needs no edit: it already
  lists every non-running deploy under Needs you with its tail.
- `scripts/closing.py`: `_deploy_plan()` adds `handover` from `cfg` (the pre-merge config);
  `_run_deploy(main, command, handover)`; `_stopped(code, stdout, stderr, handover=())` returns
  `waiting` for a listed code, with `person_command` from a new `_person_command(tail)`.
  `_step_deploy()` passes `plan.get("handover", ())`, nothing else.
- `scripts/run_records.py`: the ask record's line patterns, moved here from `factory.py`
  (`PATCH_ANSWER_RE`, `PATCH_KEPT_RE`, `PATCH_DIRECTION_RE`, and the two more the "won't read"
  rule needs, `PATCH_BASE_RE` and `PATCH_UNTRACKED_RE`); `patch_ask_builds(text)`, the ids an ask
  record builds or None; `_patch_end()`, the done/stopped/running rule `patch_reading()` now
  shares; `patch_round_rows(folder, ledger, unrun)`; `card_reading()` adds `patch_rounds`.
- `plugins/factory/scripts/factory.py`: `read_patch_ask()` reads the patterns as
  `run_records.<name>`; the five definitions go.
- `plugins/factory/scripts/train.py`: `deploy_said()` gets the waiting case.
- `scripts/board.py`: `_patching(entry)`, set as `entry["patching"]` after `card_reading()`;
  `next_action()`'s patch branch moves up to just after ship by hand and covers a put-back
  `shipped` change.
- `scripts/board.html`: `deployWords()`, `deployEnded()`, `deployView()` for `waiting`;
  `patchRow()`, `roundRows()` (P rows between B and L, the `patching ·` now line), and the
  `P<k> builds:` line, shown while the round runs (`patchBuilds()`); a collapsed card's pill says
  `patching · <step>` too, rather than a stopped landing's step.
- Tests: `tests/test_config_resolution.py` (R1), `tests/test_deploy.py` (R2–R6, R7's line rows),
  `tests/test_status.py` (R7), `tests/test_train.py` and `tests/test_autopilot.py` (R9),
  `tests/test_modules.py` (R12's pin), `tests/test_board.py` (R8, R11, R13–R16).
- Docs: `docs/REFERENCE.md` (configuration sample, the `land_deploy` paragraph, the deploy
  record's states, the board's words, the round track's `P<k>` rows, and the sentence that the
  board's next step matches `status`'s for a put-back change), `AGENTS.md` *Closing*, `plugins/factory/README.md`'s deploy
  paragraph, `skills/close/SKILL.md`'s report step, `plugins/factory/prompts/orienting.md`'s picks,
  `docs/FEATURES.md`'s `land deploy` line; `.sdlc/setup.json` by `sdlc.py record`.
- `.sdlc/work/516-cards-say-whats-happening/checks.md` (new): R17 and R18.

## Work order

1. **The key (R1).** Tests for default, kept list and each bad value; then the key and its branch.
2. **The waiting outcome (R2, R3, R10).** `_stopped()` parametrized tests and the
   `person_command` reading test, pure; then `_stopped()` and `_person_command()`.
3. **Through close (R4, R5, R6).** A real close with an exit-77 script: the record's entry, the
   report, the refusal of the next close, `deployed`; the change that turns on its own handover;
   the command never run, on a rerun, `status`, the board's state and `deployed`. Then
   `_deploy_plan()` and `_run_deploy()` carry the list.
4. **The words (R7, R9).** `deploy_line()` rows, `deploys_of()`, the `status` case, then the
   train's `deploy_said()` with the loop and autopilot cases and the agreement test.
5. **The deploy card (R8).** Node-run tests of `deployCard`, `deployView`; then the page.
6. **The patch rows (R11, R12).** Move the patterns, the pin test against `read_patch_ask()`, the
   fixture test of `patch_round_rows()` over every state; then the function and `card_reading()`.
7. **The live step and next step (R14, R16).** `_patching()` over each record state; the
   `PRECEDENCE` rows; then the code.
8. **The page's rows (R13, R14, R15).** Node-run tests of `patchRow`, `roundRows`'s now line and
   the builds line; then the page.
9. **The docs (R17–R19).** `checks.md`, the docs, `sdlc.py record`.

## Tests

- R1: `test_land_deploy_handover_is_a_list_of_exit_codes` (default, `[77]`, each bad value warns
  and reads `[]`); `test_a_host_with_nothing_gets_null_commands_and_the_plugins_files` pops it.
- R2: `test_a_handover_exit_is_waiting` (parametrized: 77/[77] waiting, 3/[77] stopped, 0 done,
  and the timeout with `[77]` stopped through `_run_deploy()`).
- R3: `test_only_a_waiting_deploy_reads_its_command`.
- R4, R6: `test_a_waiting_deploy_lands_and_holds_the_next_close` (one close of an exit-77 script
  whose JSON command would create a file: report, record, refusal, rerun, `status`,
  `board.state()`, `deployed`, the file never made, the log one line).
- R5: `test_a_change_cannot_turn_on_its_own_handover`.
- R7: `test_each_deploy_line_says_only_what_happened` gains two waiting rows;
  `tests/test_status.py::test_a_waiting_deploy_is_needs_you`.
- R8: `test_a_waiting_deploy_card_and_drawer_say_its_yours`, plus the existing
  `test_the_deploy_drawer_is_built_by_h`.
- R9: `test_train_run_stops_at_a_waiting_deploy`, `test_deploy_said_agrees_with_deploy_line`
  (train), and `tests/test_autopilot.py::test_a_waiting_deploy_ends_the_run`.
- R10: the existing deploy tests, unedited.
- R11: `test_patch_round_rows_read_each_state` over a fixture of every state and two rounds.
- R12: `test_core_reads_an_ask_record_as_the_factory_does` (`tests/test_modules.py`), and the
  existing rule that no factory script defines a name `run_records.py` defines.
- R13: `test_rounds_are_labelled_b_and_landings_l` gains `` `P${r.round}` ``;
  `test_a_patch_row_says_each_step` (node).
- R14: `test_the_patching_step_follows_the_records` (`_patching()` over each state, stage and
  put-back), `test_a_round_that_ended_or_a_stage_past_it_is_no_patching`;
  `test_a_patching_card_says_patching_now` (node).
- R15: `test_the_builds_line_names_ids_alone` (node, the card's text holds no ledger words).
- R16: `PRECEDENCE` gains `patching` and `patching put back`.
- R17, R18: `checks.md`, by `sdlc.py accept`.
- R19: the existing `test_this_repos_setup_record_is_current` and
  `test_agents_md_architecture_stays_a_map`.

## Rollback

`git revert` undoes it all. What it doesn't undo: a host that set `land_deploy_handover` while
this ran may have `waiting` entries in `sdlc-deploy.json` in its git common dir. The reverted
plugin reads them as an unknown state (503): it shows them, refuses the next close on them, and
`sdlc.py deployed <NNN>` removes each, so nothing more is needed.
