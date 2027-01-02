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

## F1. [important] [correctness] If the register can't be read, the board and status hide every seed draft and count the seeds those drafts hold as not started.

scripts/sdlc.py:13708: If the register can't be read, the board and status hide every seed draft and count the seeds those drafts hold as not started. `next_up()` builds `standing` from `inbox_entries()`, which returns `[]` on `OSError`/`UnicodeDecodeError`. `run_records.seed_drafts()` then gets `{}`, marks every id as gone (`i not in standing`) and drops every card. That contradicts REFERENCE.md's new line, "when the register can't be read, every draft's card stays". The board has the same problem: `register()` returns a `standing` key whenever `analyze()` doesn't raise, and it rarely raises. Fix: pass `standing=None` when `nit_entries()` reports the register unreadable (or when `register_of().read()` fails), and pop it as None in the board's `register()` in that case. Failure scenario: A GitHub-backed or locally unreadable register makes `register_of().read()` raise `OSError` → `ideas`/`nits` are `[]` → `standing == {}` → `seed_drafts(home, now, {})` returns no cards and `next_up.drafts` is `{}`. Every live draft disappears from the board's Designing column and from `status --json`'s `drafts`, and `_other_folders()` in the factory treats every draft folder as holding nothing.

Evidence: scripts/sdlc.py:13708
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] when a draft's lead has gone, `holds` is `[]`, which is truthy in JS, so `held.join(", ") || d.seed` puts the gone lead's id in the card's number.

scripts/board.html:1216: when a draft's lead has gone, `holds` is `[]`, which is truthy in JS, so `held.join(", ") || d.seed` puts the gone lead's id in the card's number. The ids still open in the draft aren't shown, so the card's number is the one seed that has left, right above the line saying it left. The node test `test_a_seed_card_names_each_seed_that_has_gone` pins this on purpose. A clearer card would show the ids that haven't gone (`ids` minus `gone`) and fall back to the lead only when none are left.

Evidence: scripts/board.html:1216
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] `status`'s ready list reads `patch` only for a put-back change.

scripts/sdlc.py:19061: `status`'s ready list reads `patch` only for a put-back change. The board reads it for every factory change (`card_reading`). So a `shipped` change with a recorded stop that `put_back()` calls false (branch tip moved, no `Close`) could show as Building or Ready on the board but Needs you in `status`. I'm not sure that case can happen: it needs a landing that stopped at `shipped` while the branch tip isn't the landing's commit. A cell in `tests/land_fix_cells.py` for it would settle it.

Evidence: scripts/sdlc.py:19061
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] with `drafts` given, a non-opened folder that `seed_draft()` keeps with empty `ids` is now passed over.

plugins/factory/scripts/factory.py:15175: with `drafts` given, a non-opened folder that `seed_draft()` keeps with empty `ids` is now passed over. Before, the lead's own folder with a different group refused. It's an edge case (an `entry.md` with no entries), and today's behaviour is arguably better.

Evidence: plugins/factory/scripts/factory.py:15175
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [context] the `next_up.drafts` sentence has grown long and runs past the wrapped width.

docs/REFERENCE.md:1813–1815: the `next_up.drafts` sentence has grown long and runs past the wrapped width. Re-wrapping it would make it easier to read.

Evidence: docs/REFERENCE.md:1813–1815
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [correctness] `status`'s ready list reads `patch` only for a put-back change, but the board reads it for every factory change (`card_reading`).

scripts/sdlc.py:19061: `status`'s ready list reads `patch` only for a put-back change, but the board reads it for every factory change (`card_reading`). A `shipped` change with a recorded stop that `put_back()` calls false could show as Building or Ready on the board but Needs you in `status`. I'm not sure this can happen. A cell in `tests/land_fix_cells.py` would settle it.

Evidence: scripts/sdlc.py:19061
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] `unread` is inferred from the text prefix "can't be read:" in `nit_entries`' problems.

scripts/sdlc.py:13653: `unread` is inferred from the text prefix "can't be read:" in `nit_entries`' problems. If that wording changes, the unread guard goes quiet without a test failing. Only the `OSError` case in the test above pins it. A shared constant would tie the two together.

Evidence: scripts/sdlc.py:13653
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [context] the `next_up.drafts` sentence has grown long, and its last line ("or null for one that left the register, which the factory's seed path reads.

docs/REFERENCE.md:1813–1815: the `next_up.drafts` sentence has grown long, and its last line ("or null for one that left the register, which the factory's seed path reads. An idea or a bug may also carry a") runs to about 110 characters, past the wrapped width. Re-wrapping it would make it easier to read.

Evidence: docs/REFERENCE.md:1813–1815
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
