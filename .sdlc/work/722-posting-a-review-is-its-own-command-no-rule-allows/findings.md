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

## F1. [nit] [correctness] `assert not any("review-pr" in r for r in sdlc.ALLOW_RULES)` used to end `test_review_pr_posts_only_after_its_wait`.

tests/test_skills.py:559: `assert not any("review-pr" in r for r in sdlc.ALLOW_RULES)` used to end `test_review_pr_posts_only_after_its_wait`. The new test functions were inserted above it, so it now sits at the end of `test_reference_gives_the_ask_rule_for_the_post`. Move it back to its original test.

Evidence: tests/test_skills.py:559
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [context] docs/REFERENCE.md:~770: the `ask` rule, `Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`, is not checked against Claude Code's matcher for `${CLAUDE_PLUGIN_ROOT}` paths.

docs/REFERENCE.md:~770: the `ask` rule, `Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`, is not checked against Claude Code's matcher for `${CLAUDE_PLUGIN_ROOT}` paths. Checking it would settle whether the rule matches in practice.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: names no path, so it can't be filed as a nit
By: docs
