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

## F1. [important] [correctness] a change to `guide/review.md`, `guide/process.md` or `agents/reviewer.md` no longer selects `tests/test_feature_map.py`, though the old selector did and that test can fail on any of them.

.sdlc/round-tests.py:604: a change to `guide/review.md`, `guide/process.md` or `agents/reviewer.md` no longer selects `tests/test_feature_map.py`, though the old selector did and that test can fail on any of them. It reads them through `_prose_files(root)` (`root.glob(pattern)`), and the helper's `root` parameter counts as a scratch folder. This breaks the intent's "may only drop a test the diff cannot affect". Fix: resolve a module-level helper's parameter from the arguments its callers in the same module pass (`_prose(ROOT)` → `_prose_files(root)`), leaving `tmp_path` scratch. Failing that, add `tests/test_feature_map.py` to `ALWAYS`. Either way, add a test on this repo for the `guide/review.md` case.

Evidence: .sdlc/round-tests.py:604
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] listings the selector can't fully read come out narrower, not wider.

.sdlc/round-tests.py:617: listings the selector can't fully read come out narrower, not wider. I checked each case against `skills/ship/SKILL.md` and `lists()` returned False. (1) In `(ROOT / "skills" / name).glob("*.md")` with `name` a parameter, the unknown part is dropped, so it lists `skills/*.md` only. (2) In `for d in (ROOT / "skills" / "ship", ROOT / "docs"): d.glob("*.md")`, `_folders()` returns None for a tuple, so it counts as scratch. (3) The same happens for `for d in (ROOT / "skills").iterdir(): d.glob("*.md")`. Fix: when a joined part can't be read, keep the base folder and match any depth under it. Make `_folders()` union the elements of a tuple, list or set. Treat a name bound from a checkout listing as any folder under the listed one. Add these three shapes to `LISTERS`.

Evidence: .sdlc/round-tests.py:617
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] tests that read script source through a listing are dropped on a comment or docstring edit.

.sdlc/round-tests.py:743: tests that read script source through a listing are dropped on a comment or docstring edit. `for p in (ROOT / "scripts").glob("*.py"): p.read_text()` gives `reads_doc() == False`, because a loop name over a glob reads as no path. A loose comment between definitions (line 878) never calls `reads_doc()` at all, so it runs no source reader. Tests such as `test_no_old_rules_remain` in `tests/test_evidence_record.py` scan every factory script's text, comments included, so such an edit can turn them red. Fix: count a file as a source reader when it reads files (`read_text`, `read_bytes`, `open`) and `lists()` holds the changed script's path. Run the source readers for loose-comment changes too. Add a scratch test for each case. This will raise the R12 count, so update `PROSE_CAP` and D1's figure to match.

Evidence: .sdlc/round-tests.py:743
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] `PROSE_CAP` is compared after removing this test file, so the pinned figure is one below what the selector really picks; say so in D1 or count it

tests/test_round_tests.py:915: `PROSE_CAP` is compared after removing this test file, so the pinned figure is one below what the selector really picks; say so in D1 or count it

Evidence: tests/test_round_tests.py:915
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] `os.path.join(ROOT, "docs")` reads as a scratch folder, so `os.listdir` on it lists nothing; handle `os.path.join` like `joinpath`

.sdlc/round-tests.py:627: `os.path.join(ROOT, "docs")` reads as a scratch folder, so `os.listdir` on it lists nothing; handle `os.path.join` like `joinpath`

Evidence: .sdlc/round-tests.py:627
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [important] [correctness] R14's `"bound"` assertion can't fail, because the old module docstring already holds "bounded reach".

tests/test_round_tests.py:935: R14's `"bound"` assertion can't fail, because the old module docstring already holds "bounded reach". Assert a string only the new text has, such as `"bound_modules"`.

Evidence: tests/test_round_tests.py:935
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R3 is only proven for `glob` and `os.walk` on a `/`-joined `ROOT`, so dropping the `iterdir`, `os.listdir` or `os.scandir` branch of `lists()`, or `rglob`'s `**/` prefix, fails no test (the R4 test uses `lists()` as its own oracle).

tests/test_round_tests.py:700: R3 is only proven for `glob` and `os.walk` on a `/`-joined `ROOT`, so dropping the `iterdir`, `os.listdir` or `os.scandir` branch of `lists()`, or `rglob`'s `**/` prefix, fails no test (the R4 test uses `lists()` as its own oracle). Add `LISTERS` cases for `rglob` from `ROOT` with no folder parts, `(ROOT / "docs").iterdir()`, `os.listdir`, `os.scandir`, a folder built with `Path(...)` and with `joinpath()`, and a `ROOT` imported from a `tests/` helper.

Evidence: tests/test_round_tests.py:700
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R8 says nested functions' and classes' docstrings are removed too, but every case edits a flat function, so a `_stripped()` that strips only the top node passes.

tests/test_round_tests.py:302: R8 says nested functions' and classes' docstrings are removed too, but every case edits a flat function, so a `_stripped()` that strips only the top node passes. Add a case editing a method's docstring in a class (or a nested function's) and assert that a caller's test is not picked.

Evidence: tests/test_round_tests.py:302
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R9 is only proven for `__doc__`, `getdoc`, `read_text` and `open`, so removing `getsource`, `getsourcelines`, `getcomments` or `get_docstring` from `DOC_CALLS`, or `read_bytes` from `READ_CALLS`, fails no test.

tests/test_round_tests.py:325: R9 is only proven for `__doc__`, `getdoc`, `read_text` and `open`, so removing `getsource`, `getsourcelines`, `getcomments` or `get_docstring` from `DOC_CALLS`, or `read_bytes` from `READ_CALLS`, fails no test. Add a `DOC_READERS` case for each, and a `NOT_DOC_READERS` case that names `__doc__` and `getsource` only in its docstring and a comment.

Evidence: tests/test_round_tests.py:325
Class: test review, round 1
Disposition: fixed
By: test

## F10. [important] [correctness] R11 names `__doc__` or `inspect.getdoc`, but only `__doc__` is tried, so removing the `getdoc` branch of `reads_live_doc()` fails no test.

tests/test_round_tests.py:360: R11 names `__doc__` or `inspect.getdoc`, but only `__doc__` is tried, so removing the `getdoc` branch of `reads_live_doc()` fails no test. Add a second script case reading `inspect.getdoc(app.helper)`.

Evidence: tests/test_round_tests.py:360
Class: test review, round 1
Disposition: fixed
By: test

## F11. [important] [correctness] R10 says a module docstring edit still widens, but the only case adds a line not starting with `#`, so dropping the `owner or` guard in `_touched()` fails no test.

tests/test_round_tests.py:369: R10 says a module docstring edit still widens, but the only case adds a line not starting with `#`, so dropping the `owner or` guard in `_touched()` fails no test. Add an edit to a `#`-led line inside a module docstring and assert `tests/test_by_file.py` is picked.

Evidence: tests/test_round_tests.py:369
Class: test review, round 1
Disposition: fixed
By: test

## F12. [nit] [correctness] R5's "no top-level `if __name__` block" clause has no scratch case; add a loader-bound script with that block and no `main()`, and assert it is not in `bound_modules()`

tests/test_round_tests.py:509: R5's "no top-level `if __name__` block" clause has no scratch case; add a loader-bound script with that block and no `main()`, and assert it is not in `bound_modules()`

Evidence: tests/test_round_tests.py:509
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F13. [important] [correctness] a comment-only edit in `plugins/factory/scripts/parking.py` (`# MEND_CAUSES is not read here`, inside `park_text`) no longer selects `tests/test_factory_agent.py`.

.sdlc/round-tests.py:772: a comment-only edit in `plugins/factory/scripts/parking.py` (`# MEND_CAUSES is not read here`, inside `park_text`) no longer selects `tests/test_factory_agent.py`. The old selector picked it, and `test_mend_causes_decide_nothing` fails on that edit. That test reads every factory script through `FACTORY_PY.parent.glob("*.py")`. `reads_doc()` only sees a read whose path names the script, and `lists()` is applied only to text paths. This breaks the intent's "A narrower gate may only drop a test the diff cannot affect". For a changed script, also select the tests whose code lists a checkout folder holding it and reads the files, and add a test for that.

Evidence: .sdlc/round-tests.py:772
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F14. [nit] [context] the list of test-enforced invariants doesn't mention two this change pins: no script or tests' helper reads a live docstring (`test_this_repos_scripts_read_no_docstring`), and the set of loader-bound modules is fixed (`test_this_repos_bound_modules`).

AGENTS.md:439: the list of test-enforced invariants doesn't mention two this change pins: no script or tests' helper reads a live docstring (`test_this_repos_scripts_read_no_docstring`), and the set of loader-bound modules is fixed (`test_this_repos_bound_modules`). Someone adding a loader or a `description=__doc__` would meet them only through a red gate. The test and selector docstrings already explain both, so this is not a CHANGE.

Evidence: AGENTS.md:439
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [important] [correctness] `_arguments()` resolves a passed name only when it is the caller's own parameter.

.sdlc/round-tests.py:618: `_arguments()` resolves a passed name only when it is the caller's own parameter. A caller's local or loop variable is kept as a bare name and then looked up in the helper's scope, where it doesn't exist, so the folder reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in three cases: `d = ROOT / "skills" / "ship"; _f(d)`, `for d in (ROOT / "skills").iterdir(): _f(d)`, and `r = ROOT; _f(r)`. This leaves the kept parameter fix incomplete, and R3 says a folder is read through the names its scope assigns. Fix: when a passed `Name` is assigned in the calling function, replace it with that function's `_assigned()` values, recursively and guarded by `seen`. Add a local-variable case and a loop-variable case to the listing tests. I found no test in this repo that does this today.

Evidence: .sdlc/round-tests.py:618
Class: code review, round 2
Disposition: fixed
By: code

## F16. [nit] [correctness] `reads_source()` counts `open(path)` but not `path.open()`, so a test reading a script that way is not a source reader; I saw no such test today

.sdlc/round-tests.py:844: `reads_source()` counts `open(path)` but not `path.open()`, so a test reading a script that way is not a source reader; I saw no such test today

Evidence: .sdlc/round-tests.py:844
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F17. [nit] [correctness] `lists()` re-parses every test file for every changed path; `select()` took 5.0s for one doc path and 17.9s for six, so parse each test once and reuse it

.sdlc/round-tests.py:1016: `lists()` re-parses every test file for every changed path; `select()` took 5.0s for one doc path and 17.9s for six, so parse each test once and reuse it

Evidence: .sdlc/round-tests.py:1016
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F18. [nit] [correctness] no listing case wraps a listed name in `sorted(...)` or `list(...)` (`for d in sorted((ROOT / "skills").iterdir())`), so emptying `WRAPPERS` in `_folders()` looks like it would fail no test; add that shape to `WIDE_LISTERS`

tests/test_round_tests.py:988: no listing case wraps a listed name in `sorted(...)` or `list(...)` (`for d in sorted((ROOT / "skills").iterdir())`), so emptying `WRAPPERS` in `_folders()` looks like it would fail no test; add that shape to `WIDE_LISTERS`

Evidence: tests/test_round_tests.py:988
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F19. [nit] [correctness] `_arguments()` is only tried with a positional argument (and, on this repo, a parameter passed on); add a `_md(root=ROOT)` case to `LISTERS` for the keyword branch

tests/test_round_tests.py:808: `_arguments()` is only tried with a positional argument (and, on this repo, a parameter passed on); add a `_md(root=ROOT)` case to `LISTERS` for the keyword branch

Evidence: tests/test_round_tests.py:808
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F20. [important] [correctness] the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name.

.sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals unresolved, so the folder still reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in these cases: `skills = ROOT / "skills"; for d in skills.iterdir(): _f(d)`; `base = ROOT / "skills"; d = base / "ship"; _f(d)`; `base = ROOT / "skills"; _f(base / "ship")`; and `r = ROOT; _f(r / "skills" / "ship")`. The same loop with `d.glob` written inline returns True. This drops a test the diff can affect, against R3, although no test in this repo has the shape today. Fix: for every name a passed expression reads (not only when the expression is that name), resolve the caller's `_assigned()` values or passed parameter, recursively and guarded by `seen`, and make them readable where the callee evaluates the expression (adding to the values, so it only widens). Add the loop-over-a-local case and one local-inside-an-expression case to `WIDE_LISTERS`.

Evidence: .sdlc/round-tests.py:618
Class: code review, round 3
Disposition: recorded
By: code
