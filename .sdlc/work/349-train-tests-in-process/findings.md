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

## F1. [important] [contract] The spec, under *Contracts touched* ("The scripts run on Windows"), says the guard and the parity tests that need no shebang `claude` are marked `portable`.

tests/test_land.py:148: The spec, under *Contracts touched* ("The scripts run on Windows"), says the guard and the parity tests that need no shebang `claude` are marked `portable`. Only the guard test is. `test_in_process_sdlc_answers_as_the_script_does` (line 148) and `test_in_process_sdlc_gets_the_env_the_script_would` (line 161) need no stand-in `claude`, and `plan.md` records no departure. Without the mark, Windows CI runs the existing portable tests through the stand-in but never checks that it matches the real call there. Add `@pytest.mark.portable` to both.

Evidence: tests/test_land.py:148
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `_DEPTH[0] += 1` comes after `os.chdir` and the env swap inside the `try`, but the `finally` always decrements.

tests/in_process.py:149: `_DEPTH[0] += 1` comes after `os.chdir` and the env swap inside the `try`, but the `finally` always decrements. A missing `cwd` leaves the counter at -1 for the rest of that worker, so `git_calls()` then counts a later call's in-process git calls. Increment just before the `try`.

Evidence: tests/in_process.py:149
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] the `("board", "_HISTORY")` reset does nothing, because `sdlc` has no `board` attribute (`_load_board()` loads a fresh module on each call).

tests/in_process.py:46: the `("board", "_HISTORY")` reset does nothing, because `sdlc` has no `board` attribute (`_load_board()` loads a fresh module on each call). The comment above says `sdlc` binds it; correct the comment or drop the entry.

Evidence: tests/in_process.py:46
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] the docstring says "each reset one is emptied", but the test asserts only `_TRUNKS` and `_READERS`.

tests/test_land.py:265: the docstring says "each reset one is emptied", but the test asserts only `_TRUNKS` and `_READERS`.

Evidence: tests/test_land.py:265
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R6 has no test for this file's `_in_process` fixture.

tests/test_train.py: R6 has no test for this file's `_in_process` fixture. If it were deleted or its condition inverted, every test would still pass as child processes, as they did before the change, and the speed-up would be lost without any failure. `test_the_boundary_set_is_named` only compares markers, and the R7 and R8 tests in `test_land.py` only exercise that file's fixture. Add an unmarked test in `test_train.py` asserting that a script process is refused (`InProcessRefused`), or that `factory._sdlc` and `factory.landing._run_one` and `_run_group` are the stand-ins.

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] `test_an_in_process_step_answers_in_the_loops_shapes` and the marker test don't pin what R3 says a step gets and returns.

tests/test_land.py: `test_an_in_process_step_answers_in_the_loops_shapes` and the marker test don't pin what R3 says a step gets and returns. `_run_one`'s third value is only checked with `isinstance(said, str)`, so returning `out` alone or `err` alone passes. Every step there runs with `cwd == main == root`, so a stand-in that used `main` in place of the member's `cwd` passes both tests. `sys.argv`, the empty stdin and the full `os.environ` are never asserted. Stub `factory.main` to record `sys.argv`, `os.getcwd()`, `dict(os.environ)` and `sys.stdin.read()`. Call it with a `cwd` other than `main`, including two group members with different ones, and assert `argv == [str(factory.FACTORY_SCRIPT), *argv]` and the env equals `landing._run_env(main)` without the markers `take_markers()` removes, if the stub calls it. Also assert that `said` is stderr when there is some and stdout when there is none.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R12 has no test or check that would fail without it, and there is no `checks.md`.

.sdlc/work/349-train-tests-in-process/checks.md: R12 has no test or check that would fail without it, and there is no `checks.md`. Add a section that greps `real_processes` in `docs/CONTRIBUTING.md`, `pyproject.toml` and `tests/in_process.py` one file at a time, because one `grep` over all three exits 0 when any one matches. It should also join the lines of `tests/train_driver.py` and squeeze its spaces before asserting that the old "can't reach the agents" sentence is gone. Add R10's and R11's two Verification commands as sections too, asserting empty output.

Evidence: .sdlc/work/349-train-tests-in-process/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F8. [nit] [correctness] `LOOP_MARKERS` is empty before the step, so dropping `factory.LOOP_MARKERS.update(markers)` from `_as_a_child` still passes; seed one entry first

tests/test_land.py:352: `LOOP_MARKERS` is empty before the step, so dropping `factory.LOOP_MARKERS.update(markers)` from `_as_a_child` still passes; seed one entry first

Evidence: tests/test_land.py:352
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] the cache scan matches names without their module, so a new `_READERS` or `_TRUNKS` in another script counts as reset when it isn't; compare `(file, name)` pairs

tests/test_land.py:303: the cache scan matches names without their module, so a new `_READERS` or `_TRUNKS` in another script counts as reset when it isn't; compare `(file, name)` pairs

Evidence: tests/test_land.py:303
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [correctness] `("board", "_HISTORY")` is never reached, because `sdlc` has no `board` attribute and `_load_board()` builds a fresh module each time; `_bound` skips it silently

tests/in_process.py:48: `("board", "_HISTORY")` is never reached, because `sdlc` has no `board` attribute and `_load_board()` builds a fresh module each time; `_bound` skips it silently

Evidence: tests/in_process.py:48
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [context] "A new module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts fails" says slightly more than the test does.

docs/CONTRIBUTING.md:107: "A new module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts fails" says slightly more than the test does. `_module_empties()` in `tests/test_land.py` only sees names bound to an empty literal (or `set()`, `dict()`, `list()`, `threading.local()`, `None`) in `scripts/*.py` and `plugins/factory/scripts/*.py`. It doesn't read `scripts/trackers/`, and it wouldn't see a `defaultdict` or a cache decorator. Saying "a new empty module-level binding in those two folders goes in `RESET`, or in `EXEMPT` with its reason" would be exact.

Evidence: docs/CONTRIBUTING.md:107
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] `RESET` can only reach `sdlc.py` and the modules bound to it as attributes, because `_bound()` in `tests/in_process.py` does `getattr(sdlc, name)`.

docs/CONTRIBUTING.md:108: `RESET` can only reach `sdlc.py` and the modules bound to it as attributes, because `_bound()` in `tests/in_process.py` does `getattr(sdlc, name)`. A `factory.py` cache listed as `("factory", …)` would be skipped silently, and the reset test would still pass. No such cache exists among the names the test finds today, so the sentence isn't false yet. The fix would be in the helper rather than the doc.

Evidence: docs/CONTRIBUTING.md:108
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [important] [correctness] the R10 check ("No plugin script or adoption test changes") diffs from `git merge-base main HEAD`.

.sdlc/work/349-train-tests-in-process/checks.md: the R10 check ("No plugin script or adoption test changes") diffs from `git merge-base main HEAD`. That fails for reasons outside this change when a landing train stacks it on an earlier change. There `main` hasn't moved, so the merge base is main's tip and the diff includes every earlier stacked change's commits. One edit under `scripts/` or `plugins/` among them fails the rerun, and the landing stops with "ship it by hand". Diff from this change's own base instead: the parent of the first commit in `main..HEAD` that touches `.sdlc/work/349-train-tests-in-process`, or `HEAD` when there is none yet. For example: `first=$(git log --reverse --format=%H main..HEAD -- .sdlc/work/349-train-tests-in-process | head -n 1); base=${first:+$first^}; test -z "$(git diff --name-only "${base:-HEAD}" -- scripts plugins tests/test_adoption.py tests/uv_run.py)"`.

Evidence: .sdlc/work/349-train-tests-in-process/checks.md
Class: test review, round 2
Disposition: recorded
By: test
