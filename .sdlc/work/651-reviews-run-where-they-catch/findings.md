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

## F1. [nit] [correctness] `plugins/factory/scripts/factory.py:~16090`: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`.

`plugins/factory/scripts/factory.py:~16090`: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`. The ui and ux reviewers can run at once, so one line could be lost. The result is safe: the lost role is still expected, so its review reruns and records again. A short comment saying so, or an append, would settle it.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `plugins/factory/scripts/landing.py:~710`: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before.

`plugins/factory/scripts/landing.py:~710`: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before. Only `trim` needs that reading in that case.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [contract] `record_ui_left_out()` reads the round's existing `build/round-<N>.left-out.md` without checking that the ledger vouches for it, keeps its other lines, and then vouches the merged text.

plugins/factory/scripts/factory.py:16089: `record_ui_left_out()` reads the round's existing `build/round-<N>.left-out.md` without checking that the ledger vouches for it, keeps its other lines, and then vouches the merged text. This is the exact problem `_unvouched_refusal()` was written to prevent ("a genuine attempt written after a forged one would vouch for both"). `left_out_of()`, `_judge_rounds()` and `run_state.loop_state()` then drop every role the record names from the expected reviewers, and they don't limit it to `UI_REVIEWERS`. So a builder can write `LEFT-OUT: code: x`, `LEFT-OUT: security: x` and `LEFT-OUT: behaviour: x` into that file during its round. Once a UI review is left out legitimately, those lines get vouched and the round reads complete without those reviewers. I reproduced this with a scratch test outside the repo: `missing` went from `[code, security, test, behaviour, ui, ux, docs]` to `[test, ux, docs]`, and the record read as vouched. Fix: call `_unvouched_refusal()` on the existing file first, as `record_session_start()`'s callers do, and refuse or drop an unvouched record rather than merge it. Have `left_out_of()`, or both callers, keep only roles in `UI_REVIEWERS`. Add a test where a forged line for a non-UI role, written before a real left-out, stays unvouched and leaves that role expected.

Evidence: plugins/factory/scripts/factory.py:16089
Class: security review, round 1
Disposition: fixed
By: security

## F4. [important] [contract] `shots_left_out()` decides to skip a review using files the builder can write and nothing vouches.

plugins/factory/scripts/factory.py:16063: `shots_left_out()` decides to skip a review using files the builder can write and nothing vouches. Those are the base set under `.sdlc/reports/shots/<change>/base/` and the round's own set, which `shots()` reuses without reshooting whenever a `shots.json` with `problem: null` and the PNGs are already there. Both sit in the worktree the builder writes to with `Write` and `Bash`, and git ignores them. A builder that copies the base PNGs into `round-<N>/ui/` and adds a `{"problem": null}` `shots.json` gets the ui review left out, with the script's own vouched record, even when the page really changed. I reproduced this with the real shooter set to produce different bytes, and `left_out` was still emitted. Before this change, a reused set only changed what a reviewer looked at. Now it removes the review, which breaks the spec's contract that "a builder can't write one to skip a review". Fix: when shooting the base set, record each PNG's sha256 in a vouched record in the change folder (for example `build/base-shots.md`). Leave a review out only when `shots()` actually shot the round's set in this call, not reused it, and every round hash equals the vouched base hash. Add a test for each forgery.

Evidence: plugins/factory/scripts/factory.py:16063
Class: security review, round 1
Disposition: fixed
By: security

## F5. [important] [context] plugins/factory/README.md:~1408: the records list (the block that names `round-<N>.answered.md`, `.panel.md` and `.directed.md`) has no entry for the new vouched `build/round-<N>.left-out.md`.

plugins/factory/README.md:~1408: the records list (the block that names `round-<N>.answered.md`, `.panel.md` and `.directed.md`) has no entry for the new vouched `build/round-<N>.left-out.md`. The diff adds it, and `verdicts`, the board and the landing question read it. Add an entry after `.panel.md`. It should say what the file holds (the ui or ux review left out, and why), that `agent` writes it when the screenshots match the base set, and that it is read only while the records ledger vouches for it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [important] [context] plugins/factory/README.md:~1995: "The test reviewer stays out of a Tier 1's light rounds" is now false in effect.

plugins/factory/README.md:~1995: "The test reviewer stays out of a Tier 1's light rounds" is now false in effect. No light round runs a test reviewer at either tier, and the same file says so at ~973 and in the new 651 bullet. Fold it into the 651 bullet and drop it, or reword it to say the Tier 1 rationale (no numbered requirements) is now moot because the light depth never runs it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] docs/REFERENCE.md:~1873: the edited sentence "its gate and the reviewers whose kept lines it builds run together, and the done round" runs far past the wrapped column width.

docs/REFERENCE.md:~1873: the edited sentence "its gate and the reviewers whose kept lines it builds run together, and the done round" runs far past the wrapped column width. Re-wrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F8. [nit] [context] plugins/factory/README.md:~2003: the rewrapped line "behaviour review moves a catch to the landing rather than losing it.

plugins/factory/README.md:~2003: the rewrapped line "behaviour review moves a catch to the landing rather than losing it. The retrospective's escape rate by" overflows the wrap used around it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [context] plugins/factory/README.md:~879: "reviewed by the code, test and behaviour reviewers" for an answer's round.

plugins/factory/README.md:~879: "reviewed by the code, test and behaviour reviewers" for an answer's round. It may be wrong at the light depth now that test is dropped there. I didn't check whether the light depth overrides this, and the answer's-round code would settle it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F10. [nit] [correctness] plugins/factory/scripts/factory.py:~16133: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`.

plugins/factory/scripts/factory.py:~16133: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`. The ui and ux reviewers can run at once, so one line could be lost. The result is safe: the lost role is still expected, so its review reruns and records again. A short comment saying so, or an append, would settle it.

Evidence: reviews/round-2/code.md
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] plugins/factory/scripts/landing.py:~712: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before.

plugins/factory/scripts/landing.py:~712: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before. Only `trim` needs that reading in that case.

Evidence: reviews/round-2/code.md
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [contract] unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

plugins/factory/scripts/factory.py:16004: unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing

Evidence: plugins/factory/scripts/factory.py:16004
Class: security review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F13. [nit] [correctness] `record_ui_left_out()` has a redundant `[x for x in ...splitlines()]`; use `.splitlines()` directly.

plugins/factory/scripts/factory.py:16133: `record_ui_left_out()` has a redundant `[x for x in ...splitlines()]`; use `.splitlines()` directly.

Evidence: plugins/factory/scripts/factory.py:16133
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F14. [nit] [context] the sentence "builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round" is still 106 characters.

docs/REFERENCE.md:1873: the sentence "builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round" is still 106 characters. The lines around it wrap at about 95. Re-wrap it.

Evidence: docs/REFERENCE.md:1873
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
