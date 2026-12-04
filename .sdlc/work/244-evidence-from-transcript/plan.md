---
id: 244
slug: evidence-from-transcript
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 244 — Evidence comes from the agent session's transcript, not the agent's own copy of it · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `EXIT_RE` gains the code's group and `-?` (R11);
  `ECHO_EXIT_RE`, `EVIDENCE_TAIL`, `EVIDENCE_WIDTH`; `session_calls()` beside `_stream()` (R2,
  R3); `evidence_record()`, `render_evidence_run()`, `read_evidence_record()`,
  `write_evidence_record()` (R4); `evidence_problems()`, the one caller of `read_evidence()` (R7,
  R8, R9); `RECORD_GLOBS` gains `build/*.evidence.md` (R5); `_claude()` returns the calls as a
  fifth value, read by `cmd_agent()` as `*rest` so a four-value stand-in still works and means
  "no stream" (R6); `cmd_agent()` writes the record after the reply is filed; the builder's and
  the behaviour mend's `_task()` branches and `_land_task()`'s `land-mend` fill `${problems}`
  (R1). Reused: `_vouch()`, `vouched()`, `_placeholders()`, `_own_folder()`, `read_evidence()`
  (unchanged), `is_read()` (unchanged, fallback only).
- `plugins/factory/scripts/run_state.py`: `loop_state()`'s two evidence reads call
  `factory.evidence_problems()` (R7).
- `plugins/factory/scripts/landing.py`: `land_verdict()` and `_not_already_made()` call
  `factory.evidence_problems()` (R7); the resolution check (`edited outside its conflicted
  files`) lets the landing report's evidence record through, as it does the report.
- `scripts/sdlc.py`: `EVIDENCE_EXIT_RE` becomes the same pattern as `EXIT_RE` (R11).
- `plugins/factory/prompts/mend.md`: the `evidence` part names `${problems}` (R1).
- `plugins/factory/agents/builder.md`, `resolver.md`, `reviewer-behaviour.md`: `## Evidence` as
  citations, no `exit:` lines, no `echo "exit: $?"`, cited commands run unpiped (R12).
- `plugins/factory/README.md` (*Shown, not said*, folder layout), `AGENTS.md` (the factory
  paragraph's evidence sentence), `plugins/factory/skills/build/SKILL.md` (its three mentions):
  the record, citations, the fallback.
- `tests/fixtures/stream-bash-calls.jsonl` (new): recorded transcript entries in a stream-json
  envelope (R2).
- `tests/test_evidence_record.py` (new): R1–R10, R12.
- `tests/test_modules.py`: the exit rule pinned equal (R11). `tests/test_findings.py`: the note
  form (R11).
- `tests/train_driver.py`'s `FAKE_CLAUDE`: the stand-in session streams a Bash call for each
  command its reply cites, exit from the reply's `exit:` line, so the train's fakes keep passing
  once records are written.
- `tests/conftest.py`'s `FAKE_CLAUDE` likewise; `tests/test_factory_agent.py` and
  `tests/test_autopilot.py` unpack `_claude()`'s fifth value.
- `tests/test_factory_depth.py` (215's prompt test) and `tests/test_skills.py` (the evidence
  prompt test): R12 retires the "every command, reads included" and `exit: <n>` wording they
  pinned; they pin the citation wording instead.
- `docs/REFERENCE.md`: ship's evidence takes a note after the code (R11).
- `tests/prompts/mend-builder.txt`, `mend-behaviour.txt`, `land-mend-evidence.txt`: rerecorded
  (`SDLC_RECORD_PROMPTS=1`) for R1's wording; `tests/test_prompts.py`'s `PROSE` names the new
  sentence, and its mend cases carry a behaviour problem, so the behaviour mends name one.

## Work order

1. **The mend names its problems (R1).** `mend.md`'s `evidence` part takes `${problems}`,
   `PROMPT_PARTS` follows, the three branches filter `state["problems"]` by the reply's path.
   Golden prompts rerecorded. Shippable alone.
2. **One exit rule (R11).** Both patterns, the pin, the findings case.
3. **Reading the stream (R2, R3).** Fixture, `session_calls()`, `ECHO_EXIT_RE`. Pure, portable.
4. **The record (R4, R5, R6, R10).** Path, render, read back, write vouched from `cmd_agent()`;
   `RECORD_GLOBS`; fallback when it can't be written; the fake `claude` streams its calls.
5. **One judge (R7, R8, R9).** `evidence_problems()`, the four call sites moved to it.
6. **The prompts and docs (R12).** Agents cite; README, AGENTS.md, the build skill.

## Tests

All in `tests/test_evidence_record.py` unless named:
- R1 `test_the_evidence_mend_names_each_problem`; `tests/test_prompts.py` (golden, file shape).
- R2 `test_session_calls_reads_a_real_stream` (portable), `test_session_calls_reads_text_blocks`
  (portable), `test_session_calls_without_a_stream_is_none`.
- R3 `test_an_echoed_exit_is_the_command_s_own`.
- R4 `test_each_run_appends_a_vouched_record`, `test_the_record_round_trips` (portable),
  `test_the_record_holds_no_refused_line`.
- R5 `test_an_edited_record_is_not_read`.
- R6 `test_a_failed_record_files_the_reply_and_falls_back`.
- R7 `test_read_evidence_has_one_caller`, `test_a_typed_exit_never_passes`,
  `test_a_command_never_run_is_named`, `test_a_behaviour_check_s_red_is_not_a_stop`.
- R8 `test_a_citation_matches_whole_commands_and_the_last_run_wins`.
- R9 `test_without_a_record_the_old_rules_apply`; `tests/test_evidence_headings.py` and
  `tests/test_factory_depth.py` unchanged.
- R10 `test_evidence_records_are_no_round_report_or_review`.
- R11 `tests/test_modules.py::test_the_exit_rule_is_one_rule`,
  `tests/test_findings.py::test_an_exit_with_a_note_is_evidence`.
- R12 `test_the_evidence_prompts_ask_for_citations`.

## Rollback

`git revert` undoes the code, prompts and docs. It doesn't undo the records ledger's lines in the
git common dir (`sdlc-factory-records.jsonl`) for `build/*.evidence.md` records written by runs
in the meantime: harmless, since no reverted reader looks for them, and the ledger is never
rewritten. Records already committed in a landed change's folder are removed with it at close. A
run in flight across a revert falls back to the old rules, which is what a revert means.
