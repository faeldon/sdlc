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

## F1. [nit] [correctness] the paragraph's last sentence, "`pyproject.toml` only gives the tests an", now sits on a line well over the width of the lines around it, because the new text was inserted mid-paragraph.

docs/CONTRIBUTING.md:107: the paragraph's last sentence, "`pyproject.toml` only gives the tests an", now sits on a line well over the width of the lines around it, because the new text was inserted mid-paragraph. Rewrap it.

Evidence: docs/CONTRIBUTING.md:107
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `test_a_child_importing_conftest_twice_wraps_once_or_not_at_all` has a `module` that is `"first"` only on macOS.

tests/test_spawn_git.py:187: `test_a_child_importing_conftest_twice_wraps_once_or_not_at_all` has a `module` that is `"first"` only on macOS. It is easy to misread, so a one-line comment saying "the first import's module holds the wrapper" would help.

Evidence: tests/test_spawn_git.py:187
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [context] docs/CONTRIBUTING.md:~107: the new paragraph leaves the following line, "`pyproject.toml` only gives the tests an environment…", running on from it.

docs/CONTRIBUTING.md:~107: the new paragraph leaves the following line, "`pyproject.toml` only gives the tests an environment…", running on from it. It makes one long paragraph about unrelated things, and a paragraph break before it would read better.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
