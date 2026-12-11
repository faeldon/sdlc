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

## F1. [important] [correctness] R4's "module-level change" branch has no test that would fail without it.

tests/test_round_tests.py:343: R4's "module-level change" branch has no test that would fail without it. Dropping `loose or` from `.sdlc/round-tests.py:569` leaves every test green: the module-level tests use `app.py`, which has no `main()`, so `not _has_main()` already widens, and `ENTRY` only edits function bodies. In `test_a_process_starting_test_waits_for_an_entry_point`, add a case that changes only a module-level line of `entry.py` (for example, prepend `import os`) and asserts `tests/test_whole.py` is picked.

Evidence: tests/test_round_tests.py:343
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] R3's `args=` position has no test.

tests/test_round_tests.py:225: R3's `args=` position has no test. Removing `.sdlc/round-tests.py:511` fails nothing. Add an `ARGV` case that holds the name only as `go(args=["tidy"])`.

Evidence: tests/test_round_tests.py:225
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] deleting a `@command` definition from a script that has `main()` now skips the process-starting tests, because the removed name is no longer in `commands()` or read by anything.

.sdlc/round-tests.py:537: deleting a `@command` definition from a script that has `main()` now skips the process-starting tests, because the removed name is no longer in `commands()` or read by anything. Set `starters` in `select()` when a changed name is no longer defined in its script, which widens on doubt, and test it

Evidence: .sdlc/round-tests.py:537
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] `callers()` has no user left in the selector or its tests.

.sdlc/round-tests.py:259: `callers()` has no user left in the selector or its tests. Delete it; `_reach()` stays for `runners()`

Evidence: .sdlc/round-tests.py:259
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] in the module docstring, `(starts_script())` now follows "or that won't parse", so it reads as if it describes parsing.

.sdlc/round-tests.py:33: in the module docstring, `(starts_script())` now follows "or that won't parse", so it reads as if it describes parsing. Move it after "starts a script as a process"

Evidence: .sdlc/round-tests.py:33
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [important] [correctness] R3's `args=` position has no test.

tests/test_round_tests.py: R3's `args=` position has no test. With the `k.arg == "args"` line in `argv_strings()` removed, the scratch-repo tests still pass (32 passed). Add `"tests/test_args_kw.py": 'def test_it():\n    go(args=["tidy"])\n'` to `ARGV`.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R4's "a module-level change still picks the process-starting tests" has no test for a script that has a `main()`.

tests/test_round_tests.py: R4's "a module-level change still picks the process-starting tests" has no test for a script that has a `main()`. With `loose or` removed from `starters = starters or loose or not _has_main(...)`, the same tests still pass (32 passed), because the only module-level case edits `app.py`, which has no `main()`. In `test_a_process_starting_test_waits_for_an_entry_point`, add a case that writes `"import os\n" + ENTRY` to `scripts/entry.py` and asserts `tests/test_whole.py` is picked.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [nit] [correctness] R1's boundary is untested: both hub tests use `HUB_READERS + 1` readers, so changing `<= hub` to `< hub` still passes; add a definition with exactly `HUB_READERS` readers whose reader's test is picked

tests/test_round_tests.py:181: R1's boundary is untested: both hub tests use `HUB_READERS + 1` readers, so changing `<= hub` to `< hub` still passes; add a definition with exactly `HUB_READERS` readers whose reader's test is picked

Evidence: tests/test_round_tests.py:181
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F9. [nit] [correctness] the R5 caps equal today's counts for several definitions (`cmd_ready` 24 of 24), so a later change that only adds a test file starting a script would turn this red; D1 set the numbers, so this is for a later look at the shape of the bound

tests/test_round_tests.py:603: the R5 caps equal today's counts for several definitions (`cmd_ready` 24 of 24), so a later change that only adds a test file starting a script would turn this red; D1 set the numbers, so this is for a later look at the shape of the bound

Evidence: tests/test_round_tests.py:603
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [correctness] nothing tests that `argv_strings()` returns every word of a test file that won't parse, the widening the spec's design names

tests/test_round_tests.py:236: nothing tests that `argv_strings()` returns every word of a test file that won't parse, the widening the spec's design names

Evidence: tests/test_round_tests.py:236
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [context] the new "or that won't parse (`starts_script()`): it imports `uv_run`…" runs two sentences together, so "it imports" reads as the unparsable script rather than the test that counts as starting one.

.sdlc/round-tests.py:31: the new "or that won't parse (`starts_script()`): it imports `uv_run`…" runs two sentences together, so "it imports" reads as the unparsable script rather than the test that counts as starting one. End the sentence after "won't parse", then begin "A test starts a script (`starts_script()`) when it imports…".

Evidence: .sdlc/round-tests.py:31
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [correctness] `select_names()`'s docstring says `starters` means "a changed script with a module-level change, or no `main()`", but `select()` now also sets it for a deleted definition or a script that won't parse (`_entry_known()`).

.sdlc/round-tests.py:521: `select_names()`'s docstring says `starters` means "a changed script with a module-level change, or no `main()`", but `select()` now also sets it for a deleted definition or a script that won't parse (`_entry_known()`). Add those two cases to the parenthesis

Evidence: .sdlc/round-tests.py:521
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [context] `select_names()`'s docstring glosses `starters` as "a changed script with a module-level change, or no `main()`".

.sdlc/round-tests.py:522: `select_names()`'s docstring glosses `starters` as "a changed script with a module-level change, or no `main()`". Since the rework, `select()` also sets it for a deleted definition (`_entry_known()`). Add "a deleted definition" to the parenthesis.

Evidence: .sdlc/round-tests.py:522
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
