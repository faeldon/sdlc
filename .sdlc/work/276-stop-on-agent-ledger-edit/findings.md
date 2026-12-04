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

## F1. [nit] [correctness] no test runs a resolver session, although `EDITS_ROLES` names it and the intent says the guard covers it

tests/test_factory_edits.py:1: no test runs a resolver session, although `EDITS_ROLES` names it and the intent says the guard covers it

Evidence: tests/test_factory_edits.py:1
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `text += ...` separator expression is a nested conditional that is hard to read; a small helper or an if/elif would be clearer

plugins/factory/scripts/factory.py:4189: the `text += ...` separator expression is a nested conditional that is hard to read; a small helper or an if/elif would be clearer

Evidence: plugins/factory/scripts/factory.py:4189
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [contract] Problem: the restore copy `runs/<name>.before` can be supplied by the agent.

plugins/factory/scripts/factory.py:4198: Problem: the restore copy `runs/<name>.before` can be supplied by the agent. It isn't in `WATCHED`, it isn't vouched, and `session_edits()` writes it only `if ... not copy.exists()`. Exploit: a builder (which has Write and Bash) writes its own `runs/decisions.md.before` holding the ledger with its `→ decided:` tick, in this session or an earlier one, then ticks `decisions.md`. The script keeps the agent's copy, and `edit_problems()` (line ~4229) tells the person to "restore it (as it was: runs/decisions.md.before)". Following that advice puts in place the very answer the check exists to refuse. The same path also cites a stale copy left from an earlier incident that the person has since cleared: restoring that one would wipe answers the person gave in between. Fix: tie the copy to the record. Either write it every time a section is recorded, to a name unique to the session (e.g. `runs/<name>.<session>.before`), or make `edit_problems()` cite a copy only when its sha256 equals that section's `WAS:` digest and otherwise say "restore it to WAS <digest>". Add a test where a pre-placed `.before` is not offered as the restore source.

Evidence: plugins/factory/scripts/factory.py:4198
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [contract] say that the check compares the files before and after each session and isn't a sandbox: a detached process the agent started writes after the snapshot

plugins/factory/README.md:477: say that the check compares the files before and after each session and isn't a sandbox: a detached process the agent started writes after the snapshot

Evidence: plugins/factory/README.md:477
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [nit] [correctness] nothing exercises `EDITS_ROLES`' `resolver`, or the path where `_claude` returns a `problem` and an edit together; both go through the same code as the builder path

tests/test_factory_edits.py: nothing exercises `EDITS_ROLES`' `resolver`, or the path where `_claude` returns a `problem` and an edit together; both go through the same code as the builder path

Evidence: tests/test_factory_edits.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the `runs/edited.md` entry says "decisions.md or spec.md", but the record can also name `runs/edited.md` itself, because `WATCHED` includes it.

plugins/factory/README.md:477: the `runs/edited.md` entry says "decisions.md or spec.md", but the record can also name `runs/edited.md` itself, because `WATCHED` includes it. A reader who sees that section won't be surprised.

Evidence: plugins/factory/README.md:477
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
