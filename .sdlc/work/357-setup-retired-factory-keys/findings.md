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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-13-1

## F1. [important] [correctness] `_factory_removed()` compares the `git show` blob byte for byte with the working file.

scripts/sdlc.py:11407: `_factory_removed()` compares the `git show` blob byte for byte with the working file. With `core.autocrlf=true`, the Git for Windows default, the blob is LF and the checkout is CRLF, so an exact removal never matches. `drift` then reports no entry because the working file lacks the key, and `setup_uncommitted()` leaves `.sdlc/factory.toml` out. Setup can call the repo complete while the removal is never committed, and the factory goes on reading `gate_jobs` from the base branch (R7). Fix: normalize `\r\n` to `\n` on both sides for this comparison only, leaving `proposed` byte for byte. Add a case to `test_a_removed_factory_key_waits_only_for_its_commit` with an LF blob and a CRLF working file under `core.autocrlf=true`.

Evidence: scripts/sdlc.py:11407
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `proposed` comes from the line scan alone, so a `gate_jobs =` line inside an earlier multi-line string would be the one removed; offer `proposed` only when it parses to the old data less that key

scripts/sdlc.py:11457: `proposed` comes from the line scan alone, so a `gate_jobs =` line inside an earlier multi-line string would be the one removed; offer `proposed` only when it parses to the old data less that key

Evidence: scripts/sdlc.py:11457
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] a `factory.toml` deleted but not yet committed on the base branch reads as "not on the base branch", so the entry stays and its `fix` says to run setup from the main checkout; treat a missing working file on the base branch as not setting the key

scripts/sdlc.py:11460: a `factory.toml` deleted but not yet committed on the base branch reads as "not on the base branch", so the entry stays and its `fix` says to run setup from the main checkout; treat a missing working file on the base branch as not setting the key

Evidence: scripts/sdlc.py:11460
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] R2's "`complete` is false" assertion can't fail.

tests/test_setup_lifecycle.py:405: R2's "`complete` is false" assertion can't fail. The `repo` fixture is already incomplete with no factory key: `docs.process`, `docs.review`, `permissions`, `attribution` and others are missing, and I confirmed `complete: False` on that fixture. Use the `evals/scaffold.sh set-up` fixture, as `test_a_release_that_changed_nothing_leaves_no_nudge` does. Assert `complete` is true before `gate_jobs = 3` is committed to the base branch and false after it.

Evidence: tests/test_setup_lifecycle.py:405
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R6 says `proposed` is the working file less the key's line, but no test would fail if it were built from the committed text.

tests/test_setup_lifecycle.py:529: R6 says `proposed` is the working file less the key's line, but no test would fail if it were built from the committed text. Every case leaves the working file identical to the committed one, so `_without_lines(committed, …)` would pass and setup would silently revert a person's uncommitted edit. Add a case that writes an uncommitted extra line (e.g. `mode = 'auto'`) to the base checkout's `factory.toml` and assert `proposed` keeps it and drops only the `gate_jobs` line.

Evidence: tests/test_setup_lifecycle.py:529
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] R5's second half removes the worktree's `factory.toml`, so it can't catch a read of that file that hides a key; give the worktree a file without `gate_jobs` instead, such as `[machine]` with `slots = 8`

tests/test_setup_lifecycle.py:516: R5's second half removes the worktree's `factory.toml`, so it can't catch a read of that file that hides a key; give the worktree a file without `gate_jobs` instead, such as `[machine]` with `slots = 8`

Evidence: tests/test_setup_lifecycle.py:516
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F7. [nit] [correctness] R4's "no file" case only serves as the baseline and asserts nothing itself; add `assert not _factory_entries(before)`

tests/test_setup_lifecycle.py:491: R4's "no file" case only serves as the baseline and asserts nothing itself; add `assert not _factory_entries(before)`

Evidence: tests/test_setup_lifecycle.py:491
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] R8's "no `proposed`: shown with its `fix` and no edit" is checked only by "its `fix`", which `drafts.md` already said before this change; assert "no `proposed`" or "no edit" too

tests/test_skills.py:2804: R8's "no `proposed`: shown with its `fix` and no edit" is checked only by "its `fix`", which `drafts.md` already said before this change; assert "no `proposed`" or "no edit" too

Evidence: tests/test_skills.py:2804
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] "That is a config key a release retired …, a template override …, or a project or product doc it can't parse" reads as the whole of `breaking`, though a retired factory key now lands there too.

docs/REFERENCE.md:553: "That is a config key a release retired …, a template override …, or a project or product doc it can't parse" reads as the whole of `breaking`, though a retired factory key now lands there too. The paragraph at line 563 says so, so adding "or a factory key the plugin no longer reads (below)" would make the list complete.

Evidence: docs/REFERENCE.md:553
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] "`RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the same change" could add that a dropped `factory.toml` key goes in `FACTORY_KEYS`.

AGENTS.md:244: "`RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the same change" could add that a dropped `factory.toml` key goes in `FACTORY_KEYS`. `tests/test_machine.py` and the comments on both lists already enforce and explain it.

Evidence: AGENTS.md:244
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
