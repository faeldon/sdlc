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

## F1. [nit] [correctness] `released_by()` reads the ledger once, but `_start_out()` reads it again for each approving held change.

plugins/factory/scripts/landing.py:2587: `released_by()` reads the ledger once, but `_start_out()` reads it again for each approving held change. That means a second `closes()` walk and `_open_names()` each time. It only costs anything once a ledger exists. Pass the lines through, or accept it.

Evidence: plugins/factory/scripts/landing.py:2587
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `words_path.unlink()` runs after the row is written.

plugins/factory/scripts/factory.py:7512: `words_path.unlink()` runs after the row is written. If it raises, the command crashes and the line is already recorded, so the person resends and gets a duplicate. Wrap it in `suppress(OSError)`, which the spec's own "second line the person can close" trade-off already accepts.

Evidence: plugins/factory/scripts/factory.py:7512
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F3. [nit] [contract] `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

scripts/factory_records.py:397: `read_instructions()` should reject a row whose `names`/`points` aren't lists of str or whose `words` isn't a str, so one bad row can't crash status, start or the board

Evidence: scripts/factory_records.py:397
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F4. [nit] [contract] `--names` checks a change number with `str.isdigit()`, which accepts digits like `²` or `١٢٣` that `int()` or `names_change()` may then mishandle.

plugins/factory/scripts/factory.py:7539: `--names` checks a change number with `str.isdigit()`, which accepts digits like `²` or `١٢٣` that `int()` or `names_change()` may then mishandle. The spec names `DEP_ID_RE`, so use it

Evidence: plugins/factory/scripts/factory.py:7539
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [contract] `instruction_line()` prints `words` raw to the terminal.

scripts/sdlc.py:4203: `instruction_line()` prints `words` raw to the terminal. A row carrying ANSI or control characters (only possible if forged, since `json.dumps` escapes them on write) could rewrite the status display. Strip C0/C1 control characters before printing

Evidence: scripts/sdlc.py:4203
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [nit] [correctness] `test_two_writers_never_share_an_id` calls `append_instruction` directly.

tests/test_supervisor.py:378: `test_two_writers_never_share_an_id` calls `append_instruction` directly. A concurrent `cmd_instruct` run would also cover the words-file removal under the lock.

Evidence: tests/test_supervisor.py:378
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] the "say why" → "see" rewording of the update-hook sentence has nothing to do with this change.

docs/REFERENCE.md:543: the "say why" → "see" rewording of the update-hook sentence has nothing to do with this change. It reads fine, but it is unrelated churn.

Evidence: docs/REFERENCE.md:543
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
