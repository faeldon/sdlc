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

Skill evals: ran, 1 of 1; passed on rerun: setup; run: .sdlc/reports/cases-2026-12-18-3

## F1. [nit] [correctness] `--check` re-reads each untracked file with `read_text`.

scripts/sdlc.py:11852: `--check` re-reads each untracked file with `read_text`. A large untracked file, a generated doc for example, would put its whole text into the JSON and the question's preview. Cap the text, or name the path only.

Evidence: scripts/sdlc.py:11852
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the `SETUP_SUBJECTS` comment now wraps awkwardly ("A" alone at the line end).

scripts/sdlc.py:7856: the `SETUP_SUBJECTS` comment now wraps awkwardly ("A" alone at the line end). Rewrap it.

Evidence: scripts/sdlc.py:7856
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the R6 `--check` test only exercises refusal (e).

tests/test_setup_lifecycle.py:1119: the R6 `--check` test only exercises refusal (e). The `--check` paths for (a) to (d) are untested; they are shared with commit mode, which R4 covers.

Evidence: tests/test_setup_lifecycle.py:1119
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] the R5 hook is a `#!/bin/sh` script with `chmod`, so it can't run on Windows.

tests/test_setup_lifecycle.py:1141: the R5 hook is a `#!/bin/sh` script with `chmod`, so it can't run on Windows. The test isn't marked `portable`, so it doesn't run there. This is consistent with the repo's convention.

Evidence: tests/test_setup_lifecycle.py:1141
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [correctness] the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line.

.sdlc/work/436-setup-commits-what-it-wrote/checks.md: the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line. A rewrap could split the phrase and the check would pass. The check would better join and squeeze the file's lines first, as the test-review guidance says.

Evidence: .sdlc/work/436-setup-commits-what-it-wrote/checks.md
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F6. [important] [context] docs/REFERENCE.md:~601-604: The diff put the `setup-commit` and `setup-commit --check` sentences inside the `.sdlc/setup.json` paragraph, ahead of "It holds the plugin version, the config keys…".

docs/REFERENCE.md:~601-604: The diff put the `setup-commit` and `setup-commit --check` sentences inside the `.sdlc/setup.json` paragraph, ahead of "It holds the plugin version, the config keys…". "It" now reads as `setup-commit --check`, so the paragraph says something false about what holds the hashes. Move the `setup-commit` sentences after the sentence about what the record holds, or start a new paragraph for them. Keep "It holds…" directly after "committed with the rest".

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [important] [context] AGENTS.md:243 (the *Setup: `drift()` and `readiness`* paragraph): This paragraph still describes setup as writing a record and nudging, with no mention of the commit.

AGENTS.md:243 (the *Setup: `drift()` and `readiness`* paragraph): This paragraph still describes setup as writing a record and nudging, with no mention of the commit. The diff adds `cmd_setup_commit()`, a new code path that commits to the base branch. Its invariants are in no other context doc:

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] docs/REFERENCE.md:~540: Step 5 now describes the commit and the refused-commit fallback in one run-on sentence, and the fallback `git add` line is split awkwardly across it.

docs/REFERENCE.md:~540: Step 5 now describes the commit and the refused-commit fallback in one run-on sentence, and the fallback `git add` line is split awkwardly across it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F9. [nit] [context] README.md:~84: "It writes after one approval, and that yes also commits…" is accurate but long.

README.md:~84: "It writes after one approval, and that yes also commits…" is accurate but long.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [correctness] step 5 now reads as one run-on sentence.

docs/REFERENCE.md:538-541: step 5 now reads as one run-on sentence. It says a refused commit "prints the line instead," then gives the `git add … && git commit` command, then says "from `readiness`'s `uncommitted`." Split the sentence so the command and its source are clear.

Evidence: docs/REFERENCE.md:538-541
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line.

.sdlc/work/436-setup-commits-what-it-wrote/checks.md:16: the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line. A rewrap could split the phrase and the check would pass. The check would better join and squeeze the file's lines first, as the test-review guidance says. The README check on line 19 already does this.

Evidence: .sdlc/work/436-setup-commits-what-it-wrote/checks.md:16
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [context] docs/REFERENCE.md:~538-542: Step 5 still puts the commit and the refused-commit fallback in one run-on sentence, and the fallback `git add` line is split awkwardly across it.

docs/REFERENCE.md:~538-542: Step 5 still puts the commit and the refused-commit fallback in one run-on sentence, and the fallback `git add` line is split awkwardly across it.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
