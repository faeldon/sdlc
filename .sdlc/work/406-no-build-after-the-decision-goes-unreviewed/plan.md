---
id: 406
slug: no-build-after-the-decision-goes-unreviewed
kind: plan
created: 2026-12-16
updated: 2026-12-16
---

# 406 — A build made after the approver's decision is never handed back unreviewed · plan

> Written by the builder after reading `_task_prompt()`, `cmd_agent()`, `run_state.loop_state()`,
> the build skill's `decide` step and the README's *Decisions* and *The loop's states*.

## Files to change

- `plugins/factory/scripts/factory.py`: in `_task_prompt()`'s `decided` branch, right after the
  `entry is None or not entry["decided"]` refusal, return a refusal string when
  `folder / "decision.md"` is a file. Its words come from `read_decision(folder)` (READY names
  `/sdlc:ship` first, ESCALATE `/sdlc-factory:build`, an unreadable one both). `cmd_agent()`
  already refuses on any string `_task()` returns, before hold, session or `claude`.
- `plugins/factory/scripts/run_state.py`: in `loop_state()`, after `unreviewed` is computed, add
  one problem when `decision.md` exists and `unreviewed`: names `build/round-<built>.md`, says it
  was written after `decision.md` with no gate or reviewer after it, and says `/sdlc:ship <NNN>`.
  Reuses `problems`' existing precedence, so the reading is `stop`, way `rerun`.
- `tests/test_factory_decisions.py`: R1/R2 (parametrized), R4, R7, R8 tests.
- `tests/test_factory_loop.py`: R5 (parametrized over stage and decision), R6 (#369).
- `plugins/factory/skills/build/SKILL.md`: a paragraph in the `decide` step (prose only).
- `plugins/factory/README.md`: a sentence beside **Default** in *Decisions*, and a paragraph
  under *The loop's states* table (the prose the spec allows instead of the `stop` row, whose
  stage column says `build` while this stop also reads at `test`).
- `.sdlc/work/406-…/checks.md` (new): R9 and R10's two checks.

## Work order

1. The refusal: R1/R2/R3/R8 tests red, then the guard in `_task_prompt()`; R4 and R7 tests.
2. The stop: R5 test red, then the problem in `loop_state()`; R6 (#369) test.
3. Docs: skill paragraph and README sentences, then `checks.md`, each check run.
4. Run the touched test files by name, then the full gate through `factory.py check 406`.

## Tests

- R1, R2: `test_decided_is_refused_once_a_decision_is_in[READY|ESCALATE|unreadable]`.
- R3: the existing `"isn't a decided line"` tests, unchanged.
- R4: `test_decided_runs_again_after_a_restart_archives_the_decision`.
- R5: `test_a_build_after_the_decision_stops_the_run[build|test × READY|ESCALATE]`.
- R6: `test_369_a_default_answered_after_ready_never_hands_back_unreviewed`.
- R7: `test_direct_is_refused_once_a_decision_is_in`.
- R8: `test_decided_is_refused_once_a_decision_is_in_under_autopilot`.
- R9, R10: `checks.md` sections.
- R11: `factory.py check 406` (the full `./check.sh`).

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, no record format changes, and
no state file is added. A run stopped by the new problem stays stopped until shipped by hand,
which is what the revert would leave too.
