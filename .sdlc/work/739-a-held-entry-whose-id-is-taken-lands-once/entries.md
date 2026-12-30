# 739-a-held-entry-whose-id-is-taken-lands-once — entries

## [2026-12-31-9] [nit] call `closing._renamed()` instead of keeping a second copy of the held-entry rename

Left undone by 739-a-held-entry-whose-id-is-taken-lands-once, filed as a nit when it landed: `land_record.py` (around line 422) keeps its own copy of the held-entry rename a record's landing does (`next_entry_ids()` per clash, the one-pass regex). `closing._renamed()` now holds that pass for a change's close; the record's could call it rather than repeat it.
See .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/notes.md in its commit.

Theme: refactor
Paths: scripts/land_record.py
Cost: S
Value: low
Raised by: 739-a-held-entry-whose-id-is-taken-lands-once

## [2026-12-31-10] [nit] add a case to `test_another_clone_finishes_a_renamed_entry_once` where the matching comment's `association` is `NONE`, and expect a fresh id rather than the match

Raised by the security review of 739-a-held-entry-whose-id-is-taken-lands-once, round 1: tests/test_register_github.py:916: add a case to `test_another_clone_finishes_a_renamed_entry_once` where the matching comment's `association` is `NONE`, and expect a fresh id rather than the match

Theme: tests
Paths: tests/test_register_github.py
Cost: S
Value: med
Raised by: 739-a-held-entry-whose-id-is-taken-lands-once (contract)
