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

## F1. [important] [correctness] The `_copy_lock()` docstring says a lock that can't be had leaves the update unlocked, so nothing fails.

scripts/register_github.py:205: The `_copy_lock()` docstring says a lock that can't be had leaves the update unlocked, so nothing fails. That only covers `os.open` failing. If `sdlc.closing._lock(fd)` raises OSError (for example flock giving ENOLCK on a network filesystem, or a msvcrt error other than EACCES/EDEADLOCK), the generator raises before its `yield`, and the `suppress(OSError)` around it in `fresh()` and `_touched()` quietly skips the save. Fix: catch OSError from `_lock` as well, and yield without the lock in that case. Failure scenario: The git common dir is on NFS, where flock raises ENOLCK. `_touched()` never records the `wrote` mark, so an entry just written does not show until the listing catches up. A successful `fresh()` never saves `holders` or `checked`, so `status` and the board keep serving a stale copy and nothing reports why.

Evidence: scripts/register_github.py:205
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] With two readings at once, the newer one's `holders` can still be lost, even though the change says two updates each keep the other's.

scripts/register_github.py:264: With two readings at once, the newer one's `holders` can still be lost, even though the change says two updates each keep the other's. `fresh()` reads the listing and computes `now` before it takes the lock, then overwrites `holders` and `checked` with no check that the saved copy is newer. Fix: compare `checked` under the lock and keep whichever listing is newer. The new parametrized test does not cover the "fresh, fresh" case. Failure scenario: Session A lists the holders at T1. Session B lists at T2, after a new entry was filed, and saves. Session A then takes the lock and saves its T1 holders with checked=T1. For up to REGISTER_EVERY seconds, every copy-only reader (`status`, the board) shows the register without B's newer entry.

Evidence: scripts/register_github.py:264
Class: code review, round 1
Disposition: wrong
Reason: intent.md, *Constraints*, puts this out of scope in so many words: "A slower `fresh()` that read GitHub earlier and saves later is out of scope: a lock doesn't settle which reading is newer". Its Outcome covers only what is lost between one update's load and its save.
By: code

## F3. [nit] [correctness] if `sdlc.closing._lock(fd)` raises (for example `ENOLCK` where the common dir is on a filesystem without flock), the error escapes `_copy_lock()`.

scripts/register_github.py:205: if `sdlc.closing._lock(fd)` raises (for example `ENOLCK` where the common dir is on a filesystem without flock), the error escapes `_copy_lock()`. The outer `suppress(OSError)` then skips the whole update, so the copy isn't saved and the `wrote` mark is lost. The docstring says a lock that can't be had leaves the update unlocked. Nothing fails either way, but to match the docstring, catch `OSError` from `_lock` and go on without the lock

Evidence: scripts/register_github.py:205
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway.

tests/test_register_github.py:278: in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway. With the lock in place the test is deterministic, so this only weakens the broken run

Evidence: tests/test_register_github.py:278
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] the race helper's 0.5s join makes each locked case wait half a second.

tests/test_register_github.py:3095: the race helper's 0.5s join makes each locked case wait half a second. That is only suite time, and the join is what lets an unlocked run lose the update.

Evidence: tests/test_register_github.py:3095
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F6. [nit] [context] the added parenthetical makes one long line and nests a second "and" inside the earlier parenthesis.

docs/REFERENCE.md:1361: the added parenthetical makes one long line and nests a second "and" inside the earlier parenthesis. Splitting it would read better.

Evidence: docs/REFERENCE.md:1361
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] the new sentence sits mid-paragraph and wraps unevenly, so the line breaks drift from the rest of the section.

docs/REFERENCE.md:1652: the new sentence sits mid-paragraph and wraps unevenly, so the line breaks drift from the rest of the section.

Evidence: docs/REFERENCE.md:1652
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway.

tests/test_register_github.py:3078: in `_second_between()`, the half-second `join` means that with the lock removed, a slow `gh` fake in the second thread could make the race test pass anyway. With the lock in place the test is deterministic, so this only weakens the broken run

Evidence: tests/test_register_github.py:3078
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [correctness] the race helper's 0.5s join makes each locked case wait half a second.

tests/test_register_github.py:3090: the race helper's 0.5s join makes each locked case wait half a second. That is only suite time, and the join is what lets an unlocked run lose the update.

Evidence: tests/test_register_github.py:3090
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
