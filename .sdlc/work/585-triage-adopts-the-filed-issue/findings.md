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

Skill evals: ran, 2 of 2; run: .sdlc/reports/cases-2026-12-26-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`.

scripts/sdlc.py:13165: `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`. If those hit the cached copy it costs only parsing; if not, it is one listing per entry. The spec says the cached copy is used, so I didn't verify further.

Evidence: scripts/sdlc.py:13165
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F2. [important] [contract] scripts/sdlc.py:13924 (`_closes_report`), scripts/register_github.py:974 (`filed_by_someone`), scripts/register_github.py:942 (`adopt`): R11's guard, that a change built from an outsider's issue never lands without a person, now depends on text the outsider can edit.

scripts/sdlc.py:13924 (`_closes_report`), scripts/register_github.py:974 (`filed_by_someone`), scripts/register_github.py:942 (`adopt`): R11's guard, that a change built from an outsider's issue never lands without a person, now depends on text the outsider can edit. Before this change, an outsider's request reached the landing as a number on the intent's `closes:` line. The ledger keeps a copy of that line that a branch can't edit (`factory.intent_closes`, 219), so the `issue` signal always fired. This change takes the change's own number off `closes:` (R10). The signal now comes only from `filed`, which is true only while the issue body holds a line reading exactly `<!-- sdlc:filed -->`. On GitHub, whoever opened an issue can edit its whole body at any time, including the part the plugin wrote. The filer can clear `filed` in two ways:

Evidence: reviews/round-1/security.md
Class: security review, round 1
Disposition: fixed
By: security

## F3. [nit] [context] docs/REFERENCE.md:~1385: the `mark-triaged` sentence runs about 140 characters past the wrapped lines around it.

docs/REFERENCE.md:~1385: the `mark-triaged` sentence runs about 140 characters past the wrapped lines around it. Rewrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F4. [nit] [context] docs/REFERENCE.md:~1370: the `new --seed` sentence wraps unevenly.

docs/REFERENCE.md:~1370: the `new --seed` sentence wraps unevenly.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F5. [nit] [context] skills/triage/SKILL.md:~230: the `mark-triaged` sentence runs on past the wrap.

skills/triage/SKILL.md:~230: the `mark-triaged` sentence runs on past the wrap.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F6. [nit] [correctness] `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`.

scripts/sdlc.py:13165: `recorded_issues()` calls `holder_of()` once per entry, and each call goes through `_holders()` and `view()`. If those hit the cached copy it costs only parsing; if not, it is one listing per entry. I didn't verify this further.

Evidence: scripts/sdlc.py:13165
Class: code review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F7. [important] [contract] scripts/register_github.py:988 (`filed_by_someone`), scripts/sdlc.py:13925 (`_closes_report`), plugins/factory/scripts/factory.py:2587 (`cmd_start`): A filer who closes their own issue can still clear R11's `issue` signal on a change that was opened by hand with `/sdlc:intent` and then built by the factory.

scripts/register_github.py:988 (`filed_by_someone`), scripts/sdlc.py:13925 (`_closes_report`), plugins/factory/scripts/factory.py:2587 (`cmd_start`): A filer who closes their own issue can still clear R11's `issue` signal on a change that was opened by hand with `/sdlc:intent` and then built by the factory. GitHub lets the person who opened an issue close it. `fresh()` lists open holders only (`holders(... --state open)`), and `view()` skips any holder that isn't `OPEN`, so a closed issue N is in neither `seen["issues"]` nor `seen["entries"]`. `filed_by_someone()` then gets no entry and an empty body, and returns False, so preflight sets neither `filed` nor `filed_unread`. Factory-opened changes are still protected, because open-seed and autopilot now write `record_own_issue()`. A hand-opened change has no ledger record of its own number: `cmd_start` runs only `record_closes()`, which records `closes:`, and R10 now keeps N off it. So nothing still says the change came from an outsider. The attack: the filer closes the issue after `/sdlc:intent` takes it up, the landing finds no other risk signal, and it approves itself as `Sdlc-Landed: by=auto`. Before this change the same path carried `closes: [N]`, so 219's ledger copy always fired the signal. Builder's D4 sees the hand-opened gap but only through a branch editing its own `sdlc.py`. Closing the issue needs no access to the repo at all. The fix has two parts:

Evidence: reviews/round-2/security.md
Class: security review, round 2
Disposition: fixed
By: security

## F8. [nit] [correctness] `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`.

tests/test_register_github.py:1156: `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`. That is the right level for it, but a case where the entry is missing (the fallback to the body marker the builder describes) has no test of its own.

Evidence: tests/test_register_github.py:1156
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F9. [important] [context] docs/REFERENCE.md:1373-1376 (the `filed` sentence in *Issues people file*): It says `preflight` names `filed` "read from the member's entry, … never from the body its filer can edit".

docs/REFERENCE.md:1373-1376 (the `filed` sentence in *Issues people file*): It says `preflight` names `filed` "read from the member's entry, … never from the body its filer can edit". That is no longer true. `register_github.filed_by_someone()` reads the entry first, so a filer who edits the mark out of their body doesn't clear the signal. It also still returns true when the body holds `<!-- sdlc:filed -->`. Also, `_closes_report` can print `filed_unread` when the issue can't be read, and no doc mentions it. Edit: say the entry decides, the body's mark only adds to it, and `preflight` reports `filed_unread` with its reason when the issue can't be read.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
By: docs

## F10. [nit] [context] the `mark-triaged` sentence ("issue, or the change's issue), closing those a verdict closed.

docs/REFERENCE.md:1386: the `mark-triaged` sentence ("issue, or the change's issue), closing those a verdict closed. It reads only … a run") is 144 characters, past the wrap around it. Rewrap it.

Evidence: docs/REFERENCE.md:1386
Class: docs review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F11. [nit] [context] the `new --seed` line wraps unevenly (106 characters, with `new` and `--seed` split across lines).

docs/REFERENCE.md:1370: the `new --seed` line wraps unevenly (106 characters, with `new` and `--seed` split across lines).

Evidence: docs/REFERENCE.md:1370
Class: docs review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: docs

## F12. [nit] [context] skills/triage/SKILL.md:~230: the `What it couldn't do it lists under failed: rerunning it` line runs past the wrap.

skills/triage/SKILL.md:~230: the `What it couldn't do it lists under failed: rerunning it` line runs past the wrap.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F13. [nit] [context] plugins/factory/README.md:~456 and ~1653: the reworded `closes:` lines run long, as do the `closes:` lines in `skills/intent/SKILL.md` that this change edited.

plugins/factory/README.md:~456 and ~1653: the reworded `closes:` lines run long, as do the `closes:` lines in `skills/intent/SKILL.md` that this change edited.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F14. [nit] [context] docs/REFERENCE.md:~1272: the register-table row now repeats the held-on-itself behaviour that the paragraph below says again.

docs/REFERENCE.md:~1272: the register-table row now repeats the held-on-itself behaviour that the paragraph below says again.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F15. [nit] [correctness] `_closes_report` tests `rec.get("ideas") or rec.get("idea") or rec.get("fixes")`, while `record_filed_issue` reads `idea` and `fixes` through `run_records.frontmatter`.

scripts/sdlc.py:13936: `_closes_report` tests `rec.get("ideas") or rec.get("idea") or rec.get("fixes")`, while `record_filed_issue` reads `idea` and `fixes` through `run_records.frontmatter`. They agree today, but two readers of the same "takes a seed" condition could drift.

Evidence: scripts/sdlc.py:13936
Class: code review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F16. [nit] [contract] `record_filed_issue()` throws away the `closes` exit and output, so a `start` that couldn't read the register records nothing and says nothing.

plugins/factory/scripts/factory.py:5832: `record_filed_issue()` throws away the `closes` exit and output, so a `start` that couldn't read the register records nothing and says nothing. A line in `start`'s output, saying `filed_unread` now carries the signal, would make it visible

Evidence: plugins/factory/scripts/factory.py:5832
Class: security review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F17. [nit] [correctness] `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`.

tests/test_register_github.py:1156: `test_a_planted_seed_marker_takes_no_other_seed` has no `tmp_path` or `gh`, so it only exercises `view()`. That is the right level for it, but the fallback to the body's `FILED_MARK` when the member's entry is missing has no test of its own.

Evidence: tests/test_register_github.py:1156
Class: test review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F18. [nit] [context] the `mark-triaged` sentence ("issue), and its parent … It reads only what is committed … so a run") is 144 characters, past the wrap around it.

docs/REFERENCE.md:1390: the `mark-triaged` sentence ("issue), and its parent … It reads only what is committed … so a run") is 144 characters, past the wrap around it. Rewrap it.

Evidence: docs/REFERENCE.md:1390
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F19. [nit] [context] the register-table row now says the held-on-itself behaviour that the paragraph below (~1284) says again.

docs/REFERENCE.md:1272: the register-table row now says the held-on-itself behaviour that the paragraph below (~1284) says again. Keep the row short and let the paragraph carry it.

Evidence: docs/REFERENCE.md:1272
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F20. [nit] [context] the "…never labelled `triaged`: its kind's label already keeps it out of `intake`.

skills/triage/SKILL.md:231: the "…never labelled `triaged`: its kind's label already keeps it out of `intake`. What it couldn't do it lists under `failed`: rerunning it" line is 122 characters, past the wrap.

Evidence: skills/triage/SKILL.md:231
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F21. [nit] [context] plugins/factory/README.md:456 and :461, and skills/intent/SKILL.md:358: the reworded `closes:` lines run long (127, 131 and 107 characters).

plugins/factory/README.md:456 and :461, and skills/intent/SKILL.md:358: the reworded `closes:` lines run long (127, 131 and 107 characters).

Evidence: reviews/round-3/docs.md
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F22. [nit] [correctness] `_closes_report` tests `rec.get("ideas") or rec.get("idea") or rec.get("fixes")`, while `record_filed_issue` reads only `idea` and `fixes`.

scripts/sdlc.py:14070: `_closes_report` tests `rec.get("ideas") or rec.get("idea") or rec.get("fixes")`, while `record_filed_issue` reads only `idea` and `fixes`. The two readers of "takes a seed" could drift apart.

Evidence: scripts/sdlc.py:14070
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F23. [nit] [contract] `_kept()` takes the first `keep_from` line, which can sit in the change's own rendered part; matching the first one after the `<!-- sdlc:<slug> -->` line would make the split independent of what the intent quotes

scripts/trackers/github.py:1307: `_kept()` takes the first `keep_from` line, which can sit in the change's own rendered part; matching the first one after the `<!-- sdlc:<slug> -->` line would make the split independent of what the intent quotes

Evidence: scripts/trackers/github.py:1307
Class: security review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F24. [nit] [correctness] the fallback to the body's `FILED_MARK` when the member's entry is missing has no test of its own (carried from round 3).

tests/test_register_github.py:1156: the fallback to the body's `FILED_MARK` when the member's entry is missing has no test of its own (carried from round 3).

Evidence: tests/test_register_github.py:1156
Class: test review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test

## F25. [nit] [context] the `mark-triaged` sentence runs well past the wrap around it.

docs/REFERENCE.md:1390: the `mark-triaged` sentence runs well past the wrap around it. Rewrap it.

Evidence: docs/REFERENCE.md:1390
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F26. [nit] [context] the new `triaged` sentence runs long.

skills/triage/SKILL.md:231: the new `triaged` sentence runs long. Rewrap it.

Evidence: skills/triage/SKILL.md:231
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
