---
id: 643
slug: failed-build-resumes-its-session
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-27T22:23Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-3
depends_on: [642]
serves: [O5]
origin: self
fixes: [2026-12-28-3]
---

# 643 — A failed build resumes its own session for the report

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`agent <NNN> --task build` files nothing when the builder's session exits non-zero, ends without
its final result line, or gives no reply: `_claude()` in `plugins/factory/scripts/factory.py`
returns no replies on any of those, so no `build/round-<N>.md` is written, even when the session's
last message was a complete round report. `verdicts` then names `build` again, and `--task build`
always starts a fresh session (a new uuid), since `build` isn't in `RESUMES`, so the round's work is
paid for twice: the new session re-reads the change and the edits the failed one left in the
worktree before it can report.

Seen on 642 on 2026-12-27: its builder ran 45 minutes (175 turns, $12.45), its last message was the
full round 1 report, the process exited 1 with no result line and no cause in stdout's tail, and
the only way on was a fresh build (bug 2026-12-28-3).

## Outcome

- After a build session that failed and filed no report, the next `agent <NNN> --task build` for
  the same round resumes that session (`--resume <its id>`, the last in `runs/builder.sessions`)
  and tells it that its session ended before its report was filed, so it gives its round report
  again; that reply is filed as `build/round-<N>.md` as any build's is.
- It resumes once a round: if the resumed session fails too, the next `--task build` starts a
  fresh session, as it does today.
- A first build, a build after a restart or upgrade's own rules, and every other task start their
  sessions exactly as they do today; a resumed session keeps the model and effort it started on.
- A test fails when the resume is removed: a failed build stand-in, then `--task build`, asserts
  `--resume` with the failed session's id; a second failure, then `--task build`, asserts a fresh
  `--session-id`.

## Adds or removes

Adds one case to when `cmd_agent()` resumes the builder, and one prompt part. Nothing underneath
would do instead: the strict check in `_claude()` is right (a session that dies mid-reply may leave
half a report, which reviewers must never read as finished), so the fix is a cheaper way on after
it, not a looser check. Filing the failed session's last reply as it stands was turned down for
that reason.

## Affected

- **Area:** the factory's agent runner
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_agent()`'s resume choice,
  knowing a failed build session from `runs/costs.jsonl` or the session ledger), the builder's
  prompt parts, `plugins/factory/README.md` where it says what a failed session does, and
  `tests/` for the factory's agent command
- **Downstream:** the supervisor running `/sdlc-factory:build`, and autopilot, which run
  `--task build` on `verdicts`' `build`; a host's factory runs
- **Contracts:** "a failed session files no reply ... and is reported, never retried" stays true:
  nothing retries on its own, the next `--task build` is the supervisor's step as now

## Constraints

- Never file a reply from a session that failed; only a resumed session's clean reply is filed.
- At most one resume per round, so a session that fails for its own reason (its context, its
  model) can't be paid for over and over.
- No change to what any other task resumes, or to a session the person stopped (`stop`), which
  stays as it is.
- 642 is rewriting the evidence and mend code in `cmd_agent()`; this lands after or beside it
  through the train, keeping only the resume choice.

## Open questions

- Is the failed session told by its costs row (a failure recorded for its session id and round),
  or by a mark the failure writes? Whichever a vouched record already holds.

## Approach

In `cmd_agent()`, where `resumed` is decided, add: `task == "build"` and the last session in
`runs/builder.sessions` was started for this round, failed, filed no `build/round-<N>.md`, and
wasn't itself such a resume. Then resume it, with a new prompt part (`build`, `report-again`) saying
its session ended before its report was filed, and to give the round report again from what it
did, checking the worktree as it stands. Record the resume so a second failure falls back to a
fresh session. Say so in the factory README's account of a failed session. Test both paths with
the `_claude()` stand-in the agent tests already use.
