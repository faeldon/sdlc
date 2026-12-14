---
id: 378
slug: mid-run-findings
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 378 — Mid-run findings and directions as a native part of the factory · plan

> Written by the builder after reading the factory's ledger, loop and guard code; it says what was
> built, in the order it was built.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `LEDGER_RE` gets `finding`.
  - `FINDING_RE`, plus `raised_findings()` beside `raised_decisions()`. Both read through one
    `_reply_sources()`.
  - `cmd_decisions()` files findings. Its `by_text`/`by_alts` keep to blocking and default lines.
  - `read_ledger()`: no `version` on a finding.
  - `_settle_refusal()` names a finding.
  - `AGENT_SESSION_ENV`, set by `_claude()`, stripped by `child_env()`, and put back for an
    agent's own commands by `cmd_command_run()` and `_run_unheld()` (`session_marker()`).
  - `_write_row()` (the person's-write row) beside `_vouch()`, and `person_chain()`, which
    `session_edits()` calls.
  - `cmd_tell()`/`tell`.
  - `AMEND_ANSWER_RE`, `amend_answers()`, `added_by()`, `amend_spec()`, `cmd_amend()`/`amend`,
    and `amend` in `STEPS` and in `PAUSES` (its copy in `factory_records.py` too, pinned).
    Autopilot's step loop holds a reading that names `amend`, as it holds `move`
    (`AUTOPILOT_AMENDS`).
  - `command_slots()`'s docstring: nit 2026-12-14-28's clause cut here too, as the nit asks.
  - `autopilot_answer()` leaves a finding to the person.
  - `cmd_ask()` reads an answered finding as it reads a look (no rebuild).
  - Reused: `requirement_items()`, `question_lines()`, `unwrapped()`, `_append_ledger()`,
    `_record_digest()`, `find_change()`, `frontmatter()`, `change_tier()`, `move_answers()`'s
    shape and `cmd_move()`'s shape.
- `plugins/factory/scripts/landing.py` (added in round 1's rework): `land_signals()` counts only
  decisions for `open` and gives an unread finding its own `finding` signal and kind;
  `escalation_lines()` skips findings. `cmd_tell()` also prints the `words` it wrote, and the
  build skill shows them to the person.
- `plugins/factory/scripts/run_state.py`: `loop_state()` gives `findings` and `amending`, and
  `next` `amend` after `move`. `_amends()` sits beside `_moves()`.
- `plugins/factory/scripts/autopilot.py`: `hold_causes()` holds an open finding and an amendment
  autopilot decided.
- `scripts/factory_records.py`: `LEDGER_RE`'s copy. `reading()` and `card_reading()` keep
  findings out of `pending`/`assumed`/`ledger_lines` and give `findings`. `open_ledger()` and
  `autonomy_counts()` pass findings over.
- `scripts/sdlc.py`: `needs_of()` adds `read finding D<n>` at `build` and at `test`.
  `decide_step()` names decide for it.
- `plugins/factory/prompts/common.md` (the `direction` part) and its recorded copies in
  `tests/prompts/`.
- `plugins/factory/agents/builder.md` and `reviewer-*.md`: the `- FINDING:` line. `builder.md`
  also gets `add a requirement:`.
- `plugins/factory/skills/build/SKILL.md`: *Words for a running change*, findings in step 2, the
  `amend` step, and the `tell`/`amend` rules. `plugins/factory/skills/decide/SKILL.md`: a finding
  item.
- Docs: `plugins/factory/README.md` (the `amend` row in the loop's table, plus directions,
  findings, the amendment and autopilot's holds, and R18's clause cut in its *Per-command slots*
  too), `docs/REFERENCE.md` (the same, and R18's clause dropped), `AGENTS.md` (the `amend`/`tell` clause), and `docs/FEATURES.md` and
  `docs/PROCESS.md` (`tell` and `amend`).
- `.sdlc/work/378-mid-run-findings/checks.md` (new): R17, R18.
- Tests:
  - `tests/test_factory_decisions.py`, `test_factory_edits.py`, `test_factory_loop.py`,
    `test_factory_agent.py`, `test_autopilot.py`, `test_board.py`, `test_sdlc.py`,
    `test_factory_docs.py`, `test_feature_map.py`.
  - R4's `child_env` test goes into `tests/test_autopilot.py` beside the two `child_env` tests
    already there. The spec names `tests/test_factory.py`, which doesn't exist.
  - `test_the_build_skill_writes_directions_as_the_persons_line` (273 R10) now pins the line
    `tell` writes, since R15 takes the `Edit` away from the skill.
  - `tests/prompts/direct.txt` is recorded again for the direction part.

## Work order

1. **The person's write (R1–R4).** Build these test first:
   - `tell --to direction`;
   - the person's-write row and `person_chain()` in `session_edits()`;
   - the agent-session marker.

   A direction told mid-session reads as no edit.
2. **R5.** A direction told during a session reads as `direct`, never `stop` (a loop test on step
   1's code).
3. **Findings in the ledger (R6–R8, R10's script half).**
   - `FINDING_RE`, `raised_findings()`, the `decisions` filing and `LEDGER_RE`.
   - `loop_state()`'s `findings`.
   - `tell --to D<n>`, `ask`'s finding items, and `answer`'s refusal.
4. **Findings for the board and status (R7's core half, R9).**
   - `factory_records` readers.
   - `needs_of()` and `decide_step()`.
5. **The amendment (R11, R12).**
   - `AMEND_ANSWER_RE`, `amend_answers()` and `_amends()`.
   - The `amend` step, `amend_spec()` and `cmd_amend()`.
6. **Autopilot (R14).** `hold_causes()`.
7. **Prompts and skills (R13, R15, R16).**
   - The direction part, the agent files and the recorded prompts.
   - The build and decide skills with their rules.
   - `STEPS`, the README table and the maps.
8. **Docs and nits (R17–R19).** README, REFERENCE, AGENTS, `checks.md`, and R19's test.

`amend_spec()` puts the new item after the last item's block: past the lines that follow
`requirement_items()`'s last `end` up to a blank line or a heading. Otherwise a last requirement
with sub-bullets (as R3 has) would have the new item land between its text and its bullets.

## Tests

- R1: `test_tell_appends_a_direction_and_removes_the_words_file`, `test_tell_refuses_outside_build`
  (test_factory_decisions).
- R2: `test_a_persons_write_row_vouches_no_record` (test_factory_edits).
- R3: `test_a_direction_told_mid_session_is_no_agent_edit`,
  `test_an_agent_edit_before_a_told_direction_still_stops`,
  `test_an_agent_edit_after_a_told_direction_still_stops`, `test_two_told_lines_in_one_session_chain`
  (test_factory_edits).
- R4: `test_an_agent_session_is_marked_and_tell_refuses_inside_one` (test_factory_agent),
  `test_child_env_strips_the_agent_session_marker` (test_autopilot, beside the other `child_env`
  tests), `test_a_held_command_keeps_the_agent_session_marker` (test_machine, round 1's review).
- R5: `test_a_direction_told_during_a_review_reads_as_direct_not_stop` (test_factory_loop).
- R6: `test_findings_are_filed_once_in_every_shape` (test_factory_decisions).
- R7: `test_an_open_finding_stops_nothing` (test_factory_loop),
  `test_a_finding_is_neither_pending_nor_assumed_in_any_reader` (test_board); from round 1's
  review, the landing: `land_signals()` gives an unread finding its own `finding` signal (`a
  finding no person has read: D<n>`, a new `SIGNAL_KINDS` entry) instead of `open`, and
  `escalation_lines()` skips findings (`test_the_landing_reads_an_unread_finding_as_no_decision`,
  `test_an_escalation_never_lists_a_finding_as_its_reason`, test_factory_decisions;
  `test_every_signal_has_a_kind`, test_autopilot); `autonomy_counts` skipping one
  (`test_autonomy_counts_read_each_ledger_answer_by_its_mark`, test_retro).
- R8: `test_verdicts_lists_open_findings_beside_any_step` (test_factory_loop).
- R9: `test_an_open_finding_is_a_need_at_build_and_test` (test_sdlc).
- R10: `test_tell_ticks_an_open_finding_and_refuses_any_other_line`, `test_ask_lists_open_findings`
  (test_factory_decisions), `test_autopilot_never_answers_a_finding` (test_autopilot).
- R11: `test_a_decided_amendment_names_the_amend_step`, `test_only_the_persons_answer_amends_the_spec`
  (test_factory_loop).
- R12: `test_amend_adds_one_numbered_requirement_and_nothing_else`, `test_amend_rerun_adds_nothing`,
  `test_amend_refuses_autopilots_line_and_tier_1` (test_factory_loop).
- R13: `test_the_direction_part_offers_a_requirement_for_added_scope`,
  `test_every_raising_prompt_names_the_finding_line` (test_factory_docs).
- R14: `test_autopilot_holds_an_unseen_finding`, `test_autopilot_holds_its_own_amendment_answer`
  (test_autopilot).
- R15: test_skills' rule tests, `test_the_build_skill_tells_directions_through_the_script`,
  `test_the_build_skill_names_the_amend_step` (test_factory_docs).
- R16: the step-table test in test_factory_park (`amend` in `STEPS` and the table), and
  `test_tell_and_amend_are_on_both_maps` (test_feature_map).
- R17, R18: `checks.md` sections.
- R19: `test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview` (test_factory_agent).

## Rollback

`git revert` undoes the code, the docs and the skills. It doesn't undo what this writes outside
the repo or into a host's history:

- **Person's-write rows** in the records ledger, `sdlc-factory-records.jsonl` in the git common
  dir. No reader before this change matches them: `vouched()` compares whole rows, and
  `recorded_closes()` reads only rows with `closes`. So they are inert after a revert and can stay.
- **Finding lines** (`(…, finding)`) already written into a change's `decisions.md`. A reverted
  `LEDGER_RE` no longer reads them, and `factory_records`' readers then report an open box they
  can't read (`GARBLED_LEDGER`). Tick or delete those lines by hand in any change still running.
- **Requirements `amend` already added to a `spec.md`.** They stay, as the person approved them.
