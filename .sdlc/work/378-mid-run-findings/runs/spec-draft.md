---
id: 378
slug: mid-run-findings
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 378 — Mid-run findings and directions as a native part of the factory · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-14-28, 2026-12-10-14

**A person's words while a session runs**

R1. `factory.py tell <NNN> --to direction` reads the person's words from `runs/tell.md` in the change's folder and appends `- [x] R<n> (person, direction): <words>` to `decisions.md`. `<n>` is one past the highest `R` already there, and the command writes a `# Decisions` heading first when the file doesn't exist. It then removes `runs/tell.md`. It refuses, writing nothing, for these cases: a change not at `stage: build`, a missing or empty `runs/tell.md`, words over more than one line, or an `R` id that would clash. `test_tell_appends_a_direction_and_removes_the_words_file` and `test_tell_refuses_outside_build` (`tests/test_factory_decisions.py`) fail without it.

R2. Before `tell` writes `decisions.md`, it appends a "person's write" row to the records ledger: `{"change", "record": "decisions.md", "from": <sha256 of the text it read, or "missing">, "sha256": <sha256 of the text it writes>}`. `vouched()` and `vouched_text()` never read that row as a vouch for any record, and `recorded_closes()` and `factory_records.py`'s ledger readers skip it. `test_a_persons_write_row_vouches_no_record` (`tests/test_factory_edits.py`) fails if a row with `from` makes `vouched()` true for `decisions.md`.

R3. `session_edits()` doesn't count a change to `decisions.md` as the agent's edit when every step from the session's `before` text to the text now is a person's write row for this change. The rows must link up, each row's `from` being the previous row's `sha256`. The other `WATCHED` files, and any other change to `decisions.md`, are judged as before. `tests/test_factory_edits.py` fails without each of these:
- `test_a_direction_told_mid_session_is_no_agent_edit`: `tell` runs between the session's `before` and its end, and no `runs/edited.md` is written.
- `test_an_agent_edit_before_a_told_direction_still_stops`: an unvouched edit, then `tell`.
- `test_an_agent_edit_after_a_told_direction_still_stops`: `tell`, then an unvouched edit.
- `test_two_told_lines_in_one_session_chain`: two `tell` writes in one session.

R4. `agent` gives every `claude` session it starts `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), and `tell` refuses, writing nothing, while that variable is set. `child_env()` strips it from every host command. `test_an_agent_session_is_marked_and_tell_refuses_inside_one` (`tests/test_factory_agent.py`) and `test_child_env_strips_the_agent_session_marker` (`tests/test_factory.py`) fail without it.

R5. A direction written by `tell` while a builder or reviewer session is running reaches the builder at its next builder step, as one written between steps does today. It goes into `verdicts`' `directing` once the session ends, and `next` is never `stop` because of it. `test_a_direction_told_during_a_review_reads_as_direct_not_stop` (`tests/test_factory_loop.py`) fails without it.

**Findings**

R6. A `- FINDING: <text>` line in any reply `raised_decisions()` reads (a builder report, a reviewer's or behaviour check's reply, `verified.md`) is a finding. It is read the way `- DECISION:` lines are read: continuation lines folded in (`question_lines()`), indented, or wrapped in one pair of backticks (`unwrapped()`). `decisions` files each finding once, by text, as `- [ ] D<n> (<source>, finding): <text>`. A finding is never filed as a re-raise and never listed in `reraised`. `test_findings_are_filed_once_in_every_shape` (`tests/test_factory_decisions.py`) fails without it. Its cases are a bare line, a continued line, a backticked line and an indented line, each from a builder report and from a review.

R7. `LEDGER_RE` reads `finding` as a fourth kind beside `blocking`, `default` and `look`, in `factory.py` and in `factory_records.py`'s copy (`test_every_shared_name_is_the_factorys`). An open finding is never `pending`, `assumed`, uncarried, unbuilt or a reason, and so never names `decide` or stops a run. Readers that sort open lines into those groups leave findings out:
- `read_ledger()` and `loop_state()`.
- `factory_records.reading()`, `card_reading()` and `open_ledger()`, which today put any non-default open line under `blocking` or `assumed`.

`test_an_open_finding_stops_nothing` (`tests/test_factory_loop.py`) and `test_a_finding_is_neither_pending_nor_assumed_in_any_reader` (`tests/test_board.py`) fail without it.

R8. `verdicts` prints `findings`, each open finding line as `{"id", "source", "text"}`, whatever its `next`. `test_verdicts_lists_open_findings_beside_any_step` (`tests/test_factory_loop.py`) fails without it.

R9. `factory_records.reading()` and `card_reading()` give `findings`, the open finding lines. `needs_of()` adds `read finding D<n>` for each one at `build` (stopped or not) and at `test` (READY or ESCALATE), so `column()` puts the card in Needs you and `answered()` is false while one is open. `test_an_open_finding_is_a_need_at_build_and_test` (`tests/test_sdlc.py`) fails without it.

R10. A finding is cleared by being ticked with ` → decided: <words>` by the person, and never by an agent or autopilot. At `build` this is done by `tell <NNN> --to D<n>`, which ticks that one open finding line with the words from `runs/tell.md` under R2's person's-write row. It refuses an id that isn't an open finding. At `test` it is done by `/sdlc-factory:decide`, whose `ask` lists open findings as items (`kind: finding`). `answer --by autopilot` refuses a finding line. `test_tell_ticks_an_open_finding_and_refuses_any_other_line` (`tests/test_factory_decisions.py`), `test_ask_lists_open_findings` (`tests/test_factory_decisions.py`) and `test_autopilot_never_answers_a_finding` (`tests/test_autopilot.py`) fail without it.

**The spec amendment**

R11. `AMEND_ANSWER_RE` (`^add a requirement:\s*(\S.*?)\s*$`, case-insensitive, read on the answer before any ` @ <version>`) marks a blocking line the person decided as an amendment. `amend_answers(ledger, by)` mirrors `move_answers()`. In `loop_state()`, an amendment whose requirement isn't in `spec.md` yet sets `amending` (`{"decision", "words"}`) at Tier 2 with no decision. `next` is then `amend`, after `move` and before `upgrade`. A spec with no `## Requirements` items is a stop, as `_moves()`' unplaceable moves are. `test_a_decided_amendment_names_the_amend_step` and `test_only_the_persons_answer_amends_the_spec` (`tests/test_factory_loop.py`) fail without it.

R12. `factory.py amend <NNN>` makes one fixed edit of `spec.md` (`amend_spec()`). It inserts `R<k>. <words> (added by D<n>)` right after the last item in `## Requirements` (`requirement_items()`'s last `end`), using that item's list marker, with `<k>` one past the highest requirement number. It edits no other line and commits nothing. A rerun finds the `(added by D<n>)` item and amends nothing. It refuses unless `verdicts` names `amend`, and also refuses a Tier 1 change and a line autopilot decided. `test_amend_adds_one_numbered_requirement_and_nothing_else`, `test_amend_rerun_adds_nothing` and `test_amend_refuses_autopilots_line_and_tier_1` (`tests/test_factory_loop.py`) fail without it.

R13. The builder's prompt for a direction, and the builder agent's own file, say the following. At Tier 2, a direction that asks for what no numbered requirement covers is raised as a blocking decision whose first option is `add a requirement: <the requirement, worded to be checkable>`. A direction that contradicts a requirement is still raised as a blocking decision, as now. Builder, reviewer and behaviour-check prompts say when to write a `- FINDING:` line: something the person should know now (wrong scope, a wrong premise in the spec) that stops nothing. `test_the_direction_part_offers_a_requirement_for_added_scope` and `test_every_raising_prompt_names_the_finding_line` (`tests/test_factory_docs.py`) fail without it.

**Autopilot**

R14. `hold_causes()` holds a change for each of these:
- an open finding line, as `a finding no person has seen: D<n>`;
- an amendment line autopilot decided, as `a requirement only the person adds: D<n>`.

`test_autopilot_holds_an_unseen_finding` and `test_autopilot_holds_its_own_amendment_answer` (`tests/test_autopilot.py`) fail without it.

**The build skill**

R15. The build skill's *Words for a running change* writes the person's words with `Write` to `runs/tell.md` and runs `factory.py tell <NNN> --to direction`. It never uses `Edit` on `decisions.md` for a direction. Its step 2 does three new things:
- It reports each `findings` id the first time a reading lists it, naming the change, its source and its text, without stopping the run.
- It records the person's words on a finding with `tell <NNN> --to D<n>`.
- It handles an `amend` step: `factory.py amend <NNN> && factory.py agent <NNN> --task decided --decision <D>`.

A `decide` answer that adds a requirement is written starting with exactly `add a requirement:`. Each new command has a `Bash(...)` rule written exactly as it runs. `test_skills.py`'s rule tests, `test_the_build_skill_tells_directions_through_the_script` and `test_the_build_skill_names_the_amend_step` (`tests/test_factory_docs.py`) fail without it.

R16. `amend` is in `STEPS` and in the factory README's step table, and `tell` and `amend` are in `docs/FEATURES.md` and `docs/PROCESS.md` (`tests/test_feature_map.py`, and the README table's own test), which fail without them.

**Docs and nits**

R17. The factory README and `docs/REFERENCE.md` describe four things. First, directions and how `tell` writes them mid-session without stopping the run. Second, findings: their line, who raises them, where they show and how the person clears them. Third, the amendment: its answer, its edit and that only the person's answer makes it. Fourth, autopilot's two new holds. `AGENTS.md`'s factory paragraph names `amend` beside `move` as the second fixed edit of an approved spec, and `tell` as the person's write. Check: `checks.md` section *Docs name directions, findings and the amendment*.

R18. (2026-12-14-28) `docs/REFERENCE.md` drops the clause "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers". Any `claude` below `COMMAND_SLOTS_FROM` already falls back. Check: `checks.md` section *REFERENCE drops the redundant version clause*.

R19. (2026-12-10-14) A test calls `build_preview(..., note=SHELL_UNKNOWN)` with an upgraded `start` whose `spec` runs past `PREVIEW_LINES` and asserts that the preview's last line is the note. It fails if the note goes in before the cut. `test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview` (`tests/test_factory_agent.py`).

## Design

**A person's write the guard can tell apart (R1–R5).** The guard stays as it is. No agent may change a `WATCHED` file, and `session_edits()` still compares each one before and after every session. What changes is that the person's own write now comes through the script and leaves a trail the guard can follow.

`tell` is the one writer:
1. It reads the words from `runs/tell.md`, which the skill writes with `Write`. The words never go on a command line, as the build skill already requires.
2. It reads `decisions.md` as it stands.
3. It appends the person's-write row to the records ledger (`_vouch_write()`, beside `_vouch()`, appended before the write as every vouch is).
4. It writes the new text and removes `runs/tell.md`.

When the session ends, `session_edits()` handles a changed `decisions.md` with `person_chain(root, folder, before_digest, now_digest)`. That function follows this change's rows from `before`'s digest by `from` → `sha256` until it reaches `now`'s digest, bounded by the number of rows.

This design never needs to know whether a session is running. `tell` is the same command between steps and mid-session, and it behaves the same with parallel reviewers, since each reviewer's `before` chains through the same rows.

An agent's `Edit` of the ledger breaks the chain wherever it falls:
- Before a `tell`: that row's `from` is the agent's text, which `before` can't reach.
- After a `tell`: `now` is no row's `sha256`.

So it is still a stop, with the same `runs/edited.md` and the same restore path.

The marker (R4) keeps an agent from running `tell` itself by accident. Like `AUTOPILOT_RUN_ENV`, it is a guard against an accident, not a boundary against a same-user process that unsets it on purpose. The evidence record would still show such a call.

`tell --to D<n>` (R10) reuses the same write and chain, but edits one open finding line in place instead of appending. A finding is the one line kind the person may answer mid-run.

**Findings (R6–R10, R14).** A finding is a fourth ledger kind and uses the ledger's existing machinery:
- Its own line in a reply: `- FINDING:`, read by a `FINDING_RE` beside `RAISED_RE`, through `question_lines()` and `unwrapped()`, so the shapes agents write (REVIEW.md, *A reader of what an agent writes*) are read from the start.
- A `D` id from `decisions`.
- An open box until the person ticks it.

It has no `[blocking|default]` tag because it asks for no answer. `raised_findings(folder)` reads the same sources as `raised_decisions()`. `cmd_decisions()` files each new text once, after the decisions it files, and never through `reraise_of()`: a finding the person has seen and an agent raises again is already in the ledger by its text, so nothing new is filed.

The supervisor reports each finding the first time `verdicts` lists it. Nothing in the loop's `next` depends on findings, so a finding stops nothing (the intent's constraint).

Where a finding reaches the person:
- `needs_of()` lists `read finding D<n>`, which puts the card in Needs you on the board and under `/sdlc:status`'s *Needs you*. Both read `needs_of()`, so they can't disagree.
- `/sdlc-factory:decide` asks it at `test` the way it asks a look: `seen`, or the person's words.

On every way out a finding is either cleared by the person or no longer read:
- a run that goes on: `tell --to D<n>`;
- `stage: test`: `decide`;
- a restart: the line stays open in the same ledger, still shown;
- drop or ship: `needs_of()` returns early at `shipped` and `dropped`.

Autopilot can't tick a finding (R10), so an open finding there is by definition unseen, and `hold_causes()` holds on it.

**The amendment (R11–R13).** This is the counterpart of `move` and is built from its parts:
- `AMEND_ANSWER_RE` beside `MOVE_ANSWER_RE`;
- `amend_answers()` beside `move_answers()`;
- `_amends()` in `run_state.py` beside `_moves()`;
- an `amend` step beside `move`;
- `cmd_amend()` and `amend_spec()` beside `cmd_move()` and `move_spec()`.

The flow:
1. The person gives a direction.
2. The builder, told it, raises a blocking decision whose first option is `add a requirement: …`.
3. The person answers it in `decide`, and the ledger line is the record.
4. `verdicts` names `amend`.
5. `amend` writes the one line (`(added by D<n>)` both marks it done and links it to its record).
6. `decided` resumes the builder with the answer.

Reviewers already read `spec.md` as it stands each round, so the next review checks the new requirement with the rest. The amendment only adds: changing an existing requirement's words is a different edit. That case stays a blocking decision, then a `restart` or a new spec by hand. An agent never edits the spec: `amend` runs between sessions, only when `verdicts` names it, so `spec.md`'s guard never sees it.

**Files.**
- `plugins/factory/scripts/factory.py`: `tell`, `amend`, `_vouch_write()`, `person_chain()`, `FINDING_RE`, `raised_findings()`, `AMEND_ANSWER_RE`, `amend_answers()`, `amend_spec()`, `LEDGER_RE`, `AGENT_SESSION_ENV`, `child_env()`, `STEPS`, `cmd_answer()`'s refusal.
- `plugins/factory/scripts/run_state.py`: `findings`, `amending`, `_amends()`.
- `plugins/factory/scripts/autopilot.py`: `hold_causes()`.
- `scripts/factory_records.py`: `LEDGER_RE`, `reading()`, `card_reading()`, `open_ledger()`.
- `scripts/sdlc.py`: `needs_of()`.
- The build and decide skills.
- `plugins/factory/prompts/` (build, review, direct parts) and `plugins/factory/agents/builder.md` plus the reviewers' files.
- The factory README, `docs/REFERENCE.md`, `AGENTS.md`, `docs/FEATURES.md`, `docs/PROCESS.md`.
- `checks.md`, `tests/`.

`scripts/board.py` doesn't change: it gets the new need through `needs_of()` and the new field through `card_reading()`.

## Contracts touched

- **No agent edits an approved spec; `move` is the one fixed edit (AGENTS.md, factory paragraph).** `amend` becomes the second fixed edit, made on the same terms: the person's decided blocking line, named by `verdicts`, refused for autopilot's line and for Tier 1, run between sessions, commits nothing. This adds to the map; it doesn't loosen the rule, and AGENTS.md gets one clause saying so (R17). **Policy note for the person:** this makes a second sanctioned way to change an approved spec. If you want `move` to stay the only one, the amendment goes (see Alternatives).
- **`session_edits()`'s guard that no agent changes `decisions.md`, `spec.md` or `runs/unrecorded`.** It stays word for word for agents. The one difference is that a ledger change traced back to `before` through person's-write rows isn't an agent's. The rows can only come from the records ledger in the git common dir, through `tell`, which refuses inside an agent session. Everything about how a stop reads, restores and reruns is unchanged.
- **The records ledger's rows (`vouched()`, `_vouch()`, `recorded_closes()`; core's copies in `factory_records.py`, pinned).** A third row shape is added, as the `closes` row was, and every reader that matches whole rows ignores it (R2). Core never reads the new row.
- **The ledger's line shapes, which `factory_records.py` copies and tests pin.** These are extended, not redefined: one more kind in `LEDGER_RE`, its copy changed in the same commit, `test_every_shared_name_is_the_factorys` holding the two together.
- **Autopilot's holds and "it never … moves a requirement".** It now also never amends one, and holds the two new causes. `autopilot.py` is `[review] sensitive`, so it gets the deep review.
- **`needs_of()` is the one place the needs rules live.** The new need is added there alone; `status` and the board both read it.
- **Skills: narrow `allowed-tools`, one WAIT, words never on a command line.** `tell` reads its words from a file. Each new command has its exact rule. No WAIT moves: `tell` and `amend` run under the build's yes, as `move` does.
- **Windows.** `tell` writes with `newline="\n"` and reads with `encoding="utf-8"`. No new subprocess.

## Alternatives rejected

- **An inbox file the script moves into the ledger between sessions.** With parallel reviewers there is no "between": moving the inbox when one session ends changes `decisions.md` under another that is still running, and that is the same stop as today. It would also need a second file the agent can write, and its own guard.
- **The guard accepting any change that only appends `(person, direction)` lines.** An agent can append that line with `Edit` as easily as the skill can. It would turn the forgery the guard exists to stop into a direction the builder obeys.
- **Vouching `decisions.md`'s whole text after each `tell`.** This would launder an agent's edit made before the `tell`, since `tell` reads and re-vouches whatever stands. The `from` → `sha256` chain anchored at the session's own `before` doesn't.
- **A finding as a `- DECISION: [finding]` tag.** `RAISED_RE`'s readers, `reraise_of()` and the answer machinery all assume a decision asks for an answer. A line of its own keeps every one of them unchanged.
- **A finding that stops the run, or names `decide`.** The intent's constraint is that only blocking decisions stop.
- **An amendment that also rewrites a requirement.** That is an edit of what was approved, not an addition to it, and it has no record shape that `move`'s pattern covers. Left as a blocking decision, then a restart.
- **The supervisor amending on its own reading of a direction.** The constraint says never.
- **A board card change to show findings.** Not needed: the need text already reaches the card.

## Verification

- `./check.sh`: ruff, the format check and pytest all pass, and `claude plugin validate --strict` is clean.
- `uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_factory_docs.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py`: every test R1–R19 names passes.
- `uv run --quiet --script scripts/sdlc.py accept NNN`: the `checks.md` sections for R17 and R18 pass.
- The person's checks, each a paid run:
  - A real `/sdlc-factory:build` of a small Tier 2 change, with a direction given while a review round is running. Healthy: no stop, no `runs/edited.md`, and the builder's next step reports the direction.
  - A builder or reviewer writes a `- FINDING:` line. Healthy: the supervisor reports it at once, the card moves to Needs you, and `tell --to D<n>` clears it.
  - An `add a requirement:` answer. Healthy: `amend` adds one numbered line, and the next review names it.

