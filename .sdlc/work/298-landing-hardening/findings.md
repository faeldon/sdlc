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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] `_note_unrecorded()` reads the existing `runs/unrecorded` without checking that the ledger vouches for it, then vouches the rewrite, so a tampered note becomes a trusted one.

plugins/factory/scripts/evidence.py:204: `_note_unrecorded()` reads the existing `runs/unrecorded` without checking that the ledger vouches for it, then vouches the rewrite, so a tampered note becomes a trusted one. I reproduced it: note a failed write for `round-1`, truncate the note by hand (`unrecorded()` stops), then record a run of `round-2`. The note is now vouched and `unrecorded(round-1)` returns None, so `round-1` is judged on its older record. This breaks R4 ("a note with a line deleted is never read as no failed write"), and it also happens right after `session_edits()` flags a builder's edit, because `_record_evidence()` runs next. The fix: when the note exists and `factory.vouched()` is False, write the new text without vouching it, unless the old note had at least one line and every line was this reply's own. That exception keeps `test_a_failed_record_files_the_reply_and_is_named` passing (a failed vouch, cleared by that reply's next recorded run). Add a test that tampers with the note, records another reply's run, and asserts the stop remains.

Evidence: plugins/factory/scripts/evidence.py:204
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] no test covers R3's "a list that can't be vouched is never written".

tests/test_land.py:3887: no test covers R3's "a list that can't be vouched is never written". Make `factory._vouch` raise `OSError` during `land-fix --ask`, then assert that `--ask` succeeds and `build/land-1.untracked` is absent.

Evidence: tests/test_land.py:3887
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [contract] the refusal now says "grep (ugrep)", which still names ugrep for a GNU or BSD grep user; "this grep option" would be neutral, as R13 intended

plugins/factory/scripts/landing.py:1202: the refusal now says "grep (ugrep)", which still names ugrep for a GNU or BSD grep user; "this grep option" would be neutral, as R13 intended

Evidence: plugins/factory/scripts/landing.py:1202
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [important] [correctness] R3's "a list that can't be vouched is never written" has no test; make `factory._vouch` raise `OSError` during `land-fix --ask`, then assert it still exits 0, `build/land-1.untracked` doesn't exist, and `--commit` refuses an untracked file outside the folder as a stray

tests/test_land.py: R3's "a list that can't be vouched is never written" has no test; make `factory._vouch` raise `OSError` during `land-fix --ask`, then assert it still exits 0, `build/land-1.untracked` doesn't exist, and `--commit` refuses an untracked file outside the folder as a stray

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R12's "a failed read refuses" has no test; have `factory.landing._status_entries` return None during `resolve --continue` on a finished resolution, then assert the "git status failed in the change's worktree" refusal and that nothing was staged or continued (with `entries = _status_entries(root) or []` the stray check would pass on an empty listing, and I found no test that would catch it)

tests/test_train.py: R12's "a failed read refuses" has no test; have `factory.landing._status_entries` return None during `resolve --continue` on a finished resolution, then assert the "git status failed in the change's worktree" refusal and that nothing was staged or continued (with `entries = _status_entries(root) or []` the stray check would pass on an empty listing, and I found no test that would catch it)

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R8's "outside a train its words are unchanged" has no test; leave conflict markers in a `resolve --continue` with no train and assert the plain line holds `sdlc.py resolve <n> --continue` and `--abort`, and not `eject` (making the train wording unconditional fails nothing I found)

tests/test_train.py: R8's "outside a train its words are unchanged" has no test; leave conflict markers in a `resolve --continue` with no train and assert the plain line holds `sdlc.py resolve <n> --continue` and `--abort`, and not `eject` (making the train wording unconditional fails nothing I found)

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] the `mode` case sets `120000` only on ours (`ids[2]`), so a check narrowed to that side would still pass; add a theirs-side case

tests/test_train.py:1131: the `mode` case sets `120000` only on ours (`ids[2]`), so a check narrowed to that side would still pass; add a theirs-side case

Evidence: tests/test_train.py:1131
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [important] [correctness] `_note_unrecorded()` vouches its rewrite even when the note it read wasn't vouched.

plugins/factory/scripts/evidence.py:213: `_note_unrecorded()` vouches its rewrite even when the note it read wasn't vouched. A hand-edited `runs/unrecorded` stops a reply at first, but once another reply's run is recorded the edited text is vouched and `unrecorded()` returns None. R4 says a note with a line deleted is never read as "no failed write". Leave a note that is present and unvouched unvouched when rewriting it, and test that the stop survives another reply's recorded run.

Evidence: plugins/factory/scripts/evidence.py:213
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F9. [pre-existing] [context] the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`.

AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change.

Evidence: AGENTS.md:369
Class: docs review, round 1
Disposition: recorded
By: docs

## F10. [nit] [context] the module docstring says `runs/edited.md` records an edit of `decisions.md` or `spec.md`; it can now also record one of `runs/unrecorded`

plugins/factory/scripts/run_state.py:13: the module docstring says `runs/edited.md` records an edit of `decisions.md` or `spec.md`; it can now also record one of `runs/unrecorded`

Evidence: plugins/factory/scripts/run_state.py:13
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] the `stop` bullet names only `decisions.md` or `spec.md` as the session edits that stop a run; add `runs/unrecorded`

plugins/factory/scripts/factory.py:3556: the `stop` bullet names only `decisions.md` or `spec.md` as the session edits that stop a run; add `runs/unrecorded`

Evidence: plugins/factory/scripts/factory.py:3556
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] the brace-list guidance doesn't say a subject naming more than 256 paths now covers nothing, which keeps the change out of the landing

plugins/factory/agents/approver.md:140: the brace-list guidance doesn't say a subject naming more than 256 paths now covers nothing, which keeps the change out of the landing

Evidence: plugins/factory/agents/approver.md:140
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [correctness] the "every line was this reply's own" exception can't tell a failed vouch from a hand edit that deleted only other replies' lines.

plugins/factory/scripts/evidence.py:212: the "every line was this reply's own" exception can't tell a failed vouch from a hand edit that deleted only other replies' lines. In that case this reply's next recorded run empties the note and vouches it. This needs two failed writes and an edit made outside a builder or resolver session (`WATCHED` stops those), and last round's fix asked for this exception, so it doesn't block.

Evidence: plugins/factory/scripts/evidence.py:212
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F14. [nit] [correctness] no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

tests/test_evidence_record.py:446: no case tampers with a note that still holds another reply's line, so loosening `bool(old) and not lines` in `_note_unrecorded()` to `bool(old)` would pass the tests while re-vouching a note with a line deleted; add a two-line note, delete one line, record a third reply's run and assert the note stays unvouched

Evidence: tests/test_evidence_record.py:446
Class: test review, round 2
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: test
