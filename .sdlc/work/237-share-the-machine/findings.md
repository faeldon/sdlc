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

## F1. [nit] [correctness] the retro `wait` sentence edited for the memory wait is now one very long line, far past the wrapping of its neighbours.

docs/REFERENCE.md: the retro `wait` sentence edited for the memory wait is now one very long line, far past the wrapping of its neighbours. Rewrap it.

Evidence: docs/REFERENCE.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] the hand gate checks the bound before it prints the "waiting for memory" line, while `factory.py` prints first.

scripts/sdlc.py:3433: the hand gate checks the bound before it prints the "waiting for memory" line, while `factory.py` prints first. A hand gate that is still short of memory at the bound says nothing before it refuses. This is harmless, since the refusal names memory. Matching the order would keep the two copies identical.

Evidence: scripts/sdlc.py:3433
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `_cores` and `_readings` are copied in three test files (`test_factory_gate.py`, `test_factory_park.py`, `test_hand_gate.py`), so a fourth caller would need a fourth copy

tests/test_hand_gate.py:1: `_cores` and `_readings` are copied in three test files (`test_factory_gate.py`, `test_factory_park.py`, `test_hand_gate.py`), so a fourth caller would need a fourth copy

Evidence: tests/test_hand_gate.py:1
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [important] [correctness] the first `grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md` returns 1 on this machine's grep, so `accept` would fail.

.sdlc/work/237-share-the-machine/checks.md:12: the first `grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md` returns 1 on this machine's grep, so `accept` would fail. BSD grep treats the `$` before `{` as an anchor in a basic regex, although the line is in REFERENCE.md at line 240. Use `grep -qF` or `[$]{SDLC_CPUS:-auto}`. The `grep -q 'pytest -n "${SDLC_CPUS:-auto}"'` line in the README check has the same problem if it reaches `plugins/factory/README.md`; as written it checks only REFERENCE.md.

Evidence: .sdlc/work/237-share-the-machine/checks.md:12
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F5. [nit] [context] the edited `wait` line runs well past the 100-column wrap the rest of the file keeps, so re-wrap it.

docs/REFERENCE.md:1464: the edited `wait` line runs well past the 100-column wrap the rest of the file keeps, so re-wrap it.

Evidence: docs/REFERENCE.md:1464
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [context] the edited `wait` line still runs well past the 100-column wrap the rest of the file keeps, so re-wrap it.

docs/REFERENCE.md:1464: the edited `wait` line still runs well past the 100-column wrap the rest of the file keeps, so re-wrap it.

Evidence: docs/REFERENCE.md:1464
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
