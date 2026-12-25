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

Skill evals: ran, 4 of 4; run: .sdlc/reports/cases-2026-12-25-5
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] a rerun's retire path trusts a `retired` marker found in `view()` without checking its comment's author.

scripts/register_github.py:732: a rerun's retire path trusts a `retired` marker found in `view()` without checking its comment's author. `view()` takes `retired` marks from any commenter, unlike `entries` and `notes`, which check `TRUSTED`. A non-member's fake marker can only matter when an entry id is being retired and that entry isn't read. In that case the fake marker can steer the label removal and issue close at the stranger's issue. This also needs a seed-labelled issue to be open. Only count marks from `TRUSTED` authors.

Evidence: scripts/register_github.py:732
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] the build report says the `_Unreadable` refusal in R1 is held in two places, the register backend and `_tracker()`.

the build report says the `_Unreadable` refusal in R1 is held in two places, the register backend and `_tracker()`. Pick one place to hold it, or add a test that fails if either is removed.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [contract] `view()` checks the author's `association` for entries and notes, but not for `retired`/`moved` marks.

scripts/register_github.py:274-291: `view()` checks the author's `association` for entries and notes, but not for `retired`/`moved` marks. Any stranger on a public repo can post a comment whose first line is `<!-- sdlc:retired:<id> -->` on an open holder, and it is taken as the real retirement. `setdefault` runs in issue-number order, so a lower-numbered holder's mark wins over the real one. `_retire()` (line 732) uses that mark when the entry's own comment is already marked. That happens on the rerun of a stopped retirement, which the reports explicitly tell the person to do ("Run it again: what was written is skipped"). It also happens on any later retire of an id still in `REGISTER_SENDS`, since its `retire:<id>` key never expires. Either way, `_retire()` then takes the attacker-chosen issue's seed label off, adds `sdlc:retired` and closes it. That silently retires a different seed from the register. A stranger can plant one such comment per open seed id ahead of time, at no cost. I confirmed the map by calling `view()` directly: a `NONE` comment on #3 won over the `OWNER`'s on #7 (`{'2026-12-24-5': {'issue': 3, 'comment': 900}}`). R4 doesn't allow this: issue text is untrusted, and a hostile comment must change no neighbour. **Fix:** skip any `retired`/`moved` mark whose comment's `association` isn't in `TRUSTED`, in both branches (lines 277 and 289). Add the case to `test_a_hostile_comment_changes_no_neighbour`: a stranger's retired mark on a lower-numbered holder, then a stopped retirement rerun, closes nothing but the real holder.

Evidence: scripts/register_github.py:274-291
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [contract] `gh`'s `--label` / `--add-label` split on commas, so a `Theme:` value holding a comma becomes two labels.

scripts/trackers/github.py:880: `gh`'s `--label` / `--add-label` split on commas, so a `Theme:` value holding a comma becomes two labels. Refuse commas in themes in `entry_problems()`

Evidence: scripts/trackers/github.py:880
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [context] the register is described only as `.sdlc/work/inbox.md`.

README.md:127: the register is described only as `.sdlc/work/inbox.md`. A reader on the GitHub tracker gets no pointer to `[register] backend = "issues"` in REFERENCE.md. One short clause would do.

Evidence: README.md:127
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [correctness] the `_Unreadable` refusal is still held in two places, the register backend and `_tracker()`.

scripts/sdlc.py:11230: the `_Unreadable` refusal is still held in two places, the register backend and `_tracker()`. The round-1 nit asked for one place, or a test that fails if either is removed, and it is still true.

Evidence: scripts/sdlc.py:11230
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] the stranger's mark is only tested on an open seed holder.

tests/test_register_github.py:471: the stranger's mark is only tested on an open seed holder. The `not seed` branch (a retired-labelled holder from a stopped retirement) also goes through `_marked()`, but no test plants a stranger's mark there

Evidence: tests/test_register_github.py:471
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [context] the register is described only as `.sdlc/work/inbox.md`.

README.md:127: the register is described only as `.sdlc/work/inbox.md`. A reader on the GitHub tracker gets no pointer to `[register] backend = "issues"` in `docs/REFERENCE.md`. One short clause would do.

Evidence: README.md:127
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
