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

## F1. [important] [correctness] `_helper_findings()` starts only from names a portable test's body reads, so it misses a fixture the test requests as a parameter but never mentions.

tests/test_windows.py:339: `_helper_findings()` starts only from names a portable test's body reads, so it misses a fixture the test requests as a parameter but never mentions. The portable `test_uninstall_leaves_the_pre_setup_tree(bare, plugin)` runs the `plugin` fixture, whose writes at tests/test_setup_lifecycle.py:69, 70 and 73 have no `newline=`, and the new check passes it. Seed and extend the walk with the parameter names of each portable test and each reached fixture, and include `autouse=True` fixtures from the file and `conftest.py`. Fix those three writes and any others this turns up, and add a requested-but-unmentioned fixture to `test_an_unencoded_helper_of_a_portable_test_is_caught`.

Evidence: tests/test_windows.py:339
Class: code review, round 1
Disposition: fixed
By: code

## F2. [pre-existing] [correctness] `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`.

scripts/factory_records.py:824: `cost()` reads `runs/costs.jsonl` strictly with no `try`, so a byte that won't decode raises `UnicodeDecodeError` out of `card_reading()`. The build's `notes.md` records it too.

Evidence: scripts/factory_records.py:824
Class: code review, round 1
Disposition: recorded
By: code
