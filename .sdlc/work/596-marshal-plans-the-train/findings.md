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

## F1. [nit] [correctness] `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test.

plugins/factory/scripts/train.py:2332: `_fault_refusal` checks each `EVIDENCE:` line with `line not in tail`, a substring test. A very short line such as `error` passes the "word for word" check and also matches the evidence's own-gate-record test. Require the evidence to match a whole output line, or set a minimum length.

Evidence: plugins/factory/scripts/train.py:2332
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F2. [nit] [correctness] `_unwrapped()` strips trailing `` ` ``, `*` and `_` from `EVIDENCE:` lines, so a quoted line that really ends in one of them won't match.

scripts/run_records.py:1230: `_unwrapped()` strips trailing `` ` ``, `*` and `_` from `EVIDENCE:` lines, so a quoted line that really ends in one of them won't match. The effect is safe: the fault falls back to the bisect.

Evidence: scripts/run_records.py:1230
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] the reflowed "loop stops" paragraph now has one very long line ("…as it takes `gate` in autopilot's train and `marshal` (`review`: …"), and it reads awkwardly.

plugins/factory/skills/land/resume.md:8-9: the reflowed "loop stops" paragraph now has one very long line ("…as it takes `gate` in autopilot's train and `marshal` (`review`: …"), and it reads awkwardly. Rewrap it and make clear that `gate` and `marshal` are the causes the loop takes itself.

Evidence: plugins/factory/skills/land/resume.md:8-9
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the "Every put-back keeps…" sentence is now joined to the `cause` `patch` sentence on a long line.

plugins/factory/skills/land/resume.md:70-71: the "Every put-back keeps…" sentence is now joined to the `cause` `patch` sentence on a long line. Rewrap it.

Evidence: plugins/factory/skills/land/resume.md:70-71
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the cancel sentence was reworded, though the diff doesn't touch that behaviour.

plugins/factory/skills/land/SKILL.md:259-260: the cancel sentence was reworded, though the diff doesn't touch that behaviour. It's harmless.

Evidence: plugins/factory/skills/land/SKILL.md:259-260
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [contract] `_size_said()` reads untracked files with `read_bytes()`, following symlinks; skip `is_symlink()` or non-regular paths so a planted link to `/dev/zero` or a FIFO can't hang the prompt

plugins/factory/scripts/train.py:2756: `_size_said()` reads untracked files with `read_bytes()`, following symlinks; skip `is_symlink()` or non-regular paths so a planted link to `/dev/zero` or a FIFO can't hang the prompt

Evidence: plugins/factory/scripts/train.py:2756
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F7. [nit] [context] the parenthetical "(`review`: … `refusal`: … `patch`: …)" now follows "`marshal`", so it reads as if it explains `marshal`.

plugins/factory/skills/land/resume.md:8-9: the parenthetical "(`review`: … `refusal`: … `patch`: …)" now follows "`marshal`", so it reads as if it explains `marshal`. It lists the causes the loop doesn't take itself. Rewrap it, and put the parenthetical straight after "any other `cause`".

Evidence: plugins/factory/skills/land/resume.md:8-9
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F8. [nit] [context] the "Every put-back keeps…" sentence is joined to the `cause` `patch` sentence in one long line.

plugins/factory/skills/land/resume.md:70-71: the "Every put-back keeps…" sentence is joined to the `cause` `patch` sentence in one long line. Start a new line there.

Evidence: plugins/factory/skills/land/resume.md:70-71
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F9. [nit] [context] the cancel sentence was reworded, though the diff doesn't change that behaviour.

plugins/factory/skills/land/SKILL.md:259-260: the cancel sentence was reworded, though the diff doesn't change that behaviour.

Evidence: plugins/factory/skills/land/SKILL.md:259-260
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
