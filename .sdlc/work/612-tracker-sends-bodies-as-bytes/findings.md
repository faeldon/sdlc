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

## F1. [nit] [correctness] tests/test_windows.py:~250: the test reads `out.args[2:]`, which fits only because the stand-in is swapped in as `[python, fake, ...]`.

tests/test_windows.py:~250: the test reads `out.args[2:]`, which fits only because the stand-in is swapped in as `[python, fake, ...]`. That makes it a little fragile.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] the new test isn't marked `@pytest.mark.portable` the way the intent's Outcome asks (unless the module marks it portable as a whole), so CI's Windows job might skip the one platform where the bug happens

tests/test_windows.py:257: the new test isn't marked `@pytest.mark.portable` the way the intent's Outcome asks (unless the module marks it portable as a whole), so CI's Windows job might skip the one platform where the bug happens

Evidence: tests/test_windows.py:257
Class: security review, round 1
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: security

## F3. [nit] [correctness] On macOS and Linux the test passes against the old code too, since a text-mode stdin doesn't translate newlines there.

tests/test_windows.py:246: On macOS and Linux the test passes against the old code too, since a text-mode stdin doesn't translate newlines there. Only the Windows job can fail it, which is what the Outcome asks for. Dropping `.encode("utf-8")` from `input=` would not fail it on POSIX either.

Evidence: tests/test_windows.py:246
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the Windows invariant says every text-mode `subprocess.run` names `encoding="utf-8"`.

AGENTS.md:434: the Windows invariant says every text-mode `subprocess.run` names `encoding="utf-8"`. It stays true, because `_gh()` is now bytes-mode and names none. A clause saying a body sent to `gh` goes as bytes would help the next person who sees `_gh()` and reads it as a violation. The docstring on `_gh()` already says this.

Evidence: AGENTS.md:434
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
