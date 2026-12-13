---
id: 357
slug: setup-retired-factory-keys
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 357 — Setup proposes removing a factory key the plugin has retired · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `DEPRECATED_KEYS` (R1) and `key_line()` (R10) beside
  `DEFAULTS`; `_machine()`'s `gate_jobs` warning built from them and the base branch's raw text
  (`_git_call(..., "text")`, unstripped, so line numbers count leading blank lines) (R9).
- `scripts/sdlc.py`: `FACTORY_KEYS` beside `RETIRED_KEYS`, `key_line()` (the factory's copy),
  `_factory_text()` (a `git show` read as bytes, never stripped or newline-translated),
  `_factory_drift()` called from `drift()` (R2–R6), `_factory_removed()` (the exact-removal rule)
  used by `_factory_drift()` and `setup_uncommitted()` (R7). Reuses `_older()`, `main_root()`,
  `load_config()`'s resolved `git.base`, `FACTORY_CONFIG`, `_dirty_paths()`.
- `skills/setup/drafts.md`: `breaking` and `report` say what a `factory` entry is, and Step 3's
  drift bullet drafts its `proposed` as a diff, or shows its `fix` with no edit (R8).
- `skills/setup/SKILL.md`: Step 5 writes a `factory` entry's `proposed` as approved (R8).
- `tests/test_setup_lifecycle.py`: R2–R7 tests.
- `tests/test_machine.py`: R1, R9, R10 tests (loads `sdlc.py` by path as well).
- `tests/test_skills.py`: R8's `test_setup_drafts_a_factory_key_removal`.
- `docs/REFERENCE.md` (*After an update*): the `deprecated` row, `factory.toml`'s keys in
  `breaking` and `report`. `plugins/factory/README.md`'s `gate_jobs` line: setup proposes removing
  it. `AGENTS.md`'s factory paragraph: core also reads the base branch's `factory.toml` for drift.

## Work order

1. **The factory's list and line scan** (R1 factory half, R10 factory half, R9): `DEPRECATED_KEYS`,
   `key_line()`, `_machine()`'s warning. Tests: `test_gate_jobs_warning_names_the_file_and_line`,
   the existing `test_gate_jobs_is_deprecated_but_still_read`.
2. **Core's copies** (R1, R10): `FACTORY_KEYS`, `key_line()`. Tests:
   `test_factory_keys_match_the_factorys`, `test_key_line_copies_agree`.
3. **Drift reports a key on the base branch** (R2, R3, R4, R5): `_factory_text()`,
   `_factory_drift()` without `proposed`. Tests: `test_a_deprecated_factory_key_is_reported`,
   `test_a_retired_factory_key_is_breaking`, `test_no_factory_key_reports_nothing`,
   `test_a_changes_factory_toml_is_never_read_for_the_base_branchs`.
4. **The proposed edit** (R6): `proposed` on the base branch's checkout, else a `fix` that says
   where to do it. Test: `test_setup_proposes_removing_only_the_keys_line`.
5. **A removal waiting for its commit** (R7): `_factory_removed()`, no entry, and
   `setup_uncommitted()` names the file. Test: `test_a_removed_factory_key_waits_only_for_its_commit`.
6. **The skill** (R8): `drafts.md`, `SKILL.md` Step 5. Test: `test_setup_drafts_a_factory_key_removal`
   and the existing `tests/test_skills.py`.
7. **Docs**: REFERENCE.md, the factory README, AGENTS.md.

## Tests

- R1: `tests/test_machine.py::test_factory_keys_match_the_factorys`.
- R2: `tests/test_setup_lifecycle.py::test_a_deprecated_factory_key_is_reported` (with
  `readiness`'s `complete` false).
- R3: `tests/test_setup_lifecycle.py::test_a_retired_factory_key_is_breaking`.
- R4: `tests/test_setup_lifecycle.py::test_no_factory_key_reports_nothing` (no file, no key, won't
  parse, no base branch).
- R5: `tests/test_setup_lifecycle.py::test_a_changes_factory_toml_is_never_read_for_the_base_branchs`.
- R6: `tests/test_setup_lifecycle.py::test_setup_proposes_removing_only_the_keys_line`.
- R7: `tests/test_setup_lifecycle.py::test_a_removed_factory_key_waits_only_for_its_commit`.
- R8: `tests/test_skills.py::test_setup_drafts_a_factory_key_removal`, plus the existing skill
  checks.
- R9: `tests/test_machine.py::test_gate_jobs_warning_names_the_file_and_line`, and
  `test_gate_jobs_is_deprecated_but_still_read` unchanged.
- R10: `tests/test_machine.py::test_key_line_copies_agree`.
- `tests/test_defaults.py::test_this_repos_setup_record_is_current` still passes: this repo's base
  branch `factory.toml` sets no `gate_jobs`.

## Rollback

`git revert` undoes all of it: the change writes nothing outside the repo. A host that took
setup's removal while this ran keeps its edit (its own commit); the factory reads the pool's
default then, which is what the removal's `fix` said it would.
