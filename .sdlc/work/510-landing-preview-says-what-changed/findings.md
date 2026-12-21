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

## F1. [nit] [correctness] The "Ask its `question` literally…" sentence was joined onto the previous paragraph and now runs far past the line width.

plugins/factory/skills/land/SKILL.md:190: The "Ask its `question` literally…" sentence was joined onto the previous paragraph and now runs far past the line width. Re-wrap it

Evidence: plugins/factory/skills/land/SKILL.md:190
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `SINGLE_LINE_RE`'s label list must stay in step with `land_blocks()`.

plugins/factory/scripts/landing.py:930: `SINGLE_LINE_RE`'s label list must stay in step with `land_blocks()`. The builder flagged this as a default decision. A short test that builds a block with every single-line label would catch drift

Evidence: plugins/factory/scripts/landing.py:930
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F3. [nit] [correctness] `land_shown()` is now unused by `cmd_land_check()`, which joins the blocks itself.

plugins/factory/scripts/landing.py:1948: `land_shown()` is now unused by `cmd_land_check()`, which joins the blocks itself. Calling `land_shown(batch)` there, or sharing the join, would match the "shown is `land_shown(batch)`" claim in R5 literally

Evidence: plugins/factory/scripts/landing.py:1948
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F4. [nit] [contract] in `read_shown()`'s `entry()`, the non-dict guard comes after `e.get`, so the wrong shape that R8 calls a warning raises instead

plugins/factory/scripts/landing.py:965: in `read_shown()`'s `entry()`, the non-dict guard comes after `e.get`, so the wrong shape that R8 calls a warning raises instead

Evidence: plugins/factory/scripts/landing.py:965
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [nit] [contract] the new sentences are joined onto one line of about 160 characters, unlike the wrapping around them

plugins/factory/skills/land/SKILL.md:193: the new sentences are joined onto one line of about 160 characters, unlike the wrapping around them

Evidence: plugins/factory/skills/land/SKILL.md:193
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F6. [important] [correctness] R4's `−` side and its counting of multiples have no test that fails without them.

tests/test_land.py: R4's `−` side and its counting of multiples have no test that fails without them. `test_land_check_names_a_line_gained_between_two_questions` only adds a note, so `0 gone` and a `  − <Head>: <item>` line are never asserted. Likewise, nothing checks that two copies of one item count as two. Add a test that asks, then removes or changes a `- SHOWN:` note (or has a note repeated twice and then once), asks again, and asserts the exact `N added, M gone` line and the `−` line under the right head.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R3's pruning and R4's `changed` hold only the entry's `lines` and `asked`, but no test covers a record whose entry is missing `lines`.

tests/test_land.py: R3's pruning and R4's `changed` hold only the entry's `lines` and `asked`, but no test covers a record whose entry is missing `lines`. In `shown_changes`, `entry["lines"]` and `entry['asked']` are read straight from the record, after `read_shown` has checked the shape. Add a case with a record that parses, with the right top-level keys and an entry missing `lines`. It should show that `read_shown` turns it into none plus a warning, not a `KeyError`. If `read_shown` already checks entries, a test must pin that. `test_a_broken_shown_record_is_a_warning_never_a_refusal` only covers a bad top level.

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: fixed
By: test

## F8. [nit] [correctness] `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block

tests/test_land.py: `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block

Evidence: tests/test_land.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F9. [important] [context] AGENTS.md:~475 (the "Writes before a WAIT" paragraph, which says "three writes made with no WAIT outside the eight above, since each is state like the main lock, not an artifact").

AGENTS.md:~475 (the "Writes before a WAIT" paragraph, which says "three writes made with no WAIT outside the eight above, since each is state like the main lock, not an artifact"). `land-check --asking` (`cmd_land_check()`, `write_shown()`) now writes `sdlc-factory-land-shown.json` and `.md` in the git common dir before the land WAIT, with no WAIT of its own. It is the same kind of write: state, never a checkout. The diff adds it to no list, and the diff's only AGENTS.md edit is the `preview` rename. Add a one-line pointer after the factory-state sentences. For example: "and `land-check --asking`, run once in the land skill's Step 2, records what that question shows in the git common dir (`write_shown()`), refused in an agent's session and under autopilot." Separately, AGENTS.md:344 calls `land-check` "a read-only reading". Add "but under `--asking`" there, or say that the pointer covers it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F10. [nit] [context] plugins/factory/skills/land/SKILL.md:~190: the Step 2 paragraph now runs past 100 columns, because a new sentence was joined onto an old line ("…and stop.

plugins/factory/skills/land/SKILL.md:~190: the Step 2 paragraph now runs past 100 columns, because a new sentence was joined onto an old line ("…and stop. Ask its `question` literally… one line saying what the yes does, a `⚠ ` line for each fact on"). Rewrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F11. [nit] [correctness] `land_shown()` is now unused by `cmd_land_check()`, which joins the blocks itself.

plugins/factory/scripts/landing.py:840: `land_shown()` is now unused by `cmd_land_check()`, which joins the blocks itself. Calling `land_shown(batch)` there, or sharing the join, would match the "shown is `land_shown(batch)`" claim in R5 literally

Evidence: plugins/factory/scripts/landing.py:840
Class: code review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F12. [nit] [correctness] `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block

tests/test_land.py:7455: `_signalled` and `_note` could be shared with the existing `_ready` helpers instead of defined in the change's block

Evidence: tests/test_land.py:7455
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F13. [important] [context] This is a round-1 nit that is still true, so I'm raising it again, and I made it a CHANGE because the rework joined more text onto the same line.

plugins/factory/skills/land/SKILL.md:191-193: This is a round-1 nit that is still true, so I'm raising it again, and I made it a CHANGE because the rework joined more text onto the same line. The Step 2 paragraph still has one line over 100 columns. It reads "stop. Ask its `question` literally, as printed; never word your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on". Rewrap it at about 100 columns.

Evidence: plugins/factory/skills/land/SKILL.md:191-193
Class: docs review, round 2
Disposition: fixed
By: docs

## F14. [nit] [context] plugins/factory/skills/land/SKILL.md:~193: the same line as the CHANGE above, in nit form.

plugins/factory/skills/land/SKILL.md:~193: the same line as the CHANGE above, in nit form.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F15. [nit] [correctness] `cmd_land_check()` still joins the blocks itself (`"\n\n".join(blocks)`).

plugins/factory/scripts/landing.py:1947: `cmd_land_check()` still joins the blocks itself (`"\n\n".join(blocks)`). `land_shown()` at line 840 does the same join and is no longer called from there, so calling it would match the "shown is `land_shown(batch)`" claim literally

Evidence: plugins/factory/scripts/landing.py:1947
Class: code review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F16. [nit] [correctness] `_signalled` and `_note` could be shared with the existing `_ready` helper at line 446 instead of defined in the change's block

tests/test_land.py:7458: `_signalled` and `_note` could be shared with the existing `_ready` helper at line 446 instead of defined in the change's block

Evidence: tests/test_land.py:7458
Class: test review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F17. [nit] [context] plugins/factory/skills/land/SKILL.md:~193: my round-2 nit on this line is resolved, so I'm not raising it again.

plugins/factory/skills/land/SKILL.md:~193: my round-2 nit on this line is resolved, so I'm not raising it again.

Evidence: reviews/round-3/docs.md
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
