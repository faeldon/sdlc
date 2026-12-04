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

## F1. [nit] [correctness] `code_changed()` rehashes every file of both plugins' own directories on every loop iteration.

plugins/factory/scripts/autopilot.py:1491: `code_changed()` rehashes every file of both plugins' own directories on every loop iteration. That includes the large `factory.py`, and it happens at each step completion and each park slice. It could compare file mtimes and sizes first, or only hash when a step ends.

Evidence: plugins/factory/scripts/autopilot.py:1491
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] plugins/factory/scripts/autopilot.py:`code_digests`: any stray file under an own directory (a `.DS_Store`, an editor swap file) counts as a change to the code and ends the run.

plugins/factory/scripts/autopilot.py:`code_digests`: any stray file under an own directory (a `.DS_Store`, an editor swap file) counts as a change to the code and ends the run. Skipping dotfiles that aren't tracked would avoid a false stop.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] R5 says the run runs `train --cancel` once when a train is under way, and no test covers it.

tests/test_autopilot.py: R5 says the run runs `train --cancel` once when a train is under way, and no test covers it. `test_a_run_ends_when_its_code_changes_under_it` only edits a file during a `gate` step, with no train running. Add a case where the code changes while a `train` step is in flight. It should assert that `run_step` got exactly one `train --cancel` and that no further step started. Without it, deleting the `"train" in running` branch for `code_changed` would still pass.

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [important] [correctness] R2 says the cause names up to five paths, and nothing exercises the cap.

tests/test_autopilot.py: R2 says the cause names up to five paths, and nothing exercises the cap. The same gap applies to the five-file cap in R5's reason. Both are caps in code (`runs[:5]`, `moved[:5]`) that no test would catch if removed. Add one assertion for each with six touched or changed files.

Evidence: tests/test_autopilot.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [nit] [correctness] the mid-file `import hashlib  # noqa: E402` could go in the top import block

tests/test_autopilot.py:2204: the mid-file `import hashlib  # noqa: E402` could go in the top import block

Evidence: tests/test_autopilot.py:2204
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F6. [nit] [context] the `guards` comment doesn't mention that the plugin's own code is held whatever `guards` says.

plugins/factory/README.md:553: the `guards` comment doesn't mention that the plugin's own code is held whatever `guards` says. The paragraph at line 670 says so, so a reader of the config block could still miss it.

Evidence: plugins/factory/README.md:553
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F7. [nit] [context] plugins/factory/README.md:~690: the paragraph about the run ending now has a short line left over after the inserted text.

plugins/factory/README.md:~690: the paragraph about the run ending now has a short line left over after the inserted text. It reads fine, but the rewrap is untidy.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F8. [nit] [correctness] the mid-file `import hashlib  # noqa: E402` could go in the top import block

tests/test_autopilot.py:2200: the mid-file `import hashlib  # noqa: E402` could go in the top import block

Evidence: tests/test_autopilot.py:2200
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the `guards` comment doesn't say the plugin's own code is held whatever `guards` says.

plugins/factory/README.md:553: the `guards` comment doesn't say the plugin's own code is held whatever `guards` says. The paragraph at line 670 says so, so a reader of the config block could still miss it.

Evidence: plugins/factory/README.md:553
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] plugins/factory/README.md:~690: the paragraph about the run ending has a short line left over after the inserted text ("The run ends then, or when no candidate is left, or on a").

plugins/factory/README.md:~690: the paragraph about the run ending has a short line left over after the inserted text ("The run ends then, or when no candidate is left, or on a"). It reads fine, but the rewrap is untidy.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
