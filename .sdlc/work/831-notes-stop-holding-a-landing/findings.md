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

## F1. [important] [correctness] An autopilot landing with only plain `- SHOWN:` notes now lands without a word to the person.

plugins/factory/scripts/autopilot.py:1779: An autopilot landing with only plain `- SHOWN:` notes now lands without a word to the person. The notes reach only the commit message. Before this change those notes raised the `shown` signal and counted toward change risk. Now `train_ran()` reads `landed`, `ejected`, `proposed` and `deploys` from the `train --run` output but never its new `notes`, so autopilot's end-of-run summary leaves them out. REFERENCE.md still says plain notes land 'its report listing them'. Fix: carry `run_out["notes"]` into `got` and into autopilot's run summary, or correct the docs. Failure scenario: Autopilot builds a change whose approver writes READY plus `- SHOWN: a test may flake — it leans on a clock`. land_signals gives no signal, so the change lands by=autopilot. The autopilot summary shows nothing of the note, and the person sees it only by reading the commit body.

Evidence: plugins/factory/scripts/autopilot.py:1779
Class: code review, round 1
Disposition: intentional
Reason: the spec approves this. R10 and the Design ("No code in `autopilot.py` changes", and the intent's *Downstream*) approve that plain notes stop weighing in change risk. `train_ran()` never reported notes before this change either, so the notes were already on the commit alone. The missing reporting is in `autopilot.py`, which this change doesn't touch (`untouched`), so it is for later. This drop is carried to `notes.md`.
By: code

## F2. [important] [correctness] The train's `notes` are recorded only when `_land_step` runs through to its end, and it re-reads `decision.md` at that moment.

plugins/factory/scripts/landing.py:3718: The train's `notes` are recorded only when `_land_step` runs through to its end, and it re-reads `decision.md` at that moment. The reading only calls the commit step when `_landing_commit()` is None, or when a patch round is waiting to be amended. So there are two failure cases. First, a change whose landing commit already exists (a rerun after a crash between `_land_commit` and `_train_notes`, or a change a train put back, which keeps its commit, then landed again in a new auto train) never gets its notes recorded, and `unseen_notes()` leaves it out. Second, on the `_amend_patch` path the amended commit keeps its original message's note paragraphs, while `_train_notes` records whatever the patch round's later `decision.md` says, so the report and the commit can disagree. This breaks R8's 'exactly as its landing commit carries them'. Fix: read the notes from the landing commit's message, or record them in the reading when it finds an existing commit. Failure scenario: Train A, by=auto, commits change X, which has SHOWN notes, and is then stopped, putting X back with its commit kept. Train B, by=auto, stacks X without calling the commit step, so X's entry has no `notes`. Train B's exit JSON gives `notes: []` although X landed unseen with notes.

Evidence: plugins/factory/scripts/landing.py:3718
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `_decision_notes(folder, read)` leaves `read` untyped, while the functions around it are annotated.

plugins/factory/scripts/landing.py:633: `_decision_notes(folder, read)` leaves `read` untyped, while the functions around it are annotated. Use `read: Callable[[list[str]], list[str]]`.

Evidence: plugins/factory/scripts/landing.py:633
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it.

plugins/factory/scripts/train.py:4191: `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it. Other helpers at this level are private (`_run_end`, `_wait_stop`), so `_unseen_notes()` would match them.

Evidence: plugins/factory/scripts/train.py:4191
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] R8's equality with the commit is only tested for plain notes; an unchecked note in a train's report is not compared with its commit

tests/test_train.py:319: R8's equality with the commit is only tested for plain notes; an unchecked note in a train's report is not compared with its commit

Evidence: tests/test_train.py:319
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the `- PERSON:` sentence now runs past the wrapped width, because `The approver files no look for a published interface…` was joined onto the same line.

plugins/factory/README.md:183: the `- PERSON:` sentence now runs past the wrapped width, because `The approver files no look for a published interface…` was joined onto the same line. Re-wrap it.

Evidence: plugins/factory/README.md:183
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F7. [nit] [context] the `- UNCHECKED:` line wraps raggedly.

plugins/factory/README.md:2116-2117: the `- UNCHECKED:` line wraps raggedly.

Evidence: plugins/factory/README.md:2116-2117
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F8. [nit] [correctness] `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it.

plugins/factory/scripts/train.py:4208: `unseen_notes()` is public, but only `_train_reading()` and `_run_end()` call it. Other helpers at this level are private (`_run_end`, `_wait_stop`), so `_unseen_notes()` would match them. (`commit_notes()` is called from `_train_reading()` alone, and `tests/test_land_question.py` calls it too, so it can stay public.)

Evidence: plugins/factory/scripts/train.py:4208
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [context] the `- PERSON:` sentence still runs past the wrapped width, because `The approver files no look for a published interface…` is joined onto the same line.

plugins/factory/README.md:183: the `- PERSON:` sentence still runs past the wrapped width, because `The approver files no look for a published interface…` is joined onto the same line. Re-wrap it.

Evidence: plugins/factory/README.md:183
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] the `- UNCHECKED:` line still wraps raggedly, and `refused to any process…` is also overlong.

plugins/factory/README.md:2116-2117: the `- UNCHECKED:` line still wraps raggedly, and `refused to any process…` is also overlong.

Evidence: plugins/factory/README.md:2116-2117
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
