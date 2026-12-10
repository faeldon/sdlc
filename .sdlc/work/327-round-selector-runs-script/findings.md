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

Fresh review: ran, on the fixes since round 1
Security review: ran
Docs review: ran

## F1. [important] [correctness] A script's path held on a loaded module isn't read, so tests that start `factory.py` or `sdlc.py` that way are skipped

Rule (e) misses a test that starts a script through an attribute of the module it loaded:
`tests/test_autopilot.py` runs `[factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot",
…]`, and `tests/test_records_ledger.py` starts `factory.__file__` and `sdlc.__file__`. `_strings()`
reads no `ast.Attribute`, so neither file is picked on a script change, though the intent's first
Outcome says a call whose argv names a script's path selects it. The old text rule missed both too,
so this is no regression, but it is this change's own Outcome. Round 1's code and behaviour
reviewers raised it as a CHANGE; its arbiter never ran.

Evidence: .sdlc/round-tests.py:316-345 (`_strings()`, no `ast.Attribute` branch); tests/test_autopilot.py:2144; tests/test_records_ledger.py:208
Class: A reader built for one shape (REVIEW.md's new first bullet): the argv reader takes names and constants, not a module's attribute.
Disposition: fixed

## F2. [nit] [correctness] The docstring says every rule widens on doubt, and notes.md calls `test_board_browser` a non-starter

The module docstring (line 10) says "Every rule only widens: any doubt prints `tests/`", but rule (e)
picks nothing when it can't read an argv (a parameter, an unknown call's result, an alias of
`subprocess.run`). notes.md says so, and goes when the change closes. And notes.md:20 lists
`test_board_browser` among the files that only say `--script`, though its fixture runs
`tests/fixtures/board/build.sh`, which runs `uv run --script sdlc.py gate`.

Evidence: .sdlc/round-tests.py:10, :25-29; .sdlc/work/327-round-selector-runs-script/notes.md:20, :48-51; tests/fixtures/board/build.sh:67
Class: A doc claim the change made false; the same as round 1's docs nit and the fresh review's F1.
Disposition: fixed
By: fresh

## F3. [nit] [correctness] `_joined()`'s size guard narrows the result, but its comment says it widens

Past 256 combinations the loop breaks before the later sides, so a script's path in a later part
of an f-string or a `/` join is lost and the file isn't picked. The comment "what's kept still
widens" says the opposite.

Evidence: .sdlc/round-tests.py:307-313
Class: A guard that narrows in a selector whose rule is to widen on doubt; the only one in the diff.
Disposition: fixed
By: fresh

## F4. [nit] [correctness] `joinpath()` and `Path(a, b)` read their arguments apart, never joined

`joinpath` and `Path` are in `PATH_CALLS`, but a call's arguments are unioned, so
`ROOT.joinpath("scripts", "app.py")` and `Path(ROOT, "scripts", "app.py")` are not read as a
script's path, while `ROOT / "scripts" / "app.py"` is.

Evidence: .sdlc/round-tests.py:330-339
Class: A reader built for one shape (round 1's code nit, probed: both False).
Disposition: fixed

## F5. [nit] [correctness] Four branches of the new reader have no case that fails without them

No fixture starts a script with `check_call` or `call`; the method form of `PATH_CALLS`
(`SCRIPT.as_posix()`) has only a negative case; every fixture path is under `scripts/`, none under
`.sdlc/`; and no case proves a test reaching a starting helper only as a fixture parameter. Dropping
any of these passes the suite.

Evidence: .sdlc/round-tests.py:60, :335, :353, :418; tests/test_round_tests.py:233-256
Class: A test that passes without the code (round 1's test nits, four of a kind).
Disposition: fixed

## F6. [nit] [correctness] `_joined()`'s guard still loses a path no single part of which names a script

Past 256 combinations the guard now returns the product so far and every side's strings, unjoined.
For `ROOT / "scripts" / "app.py"` with `ROOT` holding more than 256 values, that is `"scripts"` and
`"app.py"`, never `"scripts/app.py"`, which `kind()` reads as no script, so the test is dropped:
the guard still narrows, against its comment and the docstring's "every rule widens on doubt".

Evidence: .sdlc/round-tests.py:320-321, :10; `_names_script()` at :359-367
Class: A guard that narrows in a selector whose rule is to widen on doubt; F3's fault, now smaller.
Disposition: recorded
By: fresh

## F7. [nit] [context] notes.md's rule (e) counts predate F1's fix, which now picks two more files

F1's fix makes rule (e) pick `test_autopilot` and `test_records_ledger`, but notes.md still gives
rule (e)'s count as 15, says it "added five" and names five, all measured before the fix; the
intent's fourth Outcome asks the notes for these counts.

Evidence: .sdlc/work/327-round-selector-runs-script/notes.md:10-26; tests/test_autopilot.py:2144; tests/test_records_ledger.py:208-209
Class: A doc claim the change made false; the only one.
Disposition: recorded
By: fresh
