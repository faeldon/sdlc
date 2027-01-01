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

## F1. [important] [correctness] If the changelog path is an existing directory, the release crashes instead of printing the new refusal.

scripts/sdlc.py:11606: If the changelog path is an existing directory, the release crashes instead of printing the new refusal. `path.is_file()` is False for a directory, so `_add_section` adds the path to `rel.created`. `write_bytes` then raises `IsADirectoryError`, and `_restore_release` calls `(home / rel_path).unlink(missing_ok=True)` on that directory, which raises again (`IsADirectoryError` or `PermissionError`) outside any handler. `{name}` makes this easier to hit: `changelog = "{name}"` resolves to the unit's own folder, such as `reader/`. Fix: add to `created` only when the path does not exist at all (`not path.exists()`), and report a directory as its own reason. Failure scenario: [[release.unit]] name="reader", paths=["reader/"], changelog="{name}" → release runs _add_section → IsADirectoryError on write → _restore_release tries to unlink reader/ → uncaught exception and traceback, with no 'changelog failed:' refusal.

Evidence: scripts/sdlc.py:11606
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy.

scripts/register_github.py:256: a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy. The holders stay, but `status` then says GitHub couldn't be reached even though a later reading got through. Giving the failure save the same `_newer()` check (leaving the newer copy's `why` as it is) would close this. It's outside the outcome as the intent scoped it, since no entry drops out of view.

Evidence: scripts/register_github.py:256
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] if a unit's `changelog` names an existing directory, `is_file()` is false, so the path goes into `rel.created`.

scripts/sdlc.py:11634: if a unit's `changelog` names an existing directory, `is_file()` is false, so the path goes into `rel.created`. The write then fails, and the put-back's `unlink` on that directory raises `IsADirectoryError` or `PermissionError` as a traceback instead of the refusal. This is a contrived path. Catching `OSError` around that `unlink`, or checking `not path.exists()` before adding to `created`, would fix it.

Evidence: scripts/sdlc.py:11634
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [nit] [correctness] the rewrapped paragraph leaves one line at about 130 characters, past the file's usual width.

docs/REFERENCE.md:2817: the rewrapped paragraph leaves one line at about 130 characters, past the file's usual width.

Evidence: docs/REFERENCE.md:2817
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] add a case where one unit's changelog is written and a later one fails, to pin the put-back of the file already written

tests/test_release_units.py: add a case where one unit's changelog is written and a later one fails, to pin the put-back of the file already written

Evidence: tests/test_release_units.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] the edited line runs past the wrap width used around it

docs/REFERENCE.md:2815: the edited line runs past the wrap width used around it

Evidence: docs/REFERENCE.md:2815
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap.

docs/REFERENCE.md:2817: the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap. Rewrap it.

Evidence: docs/REFERENCE.md:2817
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F8. [nit] [correctness] a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy.

scripts/register_github.py:256: a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy. The holders stay, but `status` then says GitHub couldn't be reached even though a later reading got through. Giving the failure save the same `_newer()` check (leaving the newer copy's `why` as it is) would close this.

Evidence: scripts/register_github.py:256
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [correctness] the rewrapped paragraph leaves one line at 133 characters, past the file's usual width of about 100.

docs/REFERENCE.md:2817: the rewrapped paragraph leaves one line at 133 characters, past the file's usual width of about 100.

Evidence: docs/REFERENCE.md:2817
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [context] the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap (that line is 133 columns).

docs/REFERENCE.md:2817: the new sentence leaves the line after `puts every file back.` running past the file's ~100-column wrap (that line is 133 columns). Rewrap it.

Evidence: docs/REFERENCE.md:2817
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
