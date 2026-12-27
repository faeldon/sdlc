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

## F1. [nit] [correctness] the added sentence runs past the file's wrapped width, which leaves one very long line

plugins/factory/skills/land/resume.md:79: the added sentence runs past the file's wrapped width, which leaves one very long line

Evidence: plugins/factory/skills/land/resume.md:79
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `caller` and `head` get defaults (`"eject"`, `""`).

plugins/factory/scripts/train.py:669: `caller` and `head` get defaults (`"eject"`, `""`). Both callers pass them, so required parameters would stop a future caller from silently getting the eject wording

Evidence: plugins/factory/scripts/train.py:669
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [contract] the printed `git -C {tree} reset --keep …` doesn't quote the worktree path.

plugins/factory/scripts/train.py:729: the printed `git -C {tree} reset --keep …` doesn't quote the worktree path. If the repo root contains spaces or shell metacharacters, a pasted command breaks or does something unexpected. `shlex.quote(str(tree))` (POSIX) would fix it. The risk is low because the path is the person's own clone plus a slug that sdlc generates

Evidence: plugins/factory/scripts/train.py:729
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [correctness] `_round_diffs` gives `caller` and `head` defaults (`"eject"` and `""`), so a caller that forgets them silently gets the eject wording with an empty sha.

plugins/factory/scripts/train.py:669: `_round_diffs` gives `caller` and `head` defaults (`"eject"` and `""`), so a caller that forgets them silently gets the eject wording with an empty sha. `_put_back` is the only caller, so make both required

Evidence: plugins/factory/scripts/train.py:669
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [important] [context] The new text says `--eject` and `--stop` each name the `git -C <worktree> reset --keep <sha>` that puts the branch back by hand, and that `--eject` then names itself again.

plugins/factory/README.md:360-364: The new text says `--eject` and `--stop` each name the `git -C <worktree> reset --keep <sha>` that puts the branch back by hand, and that `--eject` then names itself again. The code differs: `_left_way_on("eject")` ends "discard or change them in <tree>, then run train --eject <NNN> again" and has no reset. Only the patch-rounds eject refusal (`_rounds_way_on`) names the reset. Reword so the reset by hand belongs to the patch-rounds refusal and to `--stop`, and the left-edits eject refusal names only the edit-and-eject-again way on. The sentence further down that begins "the refusal names each path…" already says this correctly for the left edits.

Evidence: plugins/factory/README.md:360-364
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [nit] [context] the "Every put-back keeps the landing's records…" line now runs past the wrap width of the paragraph around it.

plugins/factory/skills/land/resume.md:78: the "Every put-back keeps the landing's records…" line now runs past the wrap width of the paragraph around it. Re-wrap it.

Evidence: plugins/factory/skills/land/resume.md:78
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F7. [nit] [context] "and `--eject` then itself again" is awkward.

plugins/factory/README.md:362: "and `--eject` then itself again" is awkward. Say "and, for `--eject`, running it again".

Evidence: plugins/factory/README.md:362
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F8. [pre-existing] [contract] the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces.

plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above.

Evidence: plugins/factory/scripts/train.py:1030
Class: security review, round 2
Disposition: recorded
By: security

## F9. [nit] [context] the "Every put-back keeps the landing's records…" line still runs past the wrap width of the paragraph around it, and the next line is long too.

plugins/factory/skills/land/resume.md:78: the "Every put-back keeps the landing's records…" line still runs past the wrap width of the paragraph around it, and the next line is long too. Re-wrap it.

Evidence: plugins/factory/skills/land/resume.md:78
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [context] "`--eject`'s then names `--eject` again" is still awkward.

plugins/factory/README.md:363: "`--eject`'s then names `--eject` again" is still awkward. Say "and, for `--eject`, running it again".

Evidence: plugins/factory/README.md:363
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
