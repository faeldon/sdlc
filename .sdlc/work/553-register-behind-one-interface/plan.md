---
id: 553
slug: register-behind-one-interface
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 553 — The register behind one interface, filed through the script · plan

> Written after reading the code; read with `spec.md`, whose requirement numbers it uses.

## Files to change

**Code**

- `scripts/register_file.py` (new): the file backend, `read()`, `plan()`, `write()`, `files()`,
  with one append, one replace, one remove and one set. Bound to `sdlc.py` as `closing.py` is.
- `scripts/sdlc.py`:
  - `_load_register_file()` and `register_of()`, the one place a backend is chosen.
  - `edit_file()` reads an edit file: `held_entries(text, verb)`, given a reader for its `Update`
    and `Set` lines, which refuses any other line naming every form it takes, and `_lost_lines()`,
    what wouldn't read back whole (R5), an edit's line below an entry included. Without `verb`, a
    change's `entries.md` reads as it did. Every refusal says its mend. `read_edits()` and `drop_edit_file()` open and remove it.
  - `cmd_inbox_commit()` and `_inbox_commit()`: `source` (`--from`) in, ids out. Both forms go
    through one plan; the checks, subject and trailers are the ones there.
  - `cmd_entries()` (new), `config`'s `work.edits`.
  - Readers moved onto `read()`: `inbox_entries()`, `nit_entries()`, `next_entry_ids()`,
    `recorded_issues()`, `cmd_ship()` with `_seed_lines()`.
  - `_splice_entries()` goes. `_entry_spans()` returns a list, so an id used twice is seen.
- `scripts/closing.py`: `register_plan()` makes edits and calls `plan(landing=True)`;
  `_close_commit()`, `_close_refusals()`, `_pr_register()`, `_pr_tree()` and
  `_step_remove_notes()` use the backend. `_without_entry()` goes.
- `scripts/retro.py`: `retro-commit --from`, its lock and undo; `register_drift()` and
  `_draft_answers()` take entries.

**Reused, not re-derived:** `parse_entries()`, `_as_written()`, `entry_problems()`,
`priority_problems()`, `RETIRE_REASONS`, `_open_claims()`, `_nit_claims()`, `_reports_dir()`,
`template_path()`, `closing._main_lock()`, `ref_matches()`.

**Skills and docs:** `skills/{idea,bug,triage,retro,intent}/SKILL.md`, `docs/REFERENCE.md`,
`docs/CONTRIBUTING.md`, `docs/PROCESS.md`, `AGENTS.md`, `.sdlc/config.toml`.

**Tests:** `tests/test_register_edits.py` and `tests/register_forms.py` (new: one edit recorded by
hand or through `--from`); `test_adoption.py`, `test_config_resolution.py`, `round_gate.py`; `test_modules.py`, `test_skills.py`,
`test_retro.py`, `test_bugs.py`, `test_output_checks.py`, `test_register_lands.py`,
`test_pull_request.py`, `test_sdlc.py`, `test_inbox.py`, `test_nits.py`, `test_windows.py`,
`test_work_folder.py`. This change's `checks.md`.

**Where this departs from the spec's Design** (no numbered requirement): `_entry_spans()` stays in
`sdlc.py`. `held_entries()` and `entries` split entry text with it, and so would a second backend,
so in the file backend it would make core reach past `register_of()`.

## Work order

1. **The backend and the edit file.** `edit_file()`, `register_file.py`,
   `register_of()`, and `inbox-commit --from` with every refusal (R1 to R10). The form that names
   ids goes in the same slice (R16), since both use `_splice_entries()`.
2. **`entries` and `work.edits`** (R11).
3. **Close onto the interface** (R14), then every remaining reader, held by R12's list.
4. **`retro-commit --from`** (R15), then the stand-in backend through all four (R13).
5. **The skills** (R17 to R20).
6. **Docs, config, `checks.md`** (R21 to R23).

The tree works after each: slice 1 leaves close on its own editors until slice 3.

## Tests

- **R1, R3 to R5, R7 to R11:** `tests/test_register_edits.py`, the operations marked `portable`.
- **R2:** the same edits by hand and through `--from` in two copies of a repo; trees and messages
  compared.
- **R6:** `test_bugs.py`'s and `test_output_checks.py`'s refusal cases, parametrized over both forms.
- **R12:** `test_modules.py`, the list of functions that name the register's file, with reasons.
- **R13:** `test_register_lands.py`, whose setup runs a whole close: a stand-in that keeps entries as JSON in another path, so a
  caller that reads the plan's own content breaks.
- **R14:** `test_register_lands.py` and `test_pull_request.py`; only how a test calls
  `register_plan()` changes, never an expected text.
- **R15:** `test_retro.py`. **R16:** `test_bugs.py`.
- **R17 to R19:** `test_skills.py`.
- **R20 to R23:** `checks.md`, each true only until someone reverts it.

## Rollback

`git revert <sha>` covers all of it. Nothing is migrated: the register's file, its commits and
`entries.md` keep their shape, so entries filed through `--from` read the same under the old code.
Left behind and ignored by git: any edit file under `.sdlc/reports/register/` whose commit was
refused; delete the folder.
