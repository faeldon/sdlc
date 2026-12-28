---
id: 666
slug: close-refuses-when-github-is-unreachable
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T11:16Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-37
depends_on:
serves: [O2, O6]
origin: self
fixes: [2026-12-28-37]
---

# 666 — A close that can't reach GitHub stops instead of landing unarchived

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Fourteen changes landed between 2026-12-12 and 12-17 (#340, #341, #385, #387, #388, #392, #400 to
#407) without their GitHub issues being archived or closed. All were landed by
`/sdlc-factory:land`, with `[archive] target = "github"` on the base branch. Their `Close` commits
read only "Its artifacts are in <sha>.", with no "archived to" and no `Closes #N`, and the issues
sat open at `stage: plan` until they were closed by hand on 2026-12-28.

The cause is in close. `_close_target()` (`scripts/closing.py`) asks `sdlc.archive_unavailable()`,
whose GitHub tracker answers only whether `gh` is on PATH and `git remote -v` names github.com.
For target `github` or `none`, a reason there is stored as `archive.kept_because` and treated as
"nowhere to mirror to", a fine answer: close skips the archive and the issue's update, and lands.
For `none` that is right. For `github` it is a silent downgrade: the change has an issue, `new`
refused to open one without GitHub, and now close leaves that issue as it was, open, for good. The
pushes in those same runs reached GitHub, so the likely cause was `gh` missing from that process's
PATH (inferred: the reason was printed, never recorded).

Nobody was told. A hand `/sdlc:close` leaves "archive it to" out of its question, but the factory's
train (`plugins/factory/scripts/train.py`) reads only `released`, `deploy`, `push_failed`,
`problem` and `refusals` from a close, so the one landing yes covered fourteen skipped archives
unseen. Nothing reads them later: triage's intake skips `sdlc`-labelled issues, `sync` and a rerun
of close need the change's folder, and neither `status` nor `retro` looks for an open change issue
whose change has landed.

## Outcome

- With `archive.target = "github"` on the base branch, a close (or a drop's close) that can't
  reach GitHub refuses before its merge, naming why (`gh` not found, no github.com remote) and that
  a rerun once it is fixed lands the change archived. Nothing has merged, so nothing is lost.
- A factory landing that meets that refusal stops at that change's close with the reason in its
  words, as for any refused close, and a rerun of `/sdlc-factory:land` resumes it.
- `archive.target = "none"` closes exactly as today: no archive is an answer there.
- `REFERENCE.md` and the close skill no longer say an unreachable GitHub is a fine answer for
  target `github`.

## Adds or removes

It removes a special case more than it adds one: target `github` stops sharing `none`'s "nowhere to
mirror to" branch in `_close_target()`, and becomes a refusal like any other archive set up wrong
(the branch already used for the other targets). Nothing new is needed in the train: a close's
refusal already stops it. A later sweep for issues left open by older closes would be new code; the
fourteen known ones are closed, so it is an open question, not a requirement.

## Affected

- **Area:** close, and the factory's landing train that runs it.
- **Files & components:** `scripts/closing.py` (`_close_target()`, and whatever drop's close shares
  with it), `scripts/sdlc.py` (`archive_unavailable()`, only if its wording changes),
  `plugins/factory/scripts/train.py` (only if a close's refusal needs saying differently),
  `skills/close/SKILL.md`, `docs/REFERENCE.md`, `tests/`.
- **Downstream:** every host with `archive.target = "github"`: a close that used to land unarchived
  now stops and asks for `gh`. Hosts with `none` or a command target see no change.
- **Contracts:** close's steps refuse rather than force, and a rerun resumes (closing.py's
  docstring); `.sdlc/work/` folders are removed only once archived where a tracker is configured
  (REFERENCE.md, *`.sdlc/work/` and worktrees*). `[review] sensitive` names `scripts/closing.py`
  and `plugins/factory/scripts/train.py`.

## Constraints

- The refusal comes before the merge, so a stopped close leaves `main` untouched and the change in
  its worktree, as every other close refusal does.
- A close past its merge (a rerun after a later step failed) must still be able to finish:
  refusing there would strand a landed change.
- `archive.target = "none"` and command targets behave as today.
- The check stays offline and cheap: no network call is added to decide availability.

## Open questions

- ~~Should a change already past its merge, rerun while GitHub is unreachable, refuse until GitHub
  is back, or finish its local steps and leave the archive owed?~~ Resolved: it refuses until
  GitHub is back (spec R3), the state a failed archive step already leaves; a rerun then lands it
  archived.
- ~~Should the `Close` commit also record a skipped archive (an `Sdlc-Archive: skipped: <reason>`
  trailer) for target `none`?~~ Resolved: no; the `Close` commit's tree holds `target = "none"`,
  so history already says why (spec, *Alternatives rejected*).
- ~~Should `status`, `retro` or triage's intake list an open `sdlc`-labelled issue whose change has
  a `Close` or `Drop` commit on the base branch?~~ Resolved: out of this change's scope; the
  fourteen known ones are closed, and a sweep would be new code (spec, *Scope*).
