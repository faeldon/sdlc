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

## F1. [nit] [correctness] `test_the_set_passes_within_its_budget` asserts a wall-clock time (under 5 s) against a roughly 1.5 s run.

tests/test_static_gate.py:41: `test_the_set_passes_within_its_budget` asserts a wall-clock time (under 5 s) against a roughly 1.5 s run. It could flake on a loaded machine, and the factory runs several builds at once. A looser bound, or a time taken from the in-process run, would be steadier.

Evidence: tests/test_static_gate.py:41
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] nothing proves `conftest.py` calls `_keep_static`'s fixture refusal.

tests/test_static_gate.py: nothing proves `conftest.py` calls `_keep_static`'s fixture refusal. The builder's report says so, and only `offenders()` itself is tested.

Evidence: tests/test_static_gate.py
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [important] [correctness] two of the intent's guards have no test that fails when `conftest.py`'s wiring is removed.

tests/test_static_gate.py: two of the intent's guards have no test that fails when `conftest.py`'s wiring is removed. The intent says "the guard fails on a planted `tmp_path` test in the set", and "each id exists" is named as a guard too. `test_offenders_names_a_test_that_takes_a_fixture` and `test_missing_names_an_id_nothing_collected` call the `static_gate` helpers directly with stand-in items. If `_keep_static` stopped calling `missing()` or `offenders()` (or raising on them), both tests would still pass. The builder says the same: "No test proves that `conftest.py` actually calls the two refusal checks". Add end-to-end tests. Run a real `pytest --static --collect-only -p <plugin>`, where a small plugin module under `tests/` or a `tmp_path` on `PYTHONPATH` sets `static_gate.STATIC` to (a) the real set plus a nonexistent id, and (b) the real set plus a test that takes `tmp_path`. Assert exit 4 and that stderr names the id or test. A refusal that fires on the real set is already caught by `test_static_collects_exactly_the_set`.

Evidence: tests/test_static_gate.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] the 5 s budget is checked against pytest's own time under whatever load the gate has; the set takes about 1.6–2.5 s here, so a loaded shared machine could trip it

tests/test_static_gate.py:41: the 5 s budget is checked against pytest's own time under whatever load the gate has; the set takes about 1.6–2.5 s here, so a loaded shared machine could trip it

Evidence: tests/test_static_gate.py:41
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] `pytest_ignore_collect` returns True for every file the set doesn't name, so `--static --collect-only` on a named test file gives no hint that other files were skipped.

tests/conftest.py:177: `pytest_ignore_collect` returns True for every file the set doesn't name, so `--static --collect-only` on a named test file gives no hint that other files were skipped. A one-line comment would say so

Evidence: tests/conftest.py:177
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] the gate's step list reads "ruff, the formatter check, pytest, and `claude plugin validate`" and omits the new `pytest --static` step.

.sdlc/SDLC.md:65: the gate's step list reads "ruff, the formatter check, pytest, and `claude plugin validate`" and omits the new `pytest --static` step. It is still true, since the static step is a pytest run, so it is not a CHANGE.

Evidence: .sdlc/SDLC.md:65
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F7. [nit] [context] the gate's step list reads "ruff, the formatter check, pytest, and `claude plugin validate`" and leaves out the new `pytest --static` step.

.sdlc/SDLC.md:65: the gate's step list reads "ruff, the formatter check, pytest, and `claude plugin validate`" and leaves out the new `pytest --static` step. It is still true, since the static step is a pytest run, so it is not a CHANGE.

Evidence: .sdlc/SDLC.md:65
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
