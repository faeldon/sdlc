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

Skill evals: ran, 2 of 3; environment: ship-behaviour; run: .sdlc/reports/cases-2026-12-04-5
Fresh review: ran

## F1. [nit] [correctness] `unreasoned()` looks for the `## Reconsider the approach` section with `RECONSIDER in lines`, which compares whole lines.

plugins/factory/scripts/run_state.py:133: `unreasoned()` looks for the `## Reconsider the approach` section with `RECONSIDER in lines`, which compares whole lines. `factory.py:2352` strips each line first. A heading with trailing whitespace would count as no reason and cost a mend round. Compare `line.strip()` instead.

Evidence: plugins/factory/scripts/run_state.py:133
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [contract] pass each path joined to its flag (`--add=PATH`, `--leave=PATH`), so an untracked file whose name starts with `-` doesn't make argparse refuse ship and stop the landing

plugins/factory/scripts/landing.py:1547: pass each path joined to its flag (`--add=PATH`, `--leave=PATH`), so an untracked file whose name starts with `-` doesn't make argparse refuse ship and stop the landing

Evidence: plugins/factory/scripts/landing.py:1547
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F3. [nit] [correctness] `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read.

tests/test_sdlc.py: `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read. Name what it forbids, which is a directory.

Evidence: tests/test_sdlc.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F4. [important] [context] AGENTS.md:"The factory" paragraph (the sentence "a reply whose evidence fails, holding verdict or decision lines that disagree, none of them first (`opening()`, …), a READY decision that leaves an open default it may not carry to the landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends"): this list of mended stops is now incomplete.

AGENTS.md:"The factory" paragraph (the sentence "a reply whose evidence fails, holding verdict or decision lines that disagree, none of them first (`opening()`, …), a READY decision that leaves an open default it may not carry to the landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends"): this list of mended stops is now incomplete. The diff adds `NO_REASON`, an ESCALATE with no reason the script reads, which is mended once a round through `mend.md`'s `reason` part. Add it to the list after the `uncarried()` clause, for example "an ESCALATE with no reason the script reads (`NO_REASON`)". Also add a clause saying the reply reader unwraps a one-pair backtick `- ESCALATED:` line (`unwrapped()`, copied in `factory_records.py` and pinned by a test), or point to `factory.py`.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] the edited bullet leaves a long line, and `to \`entries.md\`` now runs past the wrap.

plugins/factory/skills/land/SKILL.md:208-210: the edited bullet leaves a long line, and `to \`entries.md\`` now runs past the wrap.

Evidence: plugins/factory/skills/land/SKILL.md:208-210
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F6. [nit] [correctness] `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read.

tests/test_sdlc.py:2727: `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read. Name what it forbids, which is a directory.

Evidence: tests/test_sdlc.py:2727
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] the edited bullet leaves a long line (134 characters), and `to \`entries.md\`` now runs past the wrap.

plugins/factory/skills/land/SKILL.md:210: the edited bullet leaves a long line (134 characters), and `to \`entries.md\`` now runs past the wrap.

Evidence: plugins/factory/skills/land/SKILL.md:210
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [important] [correctness] A stray the landing leaves out stops the train at its next step, and land-fix commits it anyway

The landing now passes `--leave` for an untracked file the build's snapshot doesn't name, and it stays `??` in the worktree. But `_amend_record()` refuses anything dirty outside the change's folder, untracked files included, and `resolve --onto` and `land --close` call it next, so an unattended train stops at its next step instead of reaching close (the spec expected close's `cleanup_failed`). `cmd_land_fix()`'s `--commit` passes every dirty path outside the folder as the fix (`also=fixed`), so a stray left out at the commit is amended into the change's commit there: the fault this change fixes, by another path. The R7 test runs `cmd_land` alone and reaches neither.

Evidence: plugins/factory/scripts/landing.py:1548-1550, 1680-1692, 1880-1884
Class: another reader of the worktree still treats every untracked file as the change's own
Disposition: fixed
By: fresh

## F9. [important] [correctness] The build snapshot's paths are git-quoted, so the landing leaves out a new file whose name needs quoting

`_ship_args()` reads untracked paths raw from `git status -z` and checks each with `p in snap`, but the snapshot's keys come from `_changed_paths()`, which runs `git diff --name-only` and `git ls-files --others` without `-z`, so git quotes a name with a non-ASCII or special character (`"docs/na\303\257ve.md"`). Such a file the build wrote and the reviewers read is passed as `--leave`, listed in `left`, and lands missing. This diff newly makes the snapshot decide what is committed.

Evidence: plugins/factory/scripts/factory.py:1108-1114; plugins/factory/scripts/landing.py:1534, 1548-1550
Class: a path compared as text between two sources that write it differently
Disposition: fixed
By: fresh

## F10. [nit] [context] `cmd_land`'s docstring and a comment still say ship stages every path

After this change the landing passes `--leave` for strays, so "every path staged" is no longer true.

Evidence: plugins/factory/scripts/landing.py:1430, 1481
Class: a doc's claim the change made false
Disposition: fixed
By: fresh

## F11. [nit] [cost] Ship lists `git status` four times in one run

`cmd_ship` reads `git status` through `_dirty_paths` and `_own_untracked`, and `_stage_change` twice more; the checks and the staging could each act on a different listing.

Evidence: scripts/sdlc.py:4439, 4470, 4692-4695
Class: repeated reads of the same state
Disposition: minor
Reason: four local `git status` calls cost milliseconds, and nothing writes between them in one ship
By: fresh

## F12. [important] [correctness] A person's landing would commit an untracked file written after the yes

The first fix for F8 added, on a person's landing, the untracked paths `land_unreviewed()` reports; but `cmd_land()` reads them again when the train commits, not when the yes was given, so a file written in between (by `accept` or `cases`, run after the yes) would be committed, named only in the commit body.

Evidence: plugins/factory/scripts/landing.py:1467, 1524-1552; plugins/factory/scripts/landing.py:626-638
Class: a check of "what the person saw" computed from the state at a later time
Disposition: fixed
By: fresh

## F13. [important] [contract] R7 and the land skill said a path missing from the snapshot refuses, while the code exempted a person's paths

The spec's R7 and the land skill's ship bullet say a stray refuses; the first fix for F8 added a person's `land_unreviewed()` paths instead, citing an R13 this spec doesn't have.

Evidence: .sdlc/work/246-own-files-and-readable-escalations/spec.md:54-61; plugins/factory/skills/land/SKILL.md:208-209
Class: the spec and docs stop describing the code after a ship-time revision
Disposition: fixed
By: fresh

## F14. [important] [correctness] `entries.md` held a seed for the `-z` fix this diff now makes

Seed 2026-12-04-25, carried from `notes.md` by the stopped landing, asks for the `-z` reading F9 now does; close would have filed a done idea.

Evidence: .sdlc/work/246-own-files-and-readable-escalations/entries.md:3-7; .sdlc/work/246-own-files-and-readable-escalations/notes.md:3
Class: a carried-forward item a later revision made obsolete
Disposition: fixed
By: fresh

## F15. [nit] [correctness] `_changed_paths()` read its `-z` output through `_git()`, whose strip takes a first path's leading space

Evidence: plugins/factory/scripts/factory.py:507, 1108-1116
Class: raw `-z` output read through a stripping helper
Disposition: fixed
By: fresh

## F16. [nit] [correctness] A failed `git status` in `_ship_args()` reached the board as "untracked files the build didn't write"

Evidence: plugins/factory/scripts/landing.py:61-64, 1467, 1501
Class: one plain line used for two different failures
Disposition: fixed
By: fresh

## F17. [pre-existing] [correctness] `land-fix --commit` amends every dirty path outside the folder into the change's commit, untracked strays included

`cmd_land_fix()` passes every path `_dirty()` lists outside the change's folder to `_amend_record()` as the builder's fix, so a file a gate run wrote after the landing's commit is amended in: the fault 246 closes at the commit step, by another path.

Evidence: plugins/factory/scripts/landing.py:1881-1889
Class: a reader of the worktree treats every untracked file as the change's own
Disposition: recorded
By: fresh

## F18. [pre-existing] [context] A landing's stop record copies a command's stderr, absolute paths included, into the change's committed folder

`runs/land-step.md`'s `- PROBLEM:` line held `sdlc.py ship`'s refusal word for word, `ran the change's own code: /Users/…/scripts/sdlc.py` included, and the folder is committed with the change, so `test_nothing_in_the_repo_is_forbidden` failed this ship's gate until the stale record was deleted.

Evidence: plugins/factory/scripts/landing.py (`_land_refused()`, `factory._record_land()`); tests/test_nothing_local.py:112
Class: a machine's local path written into a committed record

Disposition: recorded

## F19. [pre-existing] [correctness] A landing rerun after a failed commit loses the commit's "Changed since its last review" line

`_unreviewed_at_test()` reads unreviewed paths only at `stage: test`; a rerun after a failed commit runs at `stage: shipped`, so `land_message()` gets none and the commit that lands omits the paths and `unreviewed=<n>`.

Evidence: plugins/factory/scripts/landing.py:1216, 1413, 1514
Class: a value computed at one stage and lost on a rerun at the next
Disposition: recorded

