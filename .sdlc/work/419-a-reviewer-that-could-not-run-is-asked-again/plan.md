---
id: 419
slug: a-reviewer-that-could-not-run-is-asked-again
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 419 — A reviewer that couldn't run is asked again, never a dead stop · plan

> Written after reading `factory.py`'s round reading (`read_rounds()`, `verdict_unread()`,
> `verdict_told()`, `verdict_mend()`), `run_state.loop_state()`'s mendable loop, `landing.py`'s
> `land_verdict()`/`land_reviews()`, `cmd_agent()`, `agent_hold()`, `_claude()`,
> `cmd_command_run()` and `evidence.py`'s `_note_unrecorded()`/`unrecorded()`/`session_calls()`.

## Files to change

- `plugins/factory/scripts/factory.py` (beside the names below, `reviewer_told()`, new: the one
  choice of a reviewer's mend or reask words, `unrun` first, used by `_task()`, `_reask_prompt()`
  and both landing tasks):
  - `ROOM_LINE` / `ROOM_WHAT` / `ROOM_RE` (new): the line `cmd_command_run()` prints past its
    wait, and the regex built from it (R6). Named `ROOM_*`, not `BUSY_RE` as the spec says:
    `BUSY_RE` already names parking's `SDLC-BUSY-*` reader (a `[default]` decision in the report).
  - `cmd_command_run()`: prints `ROOM_LINE.format(...)`.
  - `bare_changes()`, `unread_problem()` (new); `verdict_unread()` gains `bare_changes()`;
    `verdict_told()` picks `no-change`; `read_rounds()` uses `unread_problem()` and takes an
    optional `unrun` mapping, skipping each listed reply with `unrun_problem()` (R1, R8).
  - `UNRUN`, `UNRUN_FORGED`, `UNRUN_MARK`, `UNRUN_RE` (new); `unrun_said()`, `unrun_reply()`,
    `_note_unrun()`, `unrun_replies()`, `unrun_problem()`, `unrun_told()` (new) (R5, R7, R9).
  - `_rounds_at_depth()`: passes `unrun_replies()` to `read_rounds()`, adds `UNRUN_FORGED` to
    problems when unvouched, and puts the mapping in `run["unrun"]` for `loop_state()` and
    `land_verdict()`.
  - `holds()`: a reviewer's reply opening `UNRUN:` holds its answer (R13).
  - `MEND_CAUSE_NAMES` gains `change-lines`, `unrun`; `MEND_MARKERS` gains both (R2, R11).
  - `PROMPT_PARTS["mend"]` gains `no-change`, `unrun`.
  - `verdict_mend()`: also true for an unrun reply (from the state's problems, `unrun_told()`).
  - `_task()` mend branch, `_reask_prompt()`, `_land_task()`'s `land-mend`/`land-reask`: the
    `unrun` part ahead of `verdict_told()`.
  - `agent_hold()`: `whole: bool = False` skips `command_slots()` (R11).
  - `cmd_agent()`: `starved` (a mend/reask of a reply in `runs/unrun`) holds the session whole
    and resumes a `land-mend`; after a reviewer session, `_note_unrun()` (R7).
- `plugins/factory/scripts/run_state.py`: the last-round loop adds the unrun problem, else
  `unread_problem()`, to `mendable[role]`; docstring names `runs/unrun` (R8, R16).
- `plugins/factory/scripts/landing.py`: `land_reviews()` leaves out a bare CHANGES;
  `land_verdict()` uses `unread_problem()`, reads `unrun_replies()` itself (not `run["unrun"]`,
  which tests that stand in `_rounds_at_depth()` don't give), drops each listed unrun reply from
  `reviews` as its role's mendable problem, and stops on `UNRUN_FORGED` (R4, R9, R12).
- `plugins/factory/prompts/mend.md`: `## no-change`, `## unrun`.
- `scripts/factory_records.py`: `MEND_CAUSE_NAMES` copy (R14).
- `plugins/factory/agents/reviewer-{code,security,test,behaviour,ui,ux,docs}.md`: what an exit 75
  means and the `UNRUN:` line (R15).
- `AGENTS.md`, `plugins/factory/README.md`: `runs/unrun` (R16).
- `.sdlc/work/419-…/checks.md` (new): the two acceptance checks (R15, R16).
- Tests: `tests/test_unrun.py` (new: R5–R10, R13), `tests/test_factory_loop.py` (the R1
  rewrite, and `test_a_stop_names_its_way`, which pinned a bare CHANGES as `rerun`: its "anything
  else is rerun" cases now use a review with no build report for its round),
  `tests/test_factory_agent.py` (R2, R3, both new mend causes), `tests/test_machine.py` (R11),
  `tests/test_land.py` (R4, R12), `tests/test_prompts.py` + recorded copies (`mend-no-change`,
  `mend-unrun`).

## Work order

1. **Bare CHANGES, build round (R1–R3).** `bare_changes()`, `unread_problem()`, the widened
   `verdict_unread()`/`verdict_told()`, the `no-change` part, the `change-lines` cause; rewrite the
   R1 test red first, then the mend and walk tests.
2. **Bare CHANGES, landing (R4).** `land_reviews()` and `land_verdict()`; a landing test.
3. **The signal (R5, R6, R13).** `ROOM_LINE`/`ROOM_RE`, `unrun_reply()`, `holds()`; pure tests
   from real-shape stream entries and a `command-run` test.
4. **The record (R7, R9).** `_note_unrun()`, `unrun_replies()`, wired into `cmd_agent()`; tests via
   a stand-in `_claude()` returning calls.
5. **The reading (R8, R10, R12).** `read_rounds(unrun=)`, `_rounds_at_depth()`, `loop_state()`,
   `land_verdict()`; tests.
6. **The way on (R11).** `agent_hold(whole=)`, `starved` in `cmd_agent()`, the `unrun` part and
   cause; tests with `slots_on` and the real `_claude()` env.
7. **Copies, briefs, docs, checks (R14–R16).** Then the full gate (R17).

## Tests

- R1: `test_a_changes_verdict_with_nothing_to_change_stops_the_run` rewritten (`way == "mend"`).
- R2, R3: `test_a_bare_changes_is_mended_then_reasked_then_handed` (prompt is the part, resumed,
  cause `change-lines`, then `reask`, then `hand`); `test_each_mend_cause_comes_from_its_own_stop`
  gains the `change-lines` and `unrun` cases.
- R4: `test_a_landing_bare_changes_is_mended_never_arbitrated` (`test_land.py`).
- R5: `test_unrun_reply_reads_the_stream` (parametrized cases from real `tool_result` shapes) and
  `test_unrun_reply_says_how_many_were_refused_and_needs_a_stream`.
- R6: `test_the_room_line_is_read_by_its_regex` (stand-in `machine_slots()`, slots and memory).
- R7, R8: `test_an_unrun_pass_is_never_counted` (lines written, vouched; all PASS, all listed →
  a mend stop per role; a mend whose session ran drops its line and its verdict reads).
- R9: `test_an_unvouched_unrun_note_is_a_stop`.
- R10: `test_a_reviewer_that_ran_one_command_reads_as_today` and the unchanged suites.
- R11: `test_an_unrun_mend_holds_its_session_whole` (`test_machine.py`, `slots_on`, the real
  `_claude()`'s env has no prefix, weight held, cause `unrun`) and
  `test_an_unrun_mend_past_its_wait_spends_nothing`.
- R12: `test_a_landing_unrun_pass_is_mended_not_counted` (`test_land.py`).
- R13: `test_holds_takes_an_unrun_reply` and `test_an_unrun_line_without_a_refusal_is_no_verdict`.
- R14: `tests/test_modules.py`'s pin.
- R15, R16: `checks.md` sections, run by `accept`.
- Prompts: two new golden cases, `mend-no-change` and `mend-unrun`.

## Rollback

`git revert` undoes all of it. A `runs/unrun` written in a change folder by a run under this code
is a committed file a reverted factory never reads, so it is inert; nothing is written outside
the repo but the records ledger's lines vouching it, which nothing else reads.
