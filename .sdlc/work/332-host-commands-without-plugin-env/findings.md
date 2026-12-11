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

## F1. [pre-existing] [correctness] the scripts' own git calls (this commit loop, ship's commit, `rebase --continue`, the push) still inherit the plugin's environment.

scripts/closing.py:791: the scripts' own git calls (this commit loop, ship's commit, `rebase --continue`, the push) still inherit the plugin's environment. A host's git hook that calls a bare `python` therefore still gets the plugin's interpreter. The spec's R4 covers only `_sh(...)` children, so this is for a later change: give the git calls that fire hooks `host_env()`.

Evidence: scripts/closing.py:791
Class: code review, round 1
Disposition: recorded
By: code

## F2. [nit] [correctness] `CORE_HOST_CHILDREN` is a set of function names, so `cmd_release`'s two commands (`after_bump`, `prepare`) count as one, and losing sight of either would not fail the test; count the call sites per function

tests/test_modules.py:662: `CORE_HOST_CHILDREN` is a set of function names, so `cmd_release`'s two commands (`after_bump`, `prepare`) count as one, and losing sight of either would not fail the test; count the call sites per function

Evidence: tests/test_modules.py:662
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] no test covers `python_found()`'s `python3` fallback, so dropping it would pass; add a `PATH` holding only a fake `python3`

tests/test_hand_gate.py:625: no test covers `python_found()`'s `python3` fallback, so dropping it would pass; add a `PATH` holding only a fake `python3`

Evidence: tests/test_hand_gate.py:625
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] `Python:` is worked out after the check has run, though the spec's Design says before it; a check that creates or removes an interpreter on its `PATH` would be recorded wrongly.

plugins/factory/scripts/factory.py:5946: `Python:` is worked out after the check has run, though the spec's Design says before it; a check that creates or removes an interpreter on its `PATH` would be recorded wrongly. The same applies to `cmd_gate` in `scripts/sdlc.py`

Evidence: plugins/factory/scripts/factory.py:5946
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R9 requires the `Python:` line to come from the environment given to the check, and no test fails if it comes from `os.environ` instead.

tests/test_hand_gate.py: R9 requires the `Python:` line to come from the environment given to the check, and no test fails if it comes from `os.environ` instead. `test_the_record_names_the_python_the_check_finds` prepends `fakebin` to the whole `PATH`, so `python_found(os.environ)`, `python_found(child_env())` and `python_found(host_env())` all find the same file. Add a case where this process looks started in a fake plugin environment (monkeypatch `sys.prefix` and `sys.base_prefix`), that environment's `bin` holds a `python` first on `PATH`, and the person's `python` comes after it. Assert both gates' records name the person's.

Evidence: tests/test_hand_gate.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R9's `python3` fallback has no test; deleting `or shutil.which("python3", path=path)` from both copies leaves every new test passing, and the pin still matches.

tests/test_hand_gate.py: R9's `python3` fallback has no test; deleting `or shutil.which("python3", path=path)` from both copies leaves every new test passing, and the pin still matches. Add a case with a `PATH` folder holding only an executable `python3` (`python3.exe` on Windows) and assert `python_found()` returns it, for `sdlc` and `factory`.

Evidence: tests/test_hand_gate.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] nothing checks R10's `docs/REFERENCE.md` paragraph; a one-line assertion that it names `Python:` and `VIRTUAL_ENV`, or a `checks.md` section, would cover it

tests/test_modules.py:617: nothing checks R10's `docs/REFERENCE.md` paragraph; a one-line assertion that it names `Python:` and `VIRTUAL_ENV`, or a `checks.md` section, would cover it

Evidence: tests/test_modules.py:617
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] `test_the_docs_point_to_the_parking_module` now also checks `host_env()`, which its name doesn't say

tests/test_modules.py:620: `test_the_docs_point_to_the_parking_module` now also checks `host_env()`, which its name doesn't say

Evidence: tests/test_modules.py:620
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the hand gate's list of attempt lines (`Verdict:`, `Command:`, `Build:`, `Exit:`, `Seconds:`, `Tree:`) leaves out the new `Python:` line.

docs/REFERENCE.md:989: the hand gate's list of attempt lines (`Verdict:`, `Command:`, `Build:`, `Exit:`, `Seconds:`, `Tree:`) leaves out the new `Python:` line. It already left out `Waited:` before this change. Adding both, in the order written (`Exit:`, `Python:`, `Seconds:`, `Waited:`, `Tree:`), would complete it.

Evidence: docs/REFERENCE.md:989
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F10. [nit] [context] the bracketed list of host commands reads as complete but leaves out `retro.evidence`, `retro.indicators` and `retro.test_times`, which `_evidence()` now runs with `host_env()` too.

docs/REFERENCE.md:283: the bracketed list of host commands reads as complete but leaves out `retro.evidence`, `retro.indicators` and `retro.test_times`, which `_evidence()` now runs with `host_env()` too. "Every host command" is still true, so adding "the retrospective's commands" is enough.

Evidence: docs/REFERENCE.md:283
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [contract] the reworked hunk leaves one line over the 100-column width of the rest of the paragraph ("`Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, the main checkout and the change's checkout"); rewrap it

docs/REFERENCE.md:990: the reworked hunk leaves one line over the 100-column width of the rest of the paragraph ("`Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, the main checkout and the change's checkout"); rewrap it

Evidence: docs/REFERENCE.md:990
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security
