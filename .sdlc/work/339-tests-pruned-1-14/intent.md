---
id: 339
slug: tests-pruned-1-14
tier: 2
impact: none
stage: shipped
created: 2026-12-11
opened: 2026-12-11T11:47Z
updated: 2026-12-12
shipped: 2026-12-12
idea: 2026-12-11-7
depends_on: [337]
serves: [O5]
origin: self
---

# 339 — The slow and drifted tests are pruned again

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Seed 2026-12-11-7, from the retrospective of 2026-12-11's pruning pass, and milestone M24
("the pruning pass has looked at the slow and drifted tests"). The suite has grown from 67,790 to
79,390 test lines since the last retrospective, and 310's pruning (1.14.0) has drifted again.

**Slow tests.** Six take 25 to 38 seconds against a median of 0.1 (5,514 tests, 4,983 seconds in
all, from `retro.test_times`):

- `test_train::test_the_step_memos_change_no_step` (38 s)
- `test_train_run_cancels_between_steps` (30 s)
- `test_retro::test_the_architecture_block_stays_small_however_large_the_repo` (28 s)
- `test_unchanged_checks_run_as_stacked_without_a_stop` (27 s)
- `test_a_register_only_move_lands_with_no_new_gate` (26.5 s)
- `test_each_landing_step_opens_one_memo_for_its_call` (25 s)

Every one of them runs at the landing tip, and the four train and landing ones are picked by most
round gates on a change to `factory.py`, so they sit on every factory change's critical path.

**Drifted test files.** Ten have not changed while the code they load moved under them
(`retro`'s `tests.drifted`, over the last 30 changes): `test_findings.py` (since 305, 19 later
changes), `test_factory_seed.py` (303, 17), `test_factory_depth.py` (308, 15),
`test_board_browser.py` (305, 11), `factory_helpers.py`, `test_archive.py` and
`test_records_ledger.py` (310, 8 each), `test_factory.py` (321, 7), `test_base_ci.py` and
`test_work_folder.py` (312, 6 each). A drifted file may still be right, test what no longer
exists, or test it through a path the code no longer takes.

## Outcome

- Each of the six slow tests runs under a line the spec sets (310 used 30 s for the train's), or
  the change's notes say why it can't, with no loss of what it proves: the requirement or contract
  each test cites still has a test that fails without it.
- Each of the ten drifted files is read against the code it loads, and each test in it is kept,
  rewritten, merged or deleted, with the reason in the change's notes. A deleted test names the
  test that still covers what it proved, or why nothing needs to.
- `retro`'s `tests` block reads the result: the slow list shorter, the drifted files no longer
  drifted (each touched or confirmed), and the suite's total time before and after in the notes.
- `./check.sh` is green, and no `portable` mark is lost.
- **Moves O5:** the gate costs less machine time, on every round and every landing.

## Affected

- **Area:** the test suite
- **Files & components:** `tests/test_train.py`, `tests/test_retro.py`, `tests/test_land.py` (or
  wherever the landing tests above live), the ten drifted files, `tests/factory_helpers.py`,
  `tests/conftest.py` if a shared fixture is the fix
- **Downstream:** every gate, round and landing; `retro`'s `tests` block
- **Contracts:** the suite's shape (`tests/test_suite_shape.py`); every test that pins a contract
  (`test_modules.py`, `test_windows.py`, `test_nothing_local.py`) keeps pinning it; `portable`
  marks for CI's Windows job

## Constraints

- No code under `scripts/` or `plugins/` changes, unless a test is slow because the code is, and
  then only behind the spec's say-so.
- No test is deleted without naming what still covers it.
- No contract test is weakened to make it faster.

## Open questions

- ~~What line should a slow test sit under: 310's 30 s, the old 15 s, or a share of the suite?~~ Resolved: 10 s, run alone and serially (spec R1).
- ~~336 (the round selector) and the hold module seed (2026-12-11-10) also touch `tests/test_round_tests.py` and `tests/test_factory.py`: should this change wait for them, or leave `test_factory.py` to the hold module's split?~~ Resolved: no wait on 336; held on 337 by the person's answer; `test_factory.py` stays in scope (spec R3).
- ~~Is `test_the_architecture_block_stays_small_however_large_the_repo` slow because it builds a large repo it needn't, or because `retro`'s architecture read is slow, which is code, not test?~~ Resolved: the test is the likelier cause; it calls `_architecture()` directly, and a slow read goes under `## Over the line` (spec Design).
