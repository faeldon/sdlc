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

## F1. [nit] [correctness] nothing fails if `_serve` or `shots` starts passing `jobs` to `child_env()`.

tests/test_modules.py:695: nothing fails if `_serve` or `shots` starts passing `jobs` to `child_env()`. That would give `[ui] serve` or `shoot` an `SDLC_CPUS` against R10 and REFERENCE.md's "nothing else is given it". `test_every_host_command_gets_child_env` accepts any `child_env(...)` call, and only setup has a behaviour test. Have it also assert that the calls in `_run_setup`, `_serve` and `shots` take no argument, and those in `_run_check` and `_claude` take one

Evidence: tests/test_modules.py:695
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are still missing from `SCRIPTS`.

tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are still missing from `SCRIPTS`. The spec asked for this name and body, and `notes.md` already records the gap. Adding the two and asserting over a glob of `plugins/factory/scripts/*.py` would make the name true

Evidence: tests/test_windows.py:336
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] R9 and R10 say `_serve` and `shots` pass no `jobs`, so the UI commands get no `SDLC_CPUS` from the script, but no test would fail if either passed `child_env(2)`; extend `test_every_host_command_gets_child_env` to assert the `child_env` call has no arguments in `_run_setup`, `_serve` and `shots`, and passes `jobs` in `_run_check` and `_claude`

tests/test_modules.py:693: R9 and R10 say `_serve` and `shots` pass no `jobs`, so the UI commands get no `SDLC_CPUS` from the script, but no test would fail if either passed `child_env(2)`; extend `test_every_host_command_gets_child_env` to assert the `child_env` call has no arguments in `_run_setup`, `_serve` and `shots`, and passes `jobs` in `_run_check` and `_claude`

Evidence: tests/test_modules.py:693
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are factory modules missing from `SCRIPTS`, so the name claims more than it proves (the spec chose the name, and `notes.md` already records the omission)

tests/test_windows.py:336: `test_every_factory_module_is_a_windows_script` checks only `parking.py`, while `run_state.py` and `autopilot.py` are factory modules missing from `SCRIPTS`, so the name claims more than it proves (the spec chose the name, and `notes.md` already records the omission)

Evidence: tests/test_windows.py:336
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [pre-existing] [context] it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup.

AGENTS.md:317: it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup. `shots` also runs the host's `[ui] serve` and `[ui] shoot` (`_serve()`, `shots()`). This was true before this diff. The diff's new `plugins/factory/README.md` paragraph lists both correctly.

Evidence: AGENTS.md:317
Class: docs review, round 1
Disposition: recorded
By: docs

## F6. [nit] [context] "Every host command the factory runs (…)" reads as covering all of them, but the worktree setup, UI server and screenshot command are not given an `SDLC_CPUS` share.

docs/REFERENCE.md:228: "Every host command the factory runs (…)" reads as covering all of them, but the worktree setup, UI server and screenshot command are not given an `SDLC_CPUS` share. Naming the check and the build instead of "every host command" would remove the doubt.

Evidence: docs/REFERENCE.md:228
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
