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

## F1. [nit] [correctness] `named` includes dropped changes, so a nit on a dropped change's `idea:` or `fixes:` line is left out of its theme's group, though `seed` would take it (`_open_claims()` skips dropped).

scripts/sdlc.py:8131: `named` includes dropped changes, so a nit on a dropped change's `idea:` or `fixes:` line is left out of its theme's group, though `seed` would take it (`_open_claims()` skips dropped). Filter with `c in live`. No test covers this line either, because the "taken" test only uses a `Nits taken in:` line.

Evidence: scripts/sdlc.py:8131
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] nit rows hard-code `"issues": []`, and nits can now be in a group command.

scripts/sdlc.py:8328: nit rows hard-code `"issues": []`, and nits can now be in a group command. A nit with a malformed `Issue:` line would be named for build, which `cmd_seed()` refuses. Carry the entry's real `entry_issues()` onto the nit row.

Evidence: scripts/sdlc.py:8328
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] if a lead's `entry.md` is empty or unreadable, `seed_drafts()` gives `ids: []`, and the line prints `/sdlc-factory:build ` with no id.

scripts/sdlc.py:8065: if a lead's `entry.md` is empty or unreadable, `seed_drafts()` gives `ids: []`, and the line prints `/sdlc-factory:build ` with no id. Use `drafts.get(lead)` only when it is non-empty.

Evidence: scripts/sdlc.py:8065
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `seed_drafts()` skips folders marked `opened`, but `_other_folders()` does not.

scripts/sdlc.py:8128: `seed_drafts()` skips folders marked `opened`, but `_other_folders()` does not. If `open-seed` stops before writing the intent, status can still name build for those seeds and `seed` would refuse. The case is narrow, and the intent asked for `seed_drafts()`.

Evidence: scripts/sdlc.py:8128
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] `/sdlc:status` can now print `held by seed <lead>'s draft` where a command goes, but the skill still says to recommend the command as printed and to give the exact command to run, so a held seed ranked first is offered as something to run.

skills/status/SKILL.md:77: `/sdlc:status` can now print `held by seed <lead>'s draft` where a command goes, but the skill still says to recommend the command as printed and to give the exact command to run, so a held seed ranked first is offered as something to run. Say that a held line is not a command and name what to recommend instead (the lead's line, which takes the whole draft). In the same paragraph, replace "under a theme holding two or more ideas the command that takes them all" with the new rule: two or more entries, at least one an idea or bug, leaving out what a draft or an open change holds.

Evidence: skills/status/SKILL.md:77
Class: ux review, round 1
Disposition: fixed
By: ux

## F6. [important] [context] it says `status --all` puts the group command "under a theme holding two or more ideas", taking "them all".

skills/status/SKILL.md:78: it says `status --all` puts the group command "under a theme holding two or more ideas", taking "them all". It is now offered under a theme with two or more open entries, at least one an idea or a bug. It takes the theme's ideas and bugs, then its nits, leaving out any a draft holds and any nit an open change takes in. Lines 75-79 also need the new non-command line: a seed another lead's draft holds shows `held by seed <lead>'s draft`. That matters because line 79 tells the session to recommend "the command `status` names, as printed". Edit lines 77-79 to say: "a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:` line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no command to recommend. `status --all` lists every candidate, grouped by theme, and under a theme holding two or more open entries, one an idea or a bug, the command that takes them as one change (less what a draft or an open change already takes)."

Evidence: skills/status/SKILL.md:78
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] the seed folder is listed as read "for the board's seed cards (`seed_drafts()`)", but `next_up()` now reads it too, for status's commands; adding "and Next up's commands" would complete the list

AGENTS.md:306: the seed folder is listed as read "for the board's seed cards (`seed_drafts()`)", but `next_up()` now reads it too, for status's commands; adding "and Next up's commands" would complete the list

Evidence: AGENTS.md:306
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] "A seed another lead's draft folder holds … names that draft" holds for idea and bug lines only.

docs/REFERENCE.md:661: "A seed another lead's draft folder holds … names that draft" holds for idea and bug lines only. A held nit's row in `status --all` still shows the nits command, so "An idea or a bug" would be exact

Evidence: docs/REFERENCE.md:661
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [correctness] "the lead's line instead, which takes the whole draft" holds only with the factory enabled.

skills/status/SKILL.md:79: "the lead's line instead, which takes the whole draft" holds only with the factory enabled. With it off, the lead's line is `/sdlc:intent <lead>` alone, as `test_a_seed_another_draft_holds_names_its_draft` asserts. Qualify the clause with "when the factory is enabled".

Evidence: skills/status/SKILL.md:79
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code
