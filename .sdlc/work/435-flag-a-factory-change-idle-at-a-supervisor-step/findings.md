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

## F1. [nit] [correctness] `_busy()` runs on without the lock if it can't take its own lock within `BUSY_TAKE`.

plugins/factory/scripts/factory.py:6051: `_busy()` runs on without the lock if it can't take its own lock within `BUSY_TAKE`. The change then reads as not live while the step runs. A reader's probe holds the lock only for a moment, so this is unlikely; a one-line comment would make the trade-off visible

Evidence: plugins/factory/scripts/factory.py:6051
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading.

scripts/sdlc.py:13043: `_stalled_changes()` derives `mode` as "factory" whenever a `runs/` folder exists, but the non-JSON path takes `mode` from the reading. A change with a `runs/` folder is not always read as a factory change, so the two outputs could disagree. A shared helper would remove the gap

Evidence: scripts/sdlc.py:13043
Class: code review, round 1
Disposition: recorded
Theme: refactor
Cost: S
Value: med
By: code

## F3. [nit] [context] plugins/factory/README.md:~1260: `sweep` is named only in the "reads/writes" paragraph and the `runs/owed.md` entry.

plugins/factory/README.md:~1260: `sweep` is named only in the "reads/writes" paragraph and the `runs/owed.md` entry. The README has no command-table row or usage line for it (flags, JSON fields `next`, `owed`, `live`, `idle_since`, `stalled`). The build skill describes those fields, so this is only a discoverability gap.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] docs/REFERENCE.md:~965: the Stalled paragraph in the board section reflows awkwardly.

docs/REFERENCE.md:~965: the Stalled paragraph in the board section reflows awkwardly. The line "file that won't read, at any stage, or" is short, so the wrap looks like a leftover.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [correctness] scripts/sdlc.py (`_stalled_changes`): it infers `mode` from `(folder/"runs").is_dir()`, while the board and `cmd_status` take `mode` from the reading.

scripts/sdlc.py (`_stalled_changes`): it infers `mode` from `(folder/"runs").is_dir()`, while the board and `cmd_status` take `mode` from the reading. The two could disagree for a hand-built change that has a `runs/` folder; a shared helper would remove the second rule.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F6. [nit] [context] the list of `status`'s columns still stops at `■ Landing`, and `■ Stalled` appears only in a later paragraph.

docs/REFERENCE.md:910-912: the list of `status`'s columns still stops at `■ Landing`, and `■ Stalled` appears only in a later paragraph. Add `■ Stalled` after `■ Landing` in the list, or have the list point to that paragraph.

Evidence: docs/REFERENCE.md:910-912
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
