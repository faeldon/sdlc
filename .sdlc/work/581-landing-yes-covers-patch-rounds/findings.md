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

## F1. [nit] [correctness] D1 has the put-back carry each done round's own diff.

plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff. Spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". The decision is logged as an open default, so it is not a CHANGE. The spec text should be amended when the change lands, or the person should tick D1.

Evidence: plugins/factory/scripts/train.py:451
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] `test_fixed_lines_read_in_several_shapes` is parametrised, but I did not check that its cases are copied from real builder reports.

tests/test_patch_round.py:846: `test_fixed_lines_read_in_several_shapes` is parametrised, but I did not check that its cases are copied from real builder reports. Part of the correctness pass asks for that for readers of agent-written text (here, the `- FIXED:` and `KEPT:` lines).

Evidence: tests/test_patch_round.py:846
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [important] [contract] **A train round's review replies and its arbiter's `verified.md` aren't protected from the builder, and a builder session now runs after those replies are written, with no person to check them before the code lands.** `patch-check` starts the gate and the reviewers in one group, so by the time a red gate leads `_train_verdicts()` to `fix`, `reviews/patch-<k>/<role>.md` already holds this build's replies.

plugins/factory/scripts/patch_round.py:528: **A train round's review replies and its arbiter's `verified.md` aren't protected from the builder, and a builder session now runs after those replies are written, with no person to check them before the code lands.** `patch-check` starts the gate and the reviewers in one group, so by the time a red gate leads `_train_verdicts()` to `fix`, `reviews/patch-<k>/<role>.md` already holds this build's replies. The `patch-fix` builder then runs. It has `Write` and `Bash`, and `watched_texts()` covers only `WATCHED` (`decisions.md`, `spec.md`, `runs/edited.md`, `runs/unrecorded` and the `UNRUN` note), so nothing in the change folder's `reviews/` is guarded. When the red was a flake, the new `gate` prompt part tells the builder to "change nothing", so `patch_build_id()` stays the same. `_reply_current()` checks only that `<role>.md` exists and that the vouched `<role>.build` holds the current build id; it never checks the reply's own text. A `CHANGES` reply the builder rewrites to `VERDICT: PASS` therefore counts. So does a `verified.md` it writes dropping every ask, since `read_verified()` is read unvouched. The round then ends `done` and `land --patched` amends it. `kept_answered()` passes the old landing round and no landing review reruns, so under an `auto` or person train the code reaches the base branch, and is pushed where `git.push` names close, with no judging agent's verdict standing and no person. Today's person round gates, then fixes, then reviews, so no builder session ever follows its reviews; this change opens that window. A stale `verified.md` from an earlier build is also reused when a re-review repeats the same ask. Fix: tie each reply to the script's own write. Have `record_review_build()` vouch `<build id>\n<sha256 of the reply as cmd_agent wrote it>` and have `_reply_current()` compare both. Vouch `verified.md` in `cmd_agent` for `patch-arbitrate`, recording the build it weighed, and in `_train_verdicts()` accept it only when it is vouched for the current build. Otherwise name `arbitrate` again. Alternatively, add `reviews/patch-<k>/` to what `watched_texts()` snapshots for a builder session in a train round, so any edit there stops the round.

Evidence: plugins/factory/scripts/patch_round.py:528
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [contract] a sensitive path holding a newline would write a `TERMS:` line `read_patch_ask()` can't read.

plugins/factory/scripts/patch_round.py:762: a sensitive path holding a newline would write a `TERMS:` line `read_patch_ask()` can't read. `patch_state()` would still call the round running while `patch_asks()[k]` raises `KeyError` in `patch_verdicts()`; reject or escape such a path in `open_train_round()`

Evidence: plugins/factory/scripts/patch_round.py:762
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [correctness] the `in place` and `terms` greps match text that existed before the change, so they prove little; a narrower token would be stronger

.sdlc/work/581-landing-yes-covers-patch-rounds/checks.md:1: the `in place` and `terms` greps match text that existed before the change, so they prove little; a narrower token would be stronger

Evidence: .sdlc/work/581-landing-yes-covers-patch-rounds/checks.md:1
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [important] [context] AGENTS.md:417-425 (the factory paragraph): the diff drops the hook's description, `The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)`, and leaves only `(`instruct --hook`)`.

AGENTS.md:417-425 (the factory paragraph): the diff drops the hook's description, `The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)`, and leaves only `(`instruct --hook`)`. Nothing in 581 touches the hook, and `factory.py` still prints `orienting.md` (around line 8362). So the deletion is a stale revert of text from 81bb84e0. Restore the original sentence and keep the new `Bar autopilot's, a train patches in place, halting on a fourth round, a loop or changed terms (581).` sentence.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [important] [context] plugins/factory/README.md, the *Mechanism* train bullet (the `step … ejects a change the gate found at fault as your yes approved` paragraph, around line 237): the edit left a very long line, `patches in place a change the gate found at fault or whose landing review kept changes, as your yes approved, runs each change's acceptance checks again…`, with a hard line break lost.

plugins/factory/README.md, the *Mechanism* train bullet (the `step … ejects a change the gate found at fault as your yes approved` paragraph, around line 237): the edit left a very long line, `patches in place a change the gate found at fault or whose landing review kept changes, as your yes approved, runs each change's acceptance checks again…`, with a hard line break lost. The same happened in the put-back sentence (`…of each round the train patched carried onto it (where that won't apply, `--eject` refuses…`). The content is true, so this is wrap only. Rewrap both lines at the repo's usual width (about 100 columns) when you make the other edit.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `bisections,` line {docs S low}.

docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `bisections,` line {docs S low}.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F9. [nit] [correctness] D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip".

plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". This is still an open default. Tick D1, or amend the spec when the change lands.

Evidence: plugins/factory/scripts/train.py:451
Class: code review, round 2
Disposition: recorded
Theme: docs
Cost: S
Value: med
By: code

## F10. [nit] [correctness] the `- FIXED:` cases are copied from real `- BUILT:` lines in history, because no real `- FIXED:` report exists yet.

tests/test_patch_round.py:846: the `- FIXED:` cases are copied from real `- BUILT:` lines in history, because no real `- FIXED:` report exists yet. That is acceptable until one does.

Evidence: tests/test_patch_round.py:846
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [context] docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `` `bisections`, `` line

docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `` `bisections`, `` line

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] plugins/factory/README.md:238-239 and 297-299: the rewrap left short ragged lines ("again as stacked while its `checks.md` is the", "amended into that commit (`Patched (patch-<k>): …`) when").

plugins/factory/README.md:238-239 and 297-299: the rewrap left short ragged lines ("again as stacked while its `checks.md` is the", "amended into that commit (`Patched (patch-<k>): …`) when"). Reflowing them to about 100 columns would tidy the wrap

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F13. [nit] [correctness] spec R15 says the put-back applies the diff "from the first train round's `BASE-TREE` to the stacked tip".

plugins/factory/scripts/train.py:451: spec R15 says the put-back applies the diff "from the first train round's `BASE-TREE` to the stacked tip". The code carries each done round's own diff (open default D1). Tick D1, or amend the spec when the change lands. This is raised again from round 2 and is not new.

Evidence: plugins/factory/scripts/train.py:451
Class: code review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F14. [nit] [contract] a sensitive path that contains a newline would write a `TERMS:` line that `read_patch_ask()` can't read.

plugins/factory/scripts/patch_round.py:762: a sensitive path that contains a newline would write a `TERMS:` line that `read_patch_ask()` can't read. `patch_state()` would then still call the round running, while `patch_asks()[k]` raises `KeyError` in `patch_verdicts()`. Reject or escape such a path in `open_train_round()`

Evidence: plugins/factory/scripts/patch_round.py:762
Class: security review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F15. [nit] [context] AGENTS.md:~301-313: the diff reflows the whole "skills' cases" paragraph, which holds no 581 content.

AGENTS.md:~301-313: the diff reflows the whole "skills' cases" paragraph, which holds no 581 content. The text is unchanged, but the reflow makes the diff harder to read

Evidence: reviews/land-2/docs.md
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F16. [nit] [context] docs/REFERENCE.md:~1733 and ~2860: the rewraps leave short ragged lines, such as a lone `` `bisections`, ``

docs/REFERENCE.md:~1733 and ~2860: the rewraps leave short ragged lines, such as a lone `` `bisections`, ``

Evidence: reviews/land-2/docs.md
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F17. [nit] [context] plugins/factory/README.md:~259-261 and ~319: the rewraps leave short ragged lines

plugins/factory/README.md:~259-261 and ~319: the rewraps leave short ragged lines

Evidence: reviews/land-2/docs.md
Class: docs review, landing round 2
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
