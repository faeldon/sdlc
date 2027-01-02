# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] The summary reads the approver's notes from the `Close` commit's first parent (`closes()`'s `commit`) and treats an empty result as 'no notes'.

plugins/factory/scripts/autopilot.py:2522: The summary reads the approver's notes from the `Close` commit's first parent (`closes()`'s `commit`) and treats an empty result as 'no notes'. When that parent is not the landing commit (a merge commit, or a folded or later commit on the branch), the notes silently vanish and no 'unread' label is shown. R11 requires 'never none'. Fix: check that the commit carries an `Sdlc-Landed:` line (or find the landing commit on the branch) before reading notes, and print NOTES_UNREAD when it doesn't. Failure scenario: A change whose `Close` parent is a merge commit, or a teammate's folded commit, gets `commit_notes()` == {shown: [], unchecked: []}. The summary lists the change with no notes and no 'notes unread', so unchecked notes the person should review are hidden.

Evidence: plugins/factory/scripts/autopilot.py:2522
Class: code review, round 1
Disposition: wrong
Reason: the code doesn't show such a parent reaching this read. `_merged_shape()` (scripts/land_change.py:952) refuses a pull request merged with a merge commit, a squash, or a merge without the change's own commits right before its `Close`. A teammate's fixups are folded by `_folded()`, which remakes the change's commit with "its own author, date and message", so the notes stay on the `Close` parent. A merge of the base into the branch is never made. A GitHub merge commit has no `Close` subject, so `closes()` finds no record for it and the summary prints `NOTES_UNREAD`, as R11 requires.
By: code

## F2. [important] [correctness] The answer is marked used before `_bring_up_behind()` runs, and is unmarked only on the path where every change was left out.

plugins/factory/scripts/train.py:981: The answer is marked used before `_bring_up_behind()` runs, and is unmarked only on the path where every change was left out. If `_bring_up_behind()` raises, or the process dies before `write_train()`, no train began but the answer reads as used. The docs promise that a begin refused before its train starts leaves the answer unused. Fix: wrap the code from the mark to `write_train()` in try/except that unmarks on failure, or mark right before `write_train()`. Failure scenario: A git call inside a far-behind change's bring-up raises, or the run is interrupted. No train state remains, but the LAND_SHOWN record has `train_began` set, so the next `train --begin --by person` is refused as 'already used' and the person must be asked again for a landing that never started.

Evidence: plugins/factory/scripts/train.py:981
Class: code review, round 1
Disposition: intentional
Reason: this is the order the spec chose. R5 marks "after every refusal and before the train's state is first written". The Design says: "A begin killed between the mark and the state's first write leaves a used answer with no train. That errs toward one more question and never lands anything unasked." The intent's resolved question says the same. `_bring_up_behind()` writes the state before any branch moves, so a failure during bring-up leaves a train that `--stop` cleans up, as the spec says.
By: code

## F3. [important] [correctness] Two `train --begin --by person` runs can both begin trains on one landing answer, which breaks the new rule that an answer starts one landing.

plugins/factory/scripts/train.py:1133: Two `train --begin --by person` runs can both begin trains on one landing answer, which breaks the new rule that an answer starts one landing. `mark_shown()` reads the record again but only compares `asked`; it never checks `shown_used(record)` before writing `train_began`, so a mark set by a concurrent begin is overwritten. The `asked` it compares also comes from the `shown` read after the pull, not from the record `asked_refusal()` checked. Fix: when marking, refuse if the re-read record is already used, and compare against the `asked` of the record `asked_refusal()` checked. Failure scenario: Two begins start at the same moment on the same record. Both pass `asked_refusal()` (the record is unused), both reach `mark_shown()`, and the second sees `asked` equal and overwrites `train_began`. Two trains land on a single yes. If `land-check --asking` records a newer question between `asked_refusal()` and the later `read_shown()`, the mark lands on a record whose coverage and used state were never checked.

Evidence: plugins/factory/scripts/train.py:1133
Class: code review, round 1
Disposition: minor
Reason: true, but it needs two `--by person` begins typed by hand at the same moment, or a `land-check --asking` landing between `asked_refusal()` and the later `read_shown()`. An agent's session is refused both. `_train_begin()` has never held a lock, and before this change the same race already let two begins write the one train state file, each overwriting the other. One train state file also means the "two trains land" failure isn't what the code shows. Adding a `shown_used()` check to `mark_shown()`'s re-read would be cheap hardening, but it closes a narrow window in a begin that is unlocked as a whole.
By: code

## F4. [nit] [correctness] `mark_shown()` compares the record with `shown["asked"]`, which the begin reads after the pull.

plugins/factory/scripts/train.py:980: `mark_shown()` compares the record with `shown["asked"]`, which the begin reads after the pull. `asked_refusal()` checked an earlier read, taken before the pull. A question recorded during a slow pull therefore gets marked used for changes only the older question was checked against. `mark_shown()` also never refuses a record that another begin has marked meanwhile. Fix: hand the `asked` that `asked_refusal()` read to the mark, and have `mark_shown(…, began)` refuse a record where `shown_used()` is already true

Evidence: plugins/factory/scripts/train.py:980
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F5. [nit] [correctness] when the undo fails because a newer question was recorded, `UNMARK_FAILED` still says "the landing question's answer now reads as used", but the newer record is unused.

plugins/factory/scripts/train.py:1000: when the undo fails because a newer question was recorded, `UNMARK_FAILED` still says "the landing question's answer now reads as used", but the newer record is unused. Send only the write-failure cause through `UNMARK_FAILED`

Evidence: plugins/factory/scripts/train.py:1000
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `UNMARK_FAILED` sits after the three functions, though the other constants in this module sit beside the function that reads them.

plugins/factory/scripts/train.py:1166: `UNMARK_FAILED` sits after the three functions, though the other constants in this module sit beside the function that reads them. Move it next to `_train_begin()`

Evidence: plugins/factory/scripts/train.py:1166
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [contract] `mark_shown()` re-reads the record but marks one that was marked meanwhile, and its undo clears whichever mark is there.

plugins/factory/scripts/train.py:1132: `mark_shown()` re-reads the record but marks one that was marked meanwhile, and its undo clears whichever mark is there. Refuse to mark an already-used record, and unmark only while `train_began == began`, so two begins at once can't share one answer or clear each other's mark

Evidence: plugins/factory/scripts/train.py:1132
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F8. [nit] [context] the new sentence is appended mid-line to the existing one, and the tail "each reviewer's reply counts only…" now follows it, so the paragraph reads as run-on.

plugins/factory/README.md:1184: the new sentence is appended mid-line to the existing one, and the tail "each reviewer's reply counts only…" now follows it, so the paragraph reads as run-on. Split it at the semicolon.

Evidence: plugins/factory/README.md:1184
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [context] the new 843 sentence is joined onto "It never falls back to proposing…" with no break, and the line is now far past the wrap width.

docs/REFERENCE.md:651: the new 843 sentence is joined onto "It never falls back to proposing…" with no break, and the line is now far past the wrap width. Re-wrap it.

Evidence: docs/REFERENCE.md:651
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
