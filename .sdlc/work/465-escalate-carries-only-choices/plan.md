---
id: 465
slug: escalate-carries-only-choices
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 465 — An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do · plan

> The builder's plan, written after reading the code: what changes where, in what order, which
> test proves each requirement, and what `git revert` wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `SHOWN_RE`, `RISK_RE`, `RISK_WORDS`, `LOOK_ACCEPTED`,
  `LOOK_FILE_RE`, `LOOK_FIX_RE`, `RECONSIDER_KEEP`/`RECONSIDER_RESTART`, `NO_RISK`; `shown_items()`
  (new), `look_risk()` (new), `escalation_reasons()` (a `risk` per look, the reconsider section as
  kind `reconsider`), `look_current()` (a look or the reconsider line, legacy look included),
  `read_ledger()` (`risk` per line from the indented `- RISK:`; a reconsider blocking line's
  `current`), `cmd_decisions()` (files `  - RISK:` under a look; the reconsider section as a
  blocking line with `restart`/`keep as built`), `unbuilt_answers()` (a current look answered
  `fix:`; never the reconsider line), `cmd_ask()` (`risk`, `choices`; `next: restart`),
  `autopilot_answer()` (`AUTOPILOT_LOOKS`, refuses a look and the reconsider line),
  `patch_offer()` (the reconsider line answered `keep as built` lets a patch through),
  `person_steps()` (the approver's `- PERSON:` lines after the builder's), the mend prompt choice
  (`NO_RISK` → `mend.md`'s `risk` part) and `MEND_MARKERS` (`NO_RISK` → `no-reason`).
- `plugins/factory/scripts/run_state.py`: `unreasoned()` gives `NO_RISK` problems for a current
  look with no risk; SHOWN lines stay no reason.
- `plugins/factory/scripts/landing.py`: `land_parts()` (`shown`, `filed`), `land_shown()`
  (`Shown at landing:`, `Looks filed:`), `land_question()` (two clauses), `land_signals()`
  (`shown`), `land_message()` (`Shown at landing:` paragraph; filings under `Carried forward:`),
  `_dispose()` (look filings held in `entries.md`, once by change and `D<n>`),
  `escalation_lines()` (a look by its answer), `SIGNAL_KINDS` (`shown`).
- `plugins/factory/scripts/autopilot.py`: `hold_causes()` holds an open current look; the
  `debt_weights` comment.
- `plugins/factory/prompts/mend.md`: `reason` names `- SHOWN:` for a READY; new `risk` part.
- `plugins/factory/agents/approver.md` (and the approve prompt where it words looks): the rule.
- `plugins/factory/skills/decide/SKILL.md`, `plugins/factory/skills/land/SKILL.md`: the asks and
  the landing's two lists.
- `scripts/factory_records.py`: copies `SHOWN_RE`, `RISK_RE`, `LOOK_ACCEPTED`, `LOOK_FILE_RE`,
  `LOOK_FIX_RE`, `RECONSIDER_KEEP`; `reasons()` (risk, `reconsider` kind), `reading()` (reconsider
  line's currency, `restart`, `shown`), `unbuilt()` (a look's fix), `autonomy_counts()` (look marks
  `seen`, `checked`, `accepted`, `filed`, `fixed`), `open_ledger()`/`card_reading()` (a history
  reconsider line never open).
- `scripts/sdlc.py`: `needs_of()` (`decide D<n>` for a look, `restart it: …`), `decide_step()`.
- `scripts/board.py`: `next_action()` drops its `acknowledge` branch.
- `scripts/retro.py`: the look marks it sums for `asked`.
- `docs/REFERENCE.md`, `plugins/factory/README.md`: the rule.
- Tests: `tests/test_factory_decisions.py`, `tests/test_land.py`, `tests/test_autopilot.py`,
  `tests/test_board.py`, `tests/test_modules.py`, `tests/test_retro.py`, `tests/test_skills.py`
  (the prompt pins), and the existing look tests whose wording changes.
- `.sdlc/work/465-escalate-carries-only-choices/checks.md` (new): R15–R17.

**As built, where it departs from the above.** `shown_items()` lives in `landing.py`, and
`no_risk_text()` (the `NO_RISK` problem's text) in `run_state.py`: only code there calls each,
which the module-line rule pins. The reconsider line is told by `is_reconsider(source, kind,
text)`, which needs its text to start `reconsider the approach` as well as an approver's
blocking source (core's copy `approver_line()`), so an approver's other blocking line is never
read as one; `approver_lined()` and `restart_answered()` serve `ask`, `LOOK_CHOICES` its
`choices`, and `LOOK_BUG_RE` splits a bug's severity, paths and title. The landing's filings are
`look_filings()`, held by `_dispose()` with `look_mark()` (one per change and `D<n>`) and found
again by `held_looks()`. Core gained copies of `look_risk()`, `question_lines()`,
`shown_items()`, `look_mark()` and `LOOK_ASKED`. `needs_of()` reads an unfiled reconsider section
as it reads an unfiled look (`read the escalation`), and the board's `next_action()` names the
restart's build for `restart it: …`. `SIGNAL_KINDS` takes `shown` right after `person`, the order
`land_signals()` gives it.

Reused, not re-derived: `unwrapped()`, `question_lines()`, `sub_lines()`, `person_step()`,
`held_text()`, `severity_words()`, `factory._sdlc(["next-entry"])`, `unbuilt_answers()`'s patch
logic, `reconsider_section()`.

## Work order

1. **Reading the approver's new lines** (R1, R5, R4): `shown_items()`, `look_risk()`,
   `escalation_reasons()` with risk, `unreasoned()`'s `NO_RISK`, the mend prompt; `decisions`
   files the RISK sub-line and `read_ledger()` reads it back. Tests in
   `test_factory_decisions.py`.
2. **The reconsider line as a restart's choice** (R9): filed blocking with two options, its
   currency, `ask`'s `restart`, `patch_offer()`; core's `reading()` and `needs_of()`; the legacy
   look still clears.
3. **Asking a look** (R6, R11): `ask`'s `risk` and `choices`; `needs_of()`'s `decide D<n>`,
   `decide_step()`, the board.
4. **A look's fix** (R8): `unbuilt_answers()` and core's `unbuilt()`.
5. **The landing** (R2, R3, R7, R10): `land_parts()`, `land_shown()`, `land_question()`,
   `land_signals()`, `land_message()`, `_dispose()`, `person_steps()`.
6. **Autopilot** (R12): `autopilot_answer()`, `hold_causes()`.
7. **Retrospective counts and the copies** (R13, R14).
8. **Prompts, skills and docs** (R15–R17), `checks.md`.

## Tests

- R1 `test_shown_lines_read_in_every_shape` (test_factory_decisions.py)
- R2 `test_a_ready_with_shown_notes_is_ready` (test_board.py)
- R3 `test_shown_notes_are_asked_shown_and_committed`,
  `test_a_shown_note_keeps_the_batch_from_passing_itself` (test_land.py)
- R4 `test_an_escalate_of_shown_notes_alone_is_no_reason` (test_factory_decisions.py)
- R5 `test_a_look_risk_reads_in_every_shape`, `test_a_look_without_its_risk_is_mended`
- R6 `test_ask_gives_each_look_its_risk_and_choices`
- R7 `test_a_look_answered_file_is_held_for_close_once`,
  `test_a_bad_bug_answer_is_held_as_a_seed_saying_why` (test_land.py)
- R8 `test_a_look_answered_fix_is_built_by_a_patch_round`,
  `test_unbuilt_copies_agree_on_a_look_fix` (test_modules.py)
- R9 `test_reconsider_is_filed_as_a_restart_choice`,
  `test_an_old_reconsider_line_is_history_after_a_restart`,
  `test_a_reconsider_look_from_before_still_clears` (test_board.py)
- R10 `test_an_approvers_person_step_is_a_landing_step` (test_land.py)
- R11 `test_an_open_look_needs_a_decision` (test_board.py)
- R12 `test_autopilot_holds_an_open_look_and_never_answers_one`,
  `test_autopilot_lands_shown_notes_as_its_own` (test_autopilot.py)
- R13 `test_look_marks_old_and_new_are_counted` (test_retro.py)
- R14 the copy tests in `test_modules.py`
- R15–R17 `checks.md` sections, the acceptance checks.

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo. A ledger written while it
was in place keeps lines a reverted build reads differently: a look line's `  - RISK:` sub-line
(which `sub_lines()` stops at and nothing older reads), a reconsider section filed as a blocking
line (an older build asks it as an ordinary blocking question), and look answers
`accepted as built`, `file as …` or `fix: …` (read by an older build as a look acknowledged).
Entries a landing held in `entries.md` are filed by close as any held entry, and a revert
leaves them in the register, retired by hand with `/sdlc:idea` if unwanted.
