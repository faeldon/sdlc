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

## F1. [nit] [correctness] the old drawer test now asserts only `Copy` before any click.

tests/test_board_browser.py:539: the old drawer test now asserts only `Copy` before any click. That is fine, since the new tests do the clicking.

Evidence: tests/test_board_browser.py:539
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `CLOSE_HIDDEN` leaves out category `Cc`.

plugins/factory/scripts/landing.py:957: `CLOSE_HIDDEN` leaves out category `Cc`. `json.dumps(..., ensure_ascii=False)` escapes only characters below U+0020, so DEL (U+007F) and the C1 controls (U+0080–U+009F) still reach the question raw. U+0085 (NEL) is a line break to Python's `str.splitlines()` (`"a\x85b".splitlines() == ['a', 'b']`), the same break the change closes for Zl and Zp. U+009B is an 8-bit CSI to terminals that act on C1 controls. The fix is to add `"Cc"` to `CLOSE_HIDDEN` and a `\x85` case to `test_a_close_value_escapes_hidden_characters`. A plain value still renders byte for byte, because `json.dumps` has already escaped every Cc below U+0020

Evidence: plugins/factory/scripts/landing.py:957
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security
