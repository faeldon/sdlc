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

## F1. [nit] [correctness] `BROWSER_MARK` only matches a decorator or a `pytestmark` line.

tests/test_remote_gate.py:609: `BROWSER_MARK` only matches a decorator or a `pytestmark` line. A `pytest.param(..., marks=pytest.mark.browser)` in another file would not be caught.

Evidence: tests/test_remote_gate.py:609
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [important] [correctness] R4 ("the fixture fails under `required` and skips without it") is tested only through the `_missing` helper, not through the `chromium` fixture.

tests/test_board_browser.py:44: R4 ("the fixture fails under `required` and skips without it") is tested only through the `_missing` helper, not through the `chromium` fixture. If the fixture's two calls went back to `pytest.skip(...)` or `pytest.importorskip`, every test would still pass, and the hollow green would be back. Add a test that goes through the fixture. For example, set `SDLC_BROWSER=required` and `monkeypatch.setitem(sys.modules, "playwright", None)`, which makes the fixture's import raise `ImportError`. Then call the fixture's underlying function (`chromium.__wrapped__()`) or use a `pytester` run, and assert it fails under `required` and skips without it. Do the same for the "Executable doesn't exist" launch branch if that is cheap.

Evidence: tests/test_board_browser.py:44
Class: test review, round 1
Disposition: fixed
By: test

## F3. [nit] [correctness] the loop in the new test could use `pytest.mark.parametrize`, so a failure names the failing value

tests/test_board_browser.py:44: the loop in the new test could use `pytest.mark.parametrize`, so a failure names the failing value

Evidence: tests/test_board_browser.py:44
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F4. [nit] [context] the sentence "Linux job installs it, so they always run there" sits just before the `SDLC_BROWSER=required` sentence.

docs/CONTRIBUTING.md:179-183: the sentence "Linux job installs it, so they always run there" sits just before the `SDLC_BROWSER=required` sentence. It is still true. It does not say that `check.yml`'s Linux job doesn't set `required`, so a missing browser there would still skip. Saying so is optional.

Evidence: docs/CONTRIBUTING.md:179-183
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F5. [nit] [correctness] the loop over `SDLC_BROWSER` values could use `pytest.mark.parametrize`, so a failure names the failing value

tests/test_board_browser.py:75: the loop over `SDLC_BROWSER` values could use `pytest.mark.parametrize`, so a failure names the failing value

Evidence: tests/test_board_browser.py:75
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] "Linux job installs it, so they always run there" doesn't say that `check.yml`'s Linux job doesn't set `required`, so a missing browser there would still skip.

docs/CONTRIBUTING.md:182: "Linux job installs it, so they always run there" doesn't say that `check.yml`'s Linux job doesn't set `required`, so a missing browser there would still skip. This is still true. Saying so is optional.

Evidence: docs/CONTRIBUTING.md:182
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
