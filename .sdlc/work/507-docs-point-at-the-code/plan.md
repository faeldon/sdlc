---
id: 507
slug: docs-point-at-the-code
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 507 — The docs point at the code's lists and rules instead of restating them · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `AGENTS.md`: the factory paragraph (195 lines, 351 to 545) becomes two, **The factory:
  `plugins/factory/`** and **Autopilot**, each at most 30 lines, keeping the boundaries the spec's
  Design lists and naming `run_state.py`; *Invariants the tests enforce* untouched (R1, R2, R6).
  Today only the factory paragraph runs past 30 lines, so it is the only one cut; the section drops
  from 500 lines to about 360.
- `plugins/factory/README.md`: `## Mechanism` gains `### What sdlc reads and writes of the
  factory's` (the list after "`sdlc` only reads", moved whole), a paragraph naming `run_state.py`
  and its docstring, and a sentence for each cut rule it doesn't yet say in its own words (R2, R3,
  R4); the folder tree under `## What it leaves in the change's folder` gains a line for each
  `run_records.py` path constant under `runs/` or `build/` it leaves out (`runs/mended`,
  `runs/mend-causes`, `runs/autopilot.md`, `runs/land-step.md`, `runs/land-times.jsonl`,
  `runs/ready-waits.jsonl`, `runs/land-train.md`, `build/land-accept.md`, `build/gate.md`,
  `runs/machine-waits.jsonl`, `runs/machine-use.jsonl`; the two `.sessions` files are already
  `runs/<agent>.sessions`) (R9).
- `docs/REFERENCE.md`: "the five fields every split has had" and "the five every idle split has
  had" become the fields, listed (R7). Its `Sdlc-Use` steps, `gate=` kinds and `Sdlc-Lead` parts
  already match their constants and stay as written, now pinned (R8).
- Module docstrings, only where R3's check finds a cut name said nowhere else (most of the cut
  already lives in `train.py`, `run_state.py`, `evidence.py`, `machine_pool.py`, `landing.py`,
  `autopilot.py` and `patch_round.py`'s docstrings). Docstrings only: R12. *As built: none needed.
  R3's check found nine names said nowhere else; five went into a new paragraph of the README's
  Mechanism (the records ledger, the mend and reask, the builder's sub-agents, the train's run
  lock, `by=auto`'s form, `git_env()`), and the four full module paths into new rows of
  `docs/CONTRIBUTING.md`'s Layout, which named only three of the factory's modules.*
- `docs/CONTRIBUTING.md` (as built): Layout rows for `autopilot.py`, `run_state.py`,
  `evidence.py`, `parking.py`, `holding.py` and `machine_pool.py`.
- `tests/test_feature_map.py`: `test_agents_md_architecture_stays_a_map` (R1),
  `test_docs_spell_each_constant_as_the_code_does` (R10).
- `tests/test_modules.py`: `test_the_docs_name_every_factory_module` (R2); the state-write test
  split into `test_agents_md_names_every_state_write` and
  `test_the_readme_names_cores_reads_of_the_factory` (R4); `MACHINE_DOC_NAMES`' comment re-said
  (R11).
- `tests/test_skills.py`: `test_no_doc_says_any_default_escalates`' AGENTS.md phrase moves to
  where the mend's rule now lives (R5). `test_land_runs_the_train_unattended` and
  `test_the_docs_name_the_landing_probe` keep reading AGENTS.md: the new paragraph keeps the train's
  run lock and the probe as boundaries. `test_seed_commands_are_documented` keeps reading the
  factory paragraph, which keeps `open-seed`'s `worktree_setup`.
- `tests/test_metrics.py`: `test_reference_names_every_wait_and_idle_cause` (R7),
  `test_reference_lists_the_use_steps_gate_kinds_and_lead_parts` (R8).
- `tests/test_factory_docs.py`: `test_the_readme_names_every_run_record` (R9).
- `tests/*.py` docstrings and comments holding "core's copy", "core's copies", "the board's copy"
  or "board's pinned copy" (R11), `tests/test_board.py`'s module docstring among them.
- `.sdlc/work/507-docs-point-at-the-code/checks.md` (new): R3, R5, R6, R11 and R12's sections.

## Work order

1. **The map's cap and the module names (R1, R2, R4, R5, R3).** Write R1's and R2's tests and the
   R4 split, see each fail on today's file. Then move the "`sdlc` only reads" list into the
   README's new section, write the two new paragraphs, and add to the README or a docstring each
   name R3's check finds said nowhere. Move each pin R5 lists. Ends with the map cut and every pin
   green.
2. **REFERENCE's splits and lists (R7, R8).** Tests first (R7's split half fails), then list the
   fields.
3. **The run records' tree (R9).** Test first (fails on the eleven), then a tree line for each.
4. **Constants spelled as the code does (R10).** Test first; fix or except each span it finds.
5. **The nit (R11).** Reword each line the grep finds; `test_board.py`'s docstring names
   `run_records.py`.
6. **The acceptance checks (R6, R12, and R3, R5, R11's).** Write `checks.md` and run each.

## Tests

- R1: `tests/test_feature_map.py::test_agents_md_architecture_stays_a_map`.
- R2: `tests/test_modules.py::test_the_docs_name_every_factory_module`.
- R3: `checks.md`, *Every name the factory paragraph held is still said*.
- R4: `tests/test_modules.py::test_the_readme_names_cores_reads_of_the_factory` and
  `::test_agents_md_names_every_state_write`.
- R5: `checks.md`, *The pins on the map still exist*; the moved pins themselves run in the suite.
- R6: `checks.md`, *The invariants and the import are unchanged*.
- R7: `tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause`.
- R8: `tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts`.
- R9: `tests/test_factory_docs.py::test_the_readme_names_every_run_record` (a tree path's `<…>`
  read as a wildcard, so `runs/<agent>.sessions` names `runs/builder.sessions`).
- R10: `tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does`.
- R11: `checks.md`, *No test calls a moved name a copy*.
- R12: `checks.md`, *Only docstrings change in the scripts*.

## Rollback

`git revert <sha>` undoes all of it: docs, test prose, new tests and docstrings. Nothing is written
outside the repo and nothing is published.
