# 298-landing-hardening — entries

Retire 2026-11-20-44: taken in by 298-landing-hardening
Retire 2026-11-21-26: taken in by 298-landing-hardening
Retire 2026-12-04-7: taken in by 298-landing-hardening
Retire 2026-12-05-3: taken in by 298-landing-hardening
Retire 2026-12-07-17: taken in by 298-landing-hardening

## [2026-12-08-1] [idea] AGENTS.md's list of state files `verdicts` reads leaves out runs/unrecorded

Left undone by 298-landing-hardening, carried forward when it landed: pre-existing: [context] AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change.
See .sdlc/work/298-landing-hardening/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-2] [nit] no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

Raised by the test review of 298-landing-hardening, round 2: tests/test_evidence_record.py:446: no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

Theme: tests
Paths: tests/test_evidence_record.py
Cost: S
Value: med
Raised by: 298-landing-hardening (correctness)
