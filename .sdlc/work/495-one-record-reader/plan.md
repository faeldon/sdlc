---
id: 495
slug: one-record-reader
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 495 — One reader of a factory run's records, loaded by both scripts, in place of pinned copies · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

What the code holds today, read with an AST pass over the seven factory files against
`scripts/factory_records.py` (docstrings dropped, `factory.<name>` read as `<name>` in the bound
modules):

- 223 top-level names are defined on both sides. 209 are the same definition and move: 201 in
  `factory.py`, `TRAIN_RUN_LOCK`, `TRAIN_STATE` and `landed_tip()` in `landing.py`, `RISK_OTHER`,
  `change_risk()` and `review_debt()` in `autopilot.py`, `read_park()` in `parking.py`, `held()`
  and `held_approves()` in `holding.py`.
- Five more have the same value or the same rule written another way, and move too:
  `BEFORE_BUILD_ANSWERS` (factory's is built from `BEFORE_BUILD_OPTIONS`; its options are then
  built from the module's answers, so the two can't drift), `SEED_ENTRY` and `SEED_OPENED` (a
  tuple assignment beside `SEED_SHOWN`, which stays), `URGENT_AFTER` (`GATE_TIMEOUT`, 30 minutes
  both) and `newest_round()` (factory's calls `build_round()`, the module's inlines it).
  `queue_order()` reads `URGENT_AFTER`, so it moves with it.
- Nine stay apart, each in `KEPT_APART`: `_terms` (another parameter), `landing` (factory's
  binding of `landing.py`, the module's function), `autopilot.py`'s `_whole` (`> 0`; factory's own
  `_whole` is the module's and moves), `landing.py`'s `gate_kind`, `look_mark`, `resolved_files`
  and `shown_items`, `evidence.py`'s `REPLY_RE` and `parking.py`'s `capped_park` (the
  differences the spec names).

Files:

- `scripts/factory_records.py` → `scripts/run_records.py` by `git mv`; its docstring says it is
  the one reader; each "a copy of `factory.py`'s …, pinned" sentence goes from the moved names'
  docstrings. No code changes.
- `scripts/sdlc.py`: `_load_factory_records()` → `_load_run_records()`, binding `run_records`;
  every `factory_records.` read renamed. `scripts/board.py`, `closing.py`, `retro.py`,
  `metrics.py`: the rename.
- `plugins/factory/scripts/factory.py`: `FACTORY_ROOT`, `_plugin()` and `sdlc_path()` move to the
  top; a `_load_run_records()` beside `_load_evidence()` that loads `run_records.py` from beside
  the `sdlc.py` `sdlc_path()` names, or prints `factory.py can't read a run's records: <why>` and
  exits 1. The moved definitions are deleted, and each read of one becomes `run_records.<name>`
  (scope-aware: a local of the same name is left alone). The docstring says every command loads
  it through `sdlc_path()`.
- `landing.py`, `autopilot.py`, `parking.py`, `holding.py`: the moved definitions deleted; each
  `factory.<name>` and bare read of a moved name becomes `factory.run_records.<name>`. Their
  "kept a copy, pinned" comments go. `run_state.py` and `evidence.py`: only reads that go through
  `factory.<moved>` change.
- `tests/test_modules.py`: `RECORDS_PY`; `test_run_records_is_pure_and_loaded_twice` (R2, R3),
  `test_the_factory_refuses_without_its_own_sdlc` (R4), `test_no_record_reader_is_defined_twice`
  with `KEPT_APART` (R5), `test_every_bound_record_name_exists` (R6); the six pin tests of R7
  removed; the module-name sets (`LANDING_NAMES`, `AUTOPILOT_NAMES`, `PARKING_NAMES`,
  `HOLDING_NAMES`) lose the moved names; behaviour pins that compared a moved name with itself go,
  and those of a kept pair or a differently named copy stay.
- Every other test file: `factory_records` → `run_records`, and `factory.<moved>` (or
  `factory.landing.<moved>` and the rest) → `factory.run_records.<moved>`. No expected value
  changes.
- `tests/round_gate.py`: the module's path and reason.
- Docs: AGENTS.md (*Modules loaded by path*, *The factory*, the board and close paragraphs that
  name the module), `docs/REFERENCE.md`'s autopilot band line, `plugins/factory/README.md`.
- `.sdlc/work/495-one-record-reader/checks.md` (new): R1, R7, R9, R10.

## Work order

1. **The rename.** `git mv`, then `factory_records` → `run_records` in scripts, tests (not
   `tests/fixtures/`), docs and the factory's files. The suite's record tests pass unchanged in
   what they assert; the R1 check passes.
2. **The factory loads the one module.** Move `FACTORY_ROOT`, `_plugin()`, `sdlc_path()` to the
   top, add the loader and its refusal. R4's test red first (the copy runs `config` and exits 0),
   then green. R3's half of `test_run_records_is_pure_and_loaded_twice`.
3. **The move.** A script deletes the moved definitions and rewrites their reads in the factory's
   files and the tests; `ruff format`, then hand fixes (`# fmt: skip` lines, comments above a
   deleted definition, the five value-equal names). R5's and R6's tests, each shown first to catch
   a sample; the R7 pins removed; the suites of R8 run.
4. **Docs and docstrings.** R9, R10, the lists the docs restate; `checks.md`.

### Where the build went past this plan

- **Comments.** Deleting a definition deleted the comment block above it. Where the module had no
  comment for the name, or only "a copy of `factory.py`'s, pinned", the factory's comment moved
  onto the module's definition (56 names). Nine names that stay in `factory.py` shared a comment
  with a moved one, so each got a comment of its own back: `RUN_RE`, `AUTOPILOT_RUN_ENV`,
  `ENTRY_END_RE`, `REASK`, `REPORT_KINDS`, `WORDS_RE`, `SPEC_QUESTIONS`, and `SUPERVISOR_LOCK`
  with the supervisor ledger's section header. A docstring of a moved name loses its "a copy,
  pinned" sentence. A differently named copy keeps it (`placeholders()` beside `_placeholders()`,
  `unbuilt()`, `patch_reading()`), and so does a kept pair.
- **`BEFORE_BUILD_OPTIONS`** is built from `run_records.BEFORE_BUILD_ANSWERS`, so the options
  `decisions` offers can't drift from the words the module reads as settled.
- **`landing.py`'s tick** reads `records = factory.run_records` once, so its expression stays on
  one line, the line `tests/test_ship_ledger.py` reads from the source.
- **Self-comparisons in the tests.** The rewrite turned each pin of a moved name into the module
  compared with itself. Each one went (`tests/test_board.py`, `test_hand_gate.py`,
  `test_metrics.py`, `test_records_ledger.py`, `test_train.py`, `test_autopilot.py`,
  `test_factory_docs.py`, `test_factory_decisions.py`, and `test_modules.py`'s read-unrun,
  instruction, sub-lines, reconsider and park-reader pins). Where a test also checked behaviour,
  the behaviour stayed. A test parametrized over `[factory, records]` now runs on the module
  alone (`tests/test_gate_queue.py`, `tests/test_machine.py`). `test_landed_tip_is_the_factorys`
  became `test_landed_tip_reads_a_put_back_tip`, and `newest_round()` is checked against fixed
  rounds.
- **491's `machine_pool.py` (patch rounds 1 and 2).** 491 landed after this build and moved ten
  of the factory's functions, the ones this change folds, into `machine_pool.py`: `_whole`,
  `gate_turns`, `queue_order`, `read_hold`, `read_ticket`, `read_urgent`, `slot_pick`,
  `slot_range`, `step_weight` and `take_plan`. On the base they are copies of `run_records.py`'s.
  They are deleted there, and `machine_pool.py` and `factory.py` read them as
  `factory.run_records.<name>` / `run_records.<name>`. Their fuller docstrings moved onto the
  module's definitions, without the "pinned by a test" sentence. `machine_pool.py` is in
  `FACTORY_SIDE`, so R5's test scans it, and the ten leave `test_modules.py`'s `MACHINE_NAMES`.
  The two-copy tests in `test_machine.py` and `test_gate_queue.py` run on the module alone. The
  weight-copies pin and the queue-copies pin went; the queue one became a table of which tickets
  read.

## Tests

- R1: `checks.md` § *The old name is gone*.
- R2, R3: `test_run_records_is_pure_and_loaded_twice`.
- R4: `test_the_factory_refuses_without_its_own_sdlc` (portable).
- R5: `test_no_record_reader_is_defined_twice`, with a sample source that defines a module name.
- R6: `test_every_bound_record_name_exists`, with a sample source that reads a made-up name.
- R7: `checks.md` § *The copy pins are gone*.
- R8: the named suites, through the gate.
- R9: `checks.md` § *The docstrings name the one reader*.
- R10: `checks.md` § *The map names the one reader*.

## Rollback

`git revert` of the change's commit undoes all of it: no record's format changes, nothing is
written outside the repo, and a run folder written after it reads the same before it. A release
that shipped it is undone by the next release; installs at one version keep working either way.
