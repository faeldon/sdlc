---
id: 241
slug: requirements-the-factory-checks
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 241 — A factory requirement is only what the factory can check unattended · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `MOVE_ANSWER_RE`, `move_answers()` (its `by` argument,
  so `cmd_move()` names autopilot's answer with the same matcher), the spec readers
  (`requirement_items()`, `move_spec()`), `cmd_move()` with its `@command`, `move` in
  `PAUSES`, `STEPS` and `HELP_ORDER`, `AUTOPILOT_MOVES` and its refusal in `autopilot_answer()`,
  and `decided` refused while `verdicts` names `move` (beside the `upgrade`/`spec` check in the
  task builder). Reuses `read_ledger()`, `upgrade_answer()`'s shape, `find_change()`,
  `change_tier()`, `run_state.loop_state()` as `cmd_upgrade()` does.
- `plugins/factory/scripts/run_state.py`: `loop_state()` names `move` (after `decide`, before
  `upgrade` and every build step) and stops `rerun` on a move the spec can't place (R10);
  `early_stop()` drops `- UNTESTABLE:` lines for a moved requirement (R16), reading
  `requirement_items()` itself: `tests/test_modules.py` puts a function only `run_state.py`
  calls in `run_state.py`, so there is no separate `moved_requirements()`.
- `plugins/factory/scripts/autopilot.py`: `build_step()` holds `move` with `AUTOPILOT_MOVES`.
- `scripts/factory_records.py`: its `PAUSES` copy gains `move`.
- `plugins/factory/agents/spec-writer.md`: R1's bullet and the process doc in *What you're given*.
- `plugins/factory/agents/builder.md`: R7's round-1 paragraph and example.
- `plugins/factory/prompts/spec.md`: the `recheck` part names four items.
- `plugins/factory/skills/build/SKILL.md`, `plugins/factory/skills/spec/SKILL.md`: the fourth
  draft-check item; build's `decide` paragraph for a move answer, the `move` step, Step 1's file
  list, the `allowed-tools` rule.
- `plugins/factory/README.md`: Stop early, the states table's `move` row, *Decisions that are
  yours*.
- `guide/process.md`, `defaults/SDLC.md`, `.sdlc/SDLC.md`: the *Checks only a person runs* slot,
  its prompt and this repo's answer; `.sdlc/setup.json` by `sdlc.py record`.
- `skills/spec/SKILL.md`, `templates/spec.md`: R6's line.
- `AGENTS.md`: the factory map names `move` beside `upgrade`, and autopilot never moving a
  requirement, so the map stays true.
- Tests: `tests/test_factory_loop.py` (R8–R13, R16), `tests/test_autopilot.py` (R15),
  `tests/test_defaults.py` (R3), and `tests/prompts/spec-recheck.txt`, the rendered `spec`
  recheck text `tests/test_prompts.py` compares.
- `.sdlc/work/241-requirements-the-factory-checks/checks.md` (new): R1, R2, R6, R7, R14, R18.

## Work order

1. **The ledger reading (R8).** `MOVE_ANSWER_RE`, `move_answers()`; test first.
2. **The spec reading and `verdicts` (R9, R10, R16).** `requirement_items()` parses
   `## Requirements` into items (prefix, id, lines, moved); `loop_state()` names `move` or stops;
   `early_stop()` filters moved ones. `PAUSES`/`STEPS` in both files and the README row, so the
   STEPS/table test stays green.
3. **`factory.py move` (R11, R12).** The edit and its refusals; byte-for-byte fixture test.
4. **`decided` waits (R13).** One clause beside the upgrade refusal.
5. **Autopilot (R15).** `AUTOPILOT_MOVES`, `autopilot_answer()`, `build_step()`.
6. **The skill and README (R14, R18).** Build skill steps and rule; README.
7. **The writing rule (R1, R2, R6, R7).** Spec-writer, both skills' draft check, the prompt part,
   core spec skill and template note, builder paragraph.
8. **The guide slot (R3–R5).** Guide block, defaults prompt, this repo's answer, new test, then
   `sdlc.py record`.
9. **`checks.md`** for R1, R2, R6, R7, R14, R18.

## Tests

- R3: `test_the_process_guide_has_a_slot_for_checks_only_a_person_runs`, plus the existing
  `test_every_prompt_sits_in_a_guide_slot`.
- R4: `test_this_repos_answers_are_guide_keys`, `test_this_repos_answers_restate_no_guide_block`.
- R5: the drift check in `./check.sh`.
- R8: `test_only_the_persons_answer_moves_a_requirement`.
- R9: `test_a_decided_move_names_the_move_step`; the STEPS/table test and the `PAUSES` pin.
- R10: `test_a_move_the_spec_cannot_place_stops`.
- R11: `test_move_edits_the_spec_exactly`.
- R12: `test_move_refuses_and_writes_nothing`.
- R13: `test_decided_waits_for_the_move`.
- R14: `tests/test_skills.py` (rules) and a `checks.md` section.
- R15: `test_autopilot_never_moves_a_requirement`.
- R16: `test_an_untestable_line_for_a_moved_requirement_stops_nothing`.
- R17: the two existing untestable tests, unchanged.
- R1, R2, R6, R7, R18: `checks.md` sections (greps).

## Rollback

`git revert` undoes everything in the repo. Not covered: a host that already ran setup after the
release keeps the new *Checks only a person runs* block as its own text, which nothing requires;
its next setup calls it the host's and proposes nothing. After reverting, rerun
`uv run --quiet --script scripts/sdlc.py record` so `.sdlc/setup.json` matches. A spec a `move`
already edited in some host's change stays edited, as the person's answered move; it's plain
prose and nothing reads it once this is reverted.
