---
id: 292
slug: evidence-module
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 292 — The factory's evidence check has a module of its own · plan

> Written after reading `factory.py`'s two evidence blocks (2270–2845, 6698–6785), the three words
> at 354–360, every reader of a moved name (a scan of `factory.<name>` and bare uses across
> `plugins/` and `tests/`), `landing.py`'s loader and `tests/test_modules.py`.

## Files to change

- `plugins/factory/scripts/evidence.py` (new): the R1 names, moved verbatim; `vouched`, `_vouch`,
  `_placeholders` and `_own_folder` read as `factory.<name>`; a docstring holding the rules (R9).
- `plugins/factory/scripts/factory.py`: the two blocks and the three words removed; `_Names`
  moved up beside the imports and `_load_evidence()` / `evidence = _load_evidence()` placed where
  `EVIDENCE` stood (before `MEND_MARKERS`, the one load-time reader); callers become
  `evidence.<name>`: `_claude()` (`session_calls`), `holds()` (`EVIDENCE`), `_mend_prompt()`
  (`RUNS_THE_CHANGE` ×2), `MEND_MARKERS` (the eight wordings), `cmd_agent()`'s record step
  (`EVIDENCE_ROLES`, `evidence_record`, `_record_evidence`) and its docstring's names. The locals
  named `evidence` in `finding_section()` and `on_paths()` become `cited` and `said`.
- `plugins/factory/scripts/landing.py`: `factory.evidence_problems` (×2), `factory.evidence_record`,
  `factory.UNRECORDED`, `factory.RUNS_THE_CHANGE` → `factory.evidence.<name>`.
- `plugins/factory/scripts/run_state.py`: `factory.evidence_problems` (×2),
  `factory.RUNS_THE_CHANGE` → `factory.evidence.<name>`.
- `tests/test_modules.py`: `EVIDENCE_PY`, `EVIDENCE_NAMES`, the `evidence` entry in `PAIRS` (and
  `EVIDENCE_PY` among every factory pair's siblings), in the three parametrized lists, the bound
  assertion, `test_the_evidence_lives_in_evidence`, `test_evidence_reaches_only_its_named_factory_names`,
  `test_the_evidence_docstring_holds_the_rules`, `test_the_docs_point_to_the_evidence_module`, and
  the 244 R11 pin reading `EVIDENCE_PY`.
- `tests/test_evidence_record.py`: `factory.<moved>` → `factory.evidence.<moved>`; new
  `test_the_mend_markers_are_the_evidence_wordings`.
- `tests/factory_helpers.py`, `tests/test_factory_agent.py`, `tests/test_land.py`,
  `tests/train_driver.py`: references only.
- `tests/test_windows.py`: `evidence.py` in `SCRIPTS`.
- `plugins/factory/README.md`: *Shown, not said* shrunk to what a person acts on, pointing to
  `scripts/evidence.py`; a paragraph on the module in the closing section.
- `AGENTS.md`: the factory paragraph's evidence sentence names `plugins/factory/scripts/evidence.py`
  and `evidence_problems()` alone, keeping the run's rules (mend, reask, `hand`).

Reused, not re-derived: `_Names` (the live binding), `landing.py`'s loader shape, the ledger's
`vouched()`/`_vouch()`, `_placeholders()`, `_own_folder()`.

## Work order

1. **The move (R1–R5, R7, R8).** Red: the `test_modules.py` entries and the new R4 test, with
   `evidence.py` missing, fail. Green: create the module from the two blocks, load it early, point
   every caller at it, and rewrite the tests' references. The move is one slice: no half of it
   leaves a working tree. Run `tests/test_modules.py`, `tests/test_evidence_record.py`,
   `tests/test_windows.py` by name, then the files whose references changed.
2. **The mend reads the module (R6).** Red: `test_the_mend_markers_are_the_evidence_wordings`
   checked against a `MEND_MARKERS` holding a copy fails; with slice 1 it reads the module's
   objects. (Written in slice 1's red, so it is seen failing while the module is missing.)
3. **The docstring is the contract (R9).** Red: the docstring test against a module docstring
   that doesn't yet hold the rules. Green: the docstring.
4. **The docs point to it (R10).** Red: the docs test against today's README and AGENTS.md, which
   name `session_calls()`, `command_parts()` and `unrecorded()`. Green: the doc edits.

## Tests

- R1: `test_the_named_code_lives_in_its_module[evidence]`, `test_the_evidence_lives_in_evidence`.
- R2: `test_the_modules_are_loaded_by_path[evidence]`, `test_the_modules_are_bound_live`,
  `test_the_modules_read_nothing_while_loading[evidence]`,
  `test_the_factory_never_loads_sdlc_py[evidence.py]`.
- R3: `test_the_line_between_script_and_module_holds[evidence]`.
- R4: `test_evidence_reaches_only_its_named_factory_names`.
- R5: every test in `tests/test_evidence_record.py`, unchanged but for references; the moved
  references in the other test files.
- R6: `test_the_mend_markers_are_the_evidence_wordings`.
- R7: `test_the_exit_rule_is_one_rule`, `test_every_shared_name_is_the_factorys`.
- R8: `tests/test_windows.py`'s per-script cases `[evidence.py]`.
- R9: `test_the_evidence_docstring_holds_the_rules`.
- R10: `test_the_docs_point_to_the_evidence_module`.
- R11: the base collects 4843; the change adds `[evidence]` cases (named code, line, loaded by
  path, read nothing, never loads sdlc — 5), the Windows `[evidence.py]` cases, and the five new
  tests; nothing removed. Checked by the gate's run and `--collect-only`.

## As built

- The move is verbatim but for `factory.` before the four names R4 allows, and one rewrap:
  `_note_unrecorded()`'s nested `_placeholders(_own_folder(...))` call, once prefixed, ran past
  100 columns, so its inner value is now a local (`said`) first. Same calls, same order.
- `landing.py`'s, `run_state.py`'s and the tests' references became `factory.evidence.<name>`;
  ruff format rewrapped the lines that grew.
- `EVIDENCE_PY` joined the siblings of the `landing`, `run_state` and `autopilot` pairs in
  `PAIRS`, so a `factory.py` function the evidence module also calls never reads as one only
  that sibling calls.
- AGENTS.md's factory paragraph no longer names `runs/unrecorded` or `session_calls()`; both are
  in the docstring.
- R11: the gate ran 4826 passed + 30 skipped = 4856, the base's 4843 plus 13: five `[evidence]`
  parametrizations, three Windows `[evidence.py]` cases, and five new tests.

## Rollback

`git revert` of the change's commit undoes all of it: the module, the callers, the tests and the
docs. Nothing is written outside the repo, no record format or wording changes, and evidence
records already written read the same either way.
