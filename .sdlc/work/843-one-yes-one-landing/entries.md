# 843-one-yes-one-landing — entries

## [2027-01-02-8] [nit] make `mark_shown()` refuse an already-used record and compare the `asked` that `asked_refusal()` checked

Left undone by 843-one-yes-one-landing, filed as a nit when it landed: code: plugins/factory/scripts/train.py:1133: Two `train --begin --by person` runs can both begin trains on one landing answer, which breaks the new rule that an answer starts one landing. `mark_shown()` reads the record again but only compares `asked`; it never checks `shown_used(record)` before writing `train_began`, so a mark set by a concurrent begin is overwritten. The `asked` it compares also comes from the `shown` read after the pull, not from the record `asked_refusal()` checked. Fix: when marking, refuse if the re-read record is already used, and compare against the `asked` of the record `asked_refusal()` checked. Failure scenario: Two begins start at the same moment on the same record. Both pass `asked_refusal()` (the record is unused), both reach `mark_shown()`, and the second sees `asked` equal and overwrites `train_began`. Two trains land on a single yes. If `land-check --asking` records a newer question between `asked_refusal()` and the later `read_shown()`, the mark lands on a record whose coverage and used state were never checked. (minor: true, but it needs two `--by person` begins typed by hand at the same moment, or a `land-check --asking` landing between `asked_refusal()` and the later `read_shown()`. An agent's session is refused both. `_train_begin()` has never held a lock, and before this change the same race already let two begins write the one train state file, each overwriting the other. One train state file also means the "two trains land" failure isn't what the code shows. Adding a `shown_used()` check to `mark_shown()`'s re-read would be cheap hardening, but it closes a narrow window in a begin that is unlocked as a whole.)
See .sdlc/work/843-one-yes-one-landing/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 843-one-yes-one-landing

## [2027-01-02-9] [nit] `mark_shown()` compares the record with `shown["asked"]`, which the begin reads after the pull.

Raised by the code review of 843-one-yes-one-landing, round 1: plugins/factory/scripts/train.py:980: `mark_shown()` compares the record with `shown["asked"]`, which the begin reads after the pull. `asked_refusal()` checked an earlier read, taken before the pull. A question recorded during a slow pull therefore gets marked used for changes only the older question was checked against. `mark_shown()` also never refuses a record that another begin has marked meanwhile. Fix: hand the `asked` that `asked_refusal()` read to the mark, and have `mark_shown(…, began)` refuse a record where `shown_used()` is already true

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 843-one-yes-one-landing (correctness)

## [2027-01-02-10] [nit] `mark_shown()` re-reads the record but marks one that was marked meanwhile, and its undo clears whichever mark is there.

Raised by the security review of 843-one-yes-one-landing, round 1: plugins/factory/scripts/train.py:1132: `mark_shown()` re-reads the record but marks one that was marked meanwhile, and its undo clears whichever mark is there. Refuse to mark an already-used record, and unmark only while `train_began == began`, so two begins at once can't share one answer or clear each other's mark

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 843-one-yes-one-landing (contract)
