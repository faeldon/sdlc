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

## F1. [nit] [correctness] When only one snapshot has a `session`, the session kinds report `appeared` and `disappeared` as empty lists instead of saying there is nothing to compare.

scripts/retro.py:5985: When only one snapshot has a `session`, the session kinds report `appeared` and `disappeared` as empty lists instead of saying there is nothing to compare. The report text covers this with "one snapshot" only when there is no earlier snapshot at all. A first probe taken after earlier non-probed snapshots reads "no built-in appeared or went", which is slightly misleading. Add a `probed.before is None` case to `_harness_text()`.

Evidence: scripts/retro.py:5985
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_claude_text()` returns the stdout of a nonzero `-p` exit without a reason.

scripts/retro.py:5700: `_claude_text()` returns the stdout of a nonzero `-p` exit without a reason. `_probe_session()` then reports "printed no init event", which is accurate but hides the exit code.

Evidence: scripts/retro.py:5700
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the R9 and R13–R14 tests aren't marked `portable`, though their readers are pure, because that file's helpers name no encoding; the `test_harness.py` portable test partly covers it

tests/test_retro.py:7265: the R9 and R13–R14 tests aren't marked `portable`, though their readers are pure, because that file's helpers name no encoding; the `test_harness.py` portable test partly covers it

Evidence: tests/test_retro.py:7265
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the register-entry section lists `Priority:` and `Origin:` but not the new `Evaluates:` key.

docs/REFERENCE.md:831: the register-entry section lists `Priority:` and `Origin:` but not the new `Evaluates:` key. The key is documented only in the harness paragraph (about line 1975), so a reader of the entry format would miss it. One pointer sentence there would close the gap.

Evidence: docs/REFERENCE.md:831
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] the added `harness` makes the line run past the wrap width the neighbouring lines keep.

docs/REFERENCE.md:563: the added `harness` makes the line run past the wrap width the neighbouring lines keep. Rewrap it.

Evidence: docs/REFERENCE.md:563
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] no test pins that `_names` and `_kind_names` stay distinct, so a future same-name collision would only surface through the bugs tests

tests/test_retro.py: no test pins that `_names` and `_kind_names` stay distinct, so a future same-name collision would only surface through the bugs tests

Evidence: tests/test_retro.py
Class: test review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F7. [nit] [context] docs/REFERENCE.md:~2000: the sentence on the Trust band's *What Claude Code offers* section is the only claim I didn't verify against `retro.py`'s report renderer.

docs/REFERENCE.md:~2000: the sentence on the Trust band's *What Claude Code offers* section is the only claim I didn't verify against `retro.py`'s report renderer.

Evidence: reviews/land-2/docs.md
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
