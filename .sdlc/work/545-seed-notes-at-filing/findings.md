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

Skill evals: ran, 3 of 4; environment: idea; run: .sdlc/reports/cases-2026-12-24-3
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the spec's Design says script tests that need no shebang fake are marked `portable`.

tests/test_bugs.py:1345: the spec's Design says script tests that need no shebang fake are marked `portable`. Of the new notes tests here, only the join test is, so Windows CI skips the `config`, `inbox-commit --notes`, `take-notes` and `drop` paths

Evidence: tests/test_bugs.py:1345
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `filed_notes()` and `remove_filed_notes()` repeat `sdlc.py`'s versions with a different return shape, and no test ties the two together.

plugins/factory/scripts/factory.py:11788: `filed_notes()` and `remove_filed_notes()` repeat `sdlc.py`'s versions with a different return shape, and no test ties the two together. A pure `filed_notes()` path function in `run_records.py` would leave one definition of where a seed's notes are

Evidence: plugins/factory/scripts/factory.py:11788
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `open-seed` now runs `shutil.copyfile` onto the worktree's `.sdlc/reports/notes.md` without unlinking it first, as the old `unlink` and `move` did.

plugins/factory/scripts/factory.py:13016: `open-seed` now runs `shutil.copyfile` onto the worktree's `.sdlc/reports/notes.md` without unlinking it first, as the old `unlink` and `move` did. If the base branch ever tracked that path as a symlink, the notes would be written through it to a file outside the worktree. It needs a hostile commit already on the base branch, so it isn't practically exploitable. Fix: `target.unlink(missing_ok=True)` before the copy, which keeps the rerun behaviour.

Evidence: plugins/factory/scripts/factory.py:13016
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F4. [nit] [contract] the notes "may hold what the public entry can't", with nothing said about credentials.

skills/idea/SKILL.md:159: the notes "may hold what the public entry can't", with nothing said about credentials. They are plain text, and the spec-writer's session reads them later. Fix: add "never a password, token or key" here and in `skills/bug/SKILL.md`.

Evidence: skills/idea/SKILL.md:159
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [important] [correctness] R12 says `open-seed` removes the group's filed notes, but every case seeds one id (`_seeded(tmp_path, capsys, 1)`, seed `IDEA`), so removing only the lead's file would still pass.

tests/test_factory_seed.py:2368: R12 says `open-seed` removes the group's filed notes, but every case seeds one id (`_seeded(tmp_path, capsys, 1)`, seed `IDEA`), so removing only the lead's file would still pass. Add a case that seeds two ids (`[FILED, IDEA]`) with notes filed for both, runs `open-seed`, and asserts both filed files are gone while `BUG`'s stays.

Evidence: tests/test_factory_seed.py:2368
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R16's question and display wording has no proof.

.sdlc/work/545-seed-notes-at-filing/checks.md: R16's question and display wording has no proof. `test_every_wait_names_its_preview` only looks for `design notes` in the preview, and no section or test reads the new clause, so both skills could drop it and everything would stay green. In `## Filing drafts the notes`, or a section of its own, grep both filing skills' space-squeezed text for `keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md` and `Show them whole, beside the entry`, or each skill's own words for the latter.

Evidence: .sdlc/work/545-seed-notes-at-filing/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] the new rule to add after notes already there, rather than `Write` over the ones `take-notes` moved, has no check; add it to `## Build and drop say so`

plugins/factory/skills/build/SKILL.md:253: the new rule to add after notes already there, rather than `Write` over the ones `take-notes` moved, has no check; add it to `## Build and drop say so`

Evidence: plugins/factory/skills/build/SKILL.md:253
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F8. [nit] [correctness] `drop`'s refusal when git doesn't ignore the filed path is untested; only the failed write is, so add a case asserting nothing is stamped

scripts/sdlc.py:11929: `drop`'s refusal when git doesn't ignore the filed path is untested; only the failed write is, so add a case asserting nothing is stamped

Evidence: scripts/sdlc.py:11929
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] nothing tests `open-seed`'s `notes_failed` report when a filed file can't be removed

plugins/factory/scripts/factory.py:13016: nothing tests `open-seed`'s `notes_failed` report when a filed file can't be removed

Evidence: plugins/factory/scripts/factory.py:13016
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [important] [context] it says `close_cleanup` "is the one thing close deletes beyond the change's own folder, worktree and branch, only behind the question's yes".

AGENTS.md:173: it says `close_cleanup` "is the one thing close deletes beyond the change's own folder, worktree and branch, only behind the question's yes". Close now also removes filed design notes in the main checkout (`_step_remove_notes()` in `scripts/closing.py`), for seeds or bugs the change named whose entries the register no longer holds. Edit it to: "and, with the filed design notes of the entries the change retired (`_step_remove_notes()`, 545), it is all close deletes beyond the change's own folder, worktree and branch; the cleanup runs only behind the question's yes."

Evidence: AGENTS.md:173
Class: docs review, round 1
Disposition: fixed
By: docs

## F11. [important] [context] under *Output checks* it says the intent has "no line of the intent template's `<…>` prompts left in it", and line 833 says "no template prompt line" for the spec.

docs/REFERENCE.md:832: under *Output checks* it says the intent has "no line of the intent template's `<…>` prompts left in it", and line 833 says "no template prompt line" for the spec. `_scaffold_left()` now skips lines inside a code fence, so a fenced line that quotes a prompt is no longer a gap. Edit line 832 to "no line of the intent template's `<…>` prompts left in it outside a code fence", and line 833 to "no template prompt line outside a fence".

Evidence: docs/REFERENCE.md:832
Class: docs review, round 1
Disposition: fixed
By: docs
