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

## F1. [important] [correctness] [correctness] R7 fails when a name in the passed value is also the callee's parameter name.

.sdlc/round-tests.py:828: [correctness] R7 fails when a name in the passed value is also the callee's parameter name. With `def _f(d): d.glob("*.md")`, the caller `d = ROOT / "skills"; _f(d / "ship")` gives `lists(..., "skills/ship/SKILL.md")` False, and so do `_f(d=d / "ship")` and `def _g(d): _f(d / "ship")` called as `_g(ROOT / "skills")`. The same code with the caller's local named `base` gives True.

Evidence: .sdlc/round-tests.py:828
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] [correctness] R4 loses tests that read a shared-name file through a tests' helper.

.sdlc/round-tests.py:1357: [correctness] R4 loses tests that read a shared-name file through a tests' helper. An edit to `templates/spec.md` or `templates/plan.md` no longer picks `test_factory_depth.py`, `test_factory_loop.py` or `test_factory_decisions.py`. All three call `_upgraded()` in `tests/factory_helpers.py`, which reads `ROOT / "templates" / "spec.md"` and `plan.md`. Before this change the bare file name picked them, so a round can now go green on a template edit that the landing then fails.

Evidence: .sdlc/round-tests.py:1357
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `_helper_trees()` has no caller left now that `_helpers()` replaces it; delete it

.sdlc/round-tests.py:615: `_helper_trees()` has no caller left now that `_helpers()` replaces it; delete it

Evidence: .sdlc/round-tests.py:615
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [important] [correctness] R4's "string constant ending in `<parent>/<name>`" has no test that would fail without it.

tests/test_round_tests.py: R4's "string constant ending in `<parent>/<name>`" has no test that would fail without it. `test_factory_path.py` holds the full path, so the plain path needle picks it anyway. With the `endswith` branch removed, a suffix-only reader isn't read. Add a shared-name reader whose only tie is such a string, for example `ROOT / "plugins" / "factory/README.md"`, and assert it is picked.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] `test_a_helper_parameter_is_read_from_its_callers` doesn't prove that `select()` uses `helper_listers()`.

tests/test_round_tests.py: `test_a_helper_parameter_is_read_from_its_callers` doesn't prove that `select()` uses `helper_listers()`. `test_md_helper.py` holds `"ship"`, a folder needle for `skills/ship/SKILL.md`, so it is picked even with `code_names(text) & listers` removed. Use a path whose name and folders the test never says, such as `md(ROOT / "docs")` against `docs/guide.md`.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R8's `reads_source()` reading of the `--script` marker has no test.

tests/test_round_tests.py: R8's `reads_source()` reading of the `--script` marker has no test. Removing `if s == LOST_SCRIPT: return True` only shrinks picks, so `PROSE_CAP` still passes. Assert that `reads_source()` is True for a test whose read path overflows `_joined()`, against a script that none of its strings names.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] `test_a_joined_overflow_still_names_a_script` passes its `_folders()` half without the `**` marker.

tests/test_round_tests.py: `test_a_joined_overflow_still_names_a_script` passes its `_folders()` half without the `**` marker. With the guard returning the sides alone, `_listed()` still finds `skills/ship/SKILL.md`. Assert `"**" in folders`, or use a path that the unjoined sides can't list.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] two of R9's case-building rules have no test.

tests/test_round_tests.py: two of R9's case-building rules have no test. No case has all its touched definitions deleted (it should be dropped and counted on stderr). The only `land-*.gate.md` in the scratch history names no test file, so dropping land records from `RECORD_RE` would pass. Add a land record with a failing test, and a change whose touched definitions are all gone.

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] the `shares` token can't fail, because the docstring at HEAD already contains it ("a local that shares its name").

.sdlc/work/373-round-gate-narrows/checks.md: the `shares` token can't fail, because the docstring at HEAD already contains it ("a local that shares its name"). R14's shared-file-name sentence could be removed and the check would stay green. Grep a token only the new sentence has, such as `tracked path shares`; the check already joins lines and squeezes spaces.

Evidence: .sdlc/work/373-round-gate-narrows/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [correctness] `_shared_name_read()`'s `joinpath` and `Path(...)` forms are untested; only the `/` join is exercised

tests/test_round_tests.py: `_shared_name_read()`'s `joinpath` and `Path(...)` forms are untested; only the `/` join is exercised

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] no corpus case reads a change folder under the old `work/`, which R9 names

tests/test_round_tests.py: no corpus case reads a change folder under the old `work/`, which R9 names

Evidence: tests/test_round_tests.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [context] the docstring says the builder saves the output as `.sdlc/round-corpus.json` but doesn't give the command, which is only in the comment in `tests/test_round_tests.py` above `CORPUS_FILE`; add `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json` here too

.sdlc/round-corpus.py:22: the docstring says the builder saves the output as `.sdlc/round-corpus.json` but doesn't give the command, which is only in the comment in `tests/test_round_tests.py` above `CORPUS_FILE`; add `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json` here too

Evidence: .sdlc/round-corpus.py:22
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [correctness] a module-level name that is also the callee's parameter still reads as scratch: with `d = ROOT / "skills"` at module level and `def _f(d): d.glob("*.md")`, `_f(d / "ship")` and `_f(d)` give `lists()` False.

.sdlc/round-tests.py:830: a module-level name that is also the callee's parameter still reads as scratch: with `d = ROOT / "skills"` at module level and `def _f(d): d.glob("*.md")`, `_f(d / "ship")` and `_f(d)` give `lists()` False. `lookup()` reads module names only when `foreign` is set. The selector before this change gives False too, and R7 names only the caller's locals and parameters. Rename module names the callee's parameters hide in the same way, and add the shape to `WIDE_LISTERS`

Evidence: .sdlc/round-tests.py:830
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F14. [nit] [correctness] `helper_path_readers()` needs the file name inside the helper's own body, so a helper reading a module-level `SPEC = ROOT / "templates" / "spec.md"` isn't counted.

.sdlc/round-tests.py:1239: `helper_path_readers()` needs the file name inside the helper's own body, so a helper reading a module-level `SPEC = ROOT / "templates" / "spec.md"` isn't counted. I found no such helper in `tests/` today. Also accept the name from a module assignment the body reads

Evidence: .sdlc/round-tests.py:1239
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F15. [nit] [correctness] `helper_path_readers()`'s transitive step has no test; every case calls the reading helper directly, so add a helper that reads through another helper

tests/test_round_tests.py: `helper_path_readers()`'s transitive step has no test; every case calls the reading helper directly, so add a helper that reads through another helper

Evidence: tests/test_round_tests.py
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
