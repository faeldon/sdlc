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

## F1. [important] [correctness] Every `fresh()` call in the five minutes after a write now runs one `gh issue view` for each issue the write touched, one call after another.

scripts/register_github.py:218: Every `fresh()` call in the five minutes after a write now runs one `gh issue view` for each issue the write touched, one call after another. This covers the write's own final `fresh()`, the next `plan()`, `adopt()`, `give_back()`, `notes_of()` and `post_notes()`. After a large write, such as `/sdlc:setup register` moving a whole file register or a commit filing many entries, `wrote` holds dozens or hundreds of numbers, so each of these calls makes that many network round trips. Fix: cap how many issues are read directly, drop an issue from `wrote` once the listing shows the write, or read only the issues the listing disagrees about. Failure scenario: A register move files 80 entries, so `wrote` holds about 80 issue numbers. The move's closing `fresh()` and every later `fresh()` in the next five minutes, including the next `inbox-commit`'s `plan()`, each run about 80 `gh issue view` calls before they return, which takes minutes and uses up the GitHub rate limit.

Evidence: scripts/register_github.py:218
Class: code review, round 1
Disposition: wrong
Reason: the intent's Approach chooses this ("`fresh()` … reads each issue in `wrote` younger than `REGISTER_EVERY` directly") and its Downstream names the cost. The slowdown after a large register move is real but lasts five minutes and can't stop a run. Capping or pruning `wrote` would be a later improvement, carried to notes.
By: code

## F2. [important] [correctness] `_touched()` loads the whole cache, adds `wrote`, and saves it all back with no lock.

scripts/register_github.py:253: `_touched()` loads the whole cache, adds `wrote`, and saves it all back with no lock. A `fresh()` that saves new `holders` between that load and that save gets overwritten with the older holders. The same thing can happen in reverse: `fresh()` reloads `wrote` before its own save, so a `_touched()` from another process in that gap is lost. Fix: update only the `wrote` key under a lock, such as `_main_lock()` or a file lock on the cache, or keep `wrote` in a file of its own. Failure scenario: A `status` call in the main checkout runs `fresh()` and saves the new holders while a write in a worktree is inside `_touched()`. The write saves its stale `kept` holders over them, and readers show the older register until the copy expires.

Evidence: scripts/register_github.py:253
Class: code review, round 1
Disposition: wrong
Reason: the lost-holders case only lasts until the same write's own closing `fresh()` (`write()`, `adopt()`, `give_back()`), which saves the right holders again. The lost-`wrote` case needs another process's `_touched()` to land between two adjacent statements in `fresh()`. Both are rare and only make the copy lag, as it did before this change. The cache had no lock before either.
By: code

## F3. [important] [correctness] The R12 test now patches `_wrote` to always return {}, so it no longer checks the real behaviour: a run within five minutes of an earlier write does read issues directly, in its `plan()`'s `fresh()`.

tests/test_register_github.py:2562: The R12 test now patches `_wrote` to always return {}, so it no longer checks the real behaviour: a run within five minutes of an earlier write does read issues directly, in its `plan()`'s `fresh()`. The REFERENCE.md sentence was reworded at the same time from "A run with nothing in dispute reads no issue more" to "a run's checks read no issue more". Together these weaken a pinned requirement and hide the regression. Fix: keep a test of R12 that runs without the patch and counts the direct reads, or state the new bound in the spec and test that bound. Failure scenario: Two clean register commits run one minute apart. The second commit's `plan()` reads every issue the first one touched, which breaks R12's "reads no issue", and the gate stays green because `_wrote` is patched out.

Evidence: tests/test_register_github.py:2562
Class: code review, round 1
Disposition: wrong
Reason: the direct reads it hides are the behaviour the intent asks for (Approach: `fresh()` reads each issue in `wrote`). The intent states the new bound as an Outcome ("With nothing written in the last five minutes, a read makes the calls to GitHub it makes today"), and `test_nothing_written_lately_reads_no_issue` checks that bound by counting `issue view` calls in the fake's call log. R12's own direct reads (`_shown()`, `_post_once()`) are still counted unpatched.
By: code

## F4. [nit] [correctness] `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783).

scripts/trackers/github.py:1105: `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783). Add that one to the list

Evidence: scripts/trackers/github.py:1105
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything.

tests/test_register_github.py:2902: `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything. The builder said so. Running it with the lag would show the issue is read directly after a give-back

Evidence: tests/test_register_github.py:2902
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F6. [nit] [contract] `_wrote()` filters keys with `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects, so a damaged copy's `wrote` raises `ValueError` out of `fresh()` instead of being read as none.

scripts/register_github.py:236: `_wrote()` filters keys with `str.isdigit()`, which accepts digits such as `'²'` that `int()` rejects, so a damaged copy's `wrote` raises `ValueError` out of `fresh()` instead of being read as none. Use `n.isascii() and n.isdigit()`, or a `\d+` match under `re.ASCII`

Evidence: scripts/register_github.py:236
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F7. [nit] [contract] each `fresh()` makes one sequential `gh issue view` per issue touched in the last five minutes, with no cap, so a large batch write repeats N reads at every later write inside the window.

scripts/register_github.py:217: each `fresh()` makes one sequential `gh issue view` per issue touched in the last five minutes, with no cap, so a large batch write repeats N reads at every later write inside the window. Read only the newest touched numbers directly, or the ones the listing lacks or disagrees on

Evidence: scripts/register_github.py:217
Class: security review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: security

## F8. [nit] [correctness] the 737 test now stubs the private `_wrote` to {}, so it no longer shows that a clean write adds no direct read outside the new `wrote` path.

tests/test_register_github.py:2562: the 737 test now stubs the private `_wrote` to {}, so it no longer shows that a clean write adds no direct read outside the new `wrote` path. Counting the reads and asserting exactly the `wrote` ones would keep the old guard.

Evidence: tests/test_register_github.py:2562
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [context] the diff re-wraps the whole "Every write is recorded first…" paragraph, though only a few sentences changed.

docs/REFERENCE.md:1570-1596: the diff re-wraps the whole "Every write is recorded first…" paragraph, though only a few sentences changed. The real edits are easy to miss in the diff.

Evidence: docs/REFERENCE.md:1570-1596
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`.

docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`. A show-only reader inside the five minutes gets the copy that `fresh()` saved after the write. The sentence is true in effect, so I'm not raising it as a CHANGE.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F11. [nit] [correctness] `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783).

scripts/trackers/github.py:1107: `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783). Add that one to the list

Evidence: scripts/trackers/github.py:1107
Class: code review, round 2
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F12. [nit] [correctness] `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything.

tests/test_register_github.py:2905: `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything. Running it with the lag would show the issue is read directly after a give-back

Evidence: tests/test_register_github.py:2905
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F13. [nit] [context] docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`.

docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`. A show-only reader inside the five minutes gets the copy that `fresh()` saved after the write. The sentence is true in effect.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
