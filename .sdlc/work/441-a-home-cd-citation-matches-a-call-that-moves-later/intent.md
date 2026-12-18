---
id: 441
slug: a-home-cd-citation-matches-a-call-that-moves-later
tier: 1
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T04:50Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-11
depends_on:
serves: [O6]
origin: self
---

# 441 — A citation's leading cd home matches a call that started at home and moved later

## Problem

A behaviour check often cites a command as `cd <path-to-clone>/.claude/worktrees/<change> &&
<command>` when its shell was already in that worktree and it ran `<command>` alone.
`evidence_problems()` (`plugins/factory/scripts/evidence.py`) already allows for this (305, 322,
337). When a citation matches no call as written, `_home_cd()` strips a leading `cd` into the
session's own checkout, and the rest is looked up among `_home_calls()`, the calls that ran from
home.

`_home_calls()` admits a call only when the session was at home before it **and** every `cd`,
`pushd` or `popd` inside the call names home (`all(moves)`). A scratch-repo check is exactly a
call that starts at home and moves away inside itself: `S=$PWD/scripts/sdlc.py; D=$(mktemp -d);
cd $D && git init … && uv run --script $S setup-commit …`. It ran from the worktree (its `$PWD`
says so), but its own `cd $D` keeps it out of `_home_calls()`, so the cited `cd <worktree> && S=…`
reads as never run.

That is what stopped 436's round-1 behaviour check three times. Its first reply, its mend and its
fresh reask all cited the same calls, so the run ended at `ship it by hand`. The reply's
`VERDICT: PASS` and its recorded runs, each exiting 0 in run 1, call 6 and run 2 of
`build/round-1.behaviour.evidence.md`, were sound. 434's and 435's behaviour checks needed a mend
for the same shape. The idea is 2026-12-18-11.

## Outcome

- A citation `cd <own checkout> && <rest>`, where `<rest>` equals a recorded call **whole**, counts
  as that call's run when the session was at home before the call, whatever `cd` the call itself
  makes after its start. A test in `tests/test_evidence_record.py` fails if 436's shape (a call
  `S=$PWD/x; D=$(mktemp -d); cd $D && …`, cited with a leading `cd` into its own worktree) is
  reported as never run, for the builder and for the behaviour role.
- Everything else reads as today:
  - a citation whose `<rest>` only matches a **part** of such a call;
  - a call made after the session moved away with no `Shell cwd was reset to <own>` line;
  - a `cd` into any other directory or another change's worktree.

  The existing 305, 322 and 337 tests (`test_a_cd_into_the_session_s_own_checkout_is_satisfied`,
  `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`,
  `test_a_cd_elsewhere_still_has_to_have_run`, `test_a_cd_home_after_a_trip_elsewhere`) pass
  unchanged.
- Where the session is after such a call is still `_home_calls()`'s rule: a move with no reset
  line leaves the session away for the next call.

## Adds or removes

It removes one condition from what counts as a call made at home, for a citation that matches the
call whole. A whole match already repeats every `cd` the call made, so the citation claims nothing
the call didn't run. Nothing is added. The alternative, telling reviewers to cite without the `cd`,
has already failed three times on 436 alone, because the prompt asks for commands as they ran and
the reviewers keep naming where they ran them.

## Approach

In `plugins/factory/scripts/evidence.py`, split what `_home_calls()` decides into two parts:
- **where a call started**: at home before it, as the loop already tracks with `at_home`;
- **whether it moved**: every move home, which today gates the whole call.

Then, in `evidence_problems()`'s `lookup()`, look up `_home_cd()`'s `rest` first for a whole match
(`_expected_run()`'s `call`) among the calls that started at home. Keep the current
`_home_calls()` set for a part match (`part`), so a part after an inner `cd` elsewhere is never
read as run at home. Keep `_home_calls()`'s docstring accurate, and add the reason (this change's
number) beside 305/322/337 in it.

Add the tests above beside `test_a_cd_home_after_a_trip_elsewhere`, using `_in_tree()` and
`_call()`. Cover these cases:
- 436's shape is satisfied, as a whole match;
- the same rest cited as a part of a longer call is still refused;
- a call after one that moved with no reset line is still refused;
- a `!`-led citation of a whole home call that moves still expects its non-zero exit.

Update the factory README's or `evidence.py`'s module docstring line on leading `cd` citations if
it states the all-moves-home rule.

## Open questions

- None the build can't settle: the rule for where the session is after a call stays as 322 and 337
  set it.
