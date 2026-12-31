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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-31-4
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `_pr_defaults()`'s docstring breaks after "account;" and starts "else, with the setting not on…" on a line of its own; reflow it into the sentence

scripts/land_change.py:1946: `_pr_defaults()`'s docstring breaks after "account;" and starts "else, with the setting not on…" on a line of its own; reflow it into the sentence

Evidence: scripts/land_change.py:1946
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] on a repo with `land = "pr"` and `direct` set to a role, `pr-check --setup` reads the role twice, once in `direct_reading()` and once in `_pr_defaults()`.

scripts/land_change.py:2064: on a repo with `land = "pr"` and `direct` set to a role, `pr-check --setup` reads the role twice, once in `direct_reading()` and once in `_pr_defaults()`. R7 says "once". Setup only runs `--setup` while `direct` is unset, so this is rare. `_pr_defaults()` could reuse `report["direct"]["role"]` when it has one

Evidence: scripts/land_change.py:2064
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] Step 5 runs `allow-auto-merge` "after `setup-commit`", but doesn't say what happens when Step 4's `--check` refused and the yes approved no commit (SKILL.md says to leave `setup-commit` out then).

skills/setup/drafts.md:288: Step 5 runs `allow-auto-merge` "after `setup-commit`", but doesn't say what happens when Step 4's `--check` refused and the yes approved no commit (SKILL.md says to leave `setup-commit` out then). One clause saying whether the clause's write still runs would settle it

Evidence: skills/setup/drafts.md:288
Class: code review, round 1
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F4. [nit] [contract] the auto-merge clause's preview names "the whole repo" but not which repo `gh` resolved; name the `owner/repo` so the yes covers a named target

skills/setup/drafts.md:282: the auto-merge clause's preview names "the whole repo" but not which repo `gh` resolved; name the `owner/repo` so the yes covers a named target

Evidence: skills/setup/drafts.md:282
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F5. [nit] [correctness] tests/test_pull_request.py `_patches`: it filters on `"-X"` or `"--method"`, so a write sent another way wouldn't show.

tests/test_pull_request.py `_patches`: it filters on `"-X"` or `"--method"`, so a write sent another way wouldn't show. `_writes` for R6 is stricter, so the gap is small.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] `docs/REFERENCE.md`:~511: the reflowed *Landing directly* paragraph has one short line mid-paragraph.

`docs/REFERENCE.md`:~511: the reflowed *Landing directly* paragraph has one short line mid-paragraph.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
