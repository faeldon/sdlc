---
id: 685
slug: local-landing-reads-the-remote-first
tier: 2
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T02:07Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-5
depends_on:
serves: [O2]
origin: self
---

# 685 — A local landing reads the remote before its merge

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Under `[git] land = "local"`, `sdlc.py close` never reads the remote before it lands. Its merge is
a plain `merge --ff-only` of the change's branch into the local base (`closing._step_merge()`),
and the push comes last, after the folder, worktree and branch are gone (`_step_push()`). When
someone else pushed to the remote's base in the meantime, that push is refused, and the close
reports `push_failed` and stops there: the change has landed locally on a base that has now
diverged from the remote's. No command repairs that. `/sdlc:publish` refuses the same push, and
the plugin never merges or rebases the base, so the person is left to untangle it by hand.
`sdlc.py release` has the same exposure: it commits and tags on the local base without reading
the remote, and pushes after.

Since 681 the early stages (`new --worktree`, `base`, `resolve`) pull the base first through
`closing.pull_base()`, so a clone is rarely far behind. A landing is the one stage that still
doesn't look, and it is the one where being wrong costs the most. This repo itself lands locally
and pushes at close, so it has the exposure. `tests/test_pull_request.py` pins that a local close
fetches nothing; that changes on purpose here.

## Outcome

- With `land = "local"` and `[release] remote` a remote here, `close` and `release` run the shared
  pull (`closing.pull_base()`) before anything of theirs is written: before close's merge, and
  before release's commit.
- A base that was only behind is brought up by the pull. A change whose branch is then behind the
  base is refused as it is today (`merge --ff-only` won't take it), with the way on it already
  names: `base` or ship again, and close again. Nothing has landed.
- A base that has diverged from the remote's is refused before the merge, saying what each side
  holds and that nothing landed.
- A base that is only ahead (landed work not pushed yet) lands as today.
- With no such remote, nothing is read and close and release run as today.
- `close --check`, `release --check` and the questions say what the pull found, so the yes sees
  it.
- Tests show each case without reaching the network.

- **Moves O2:** a landing no longer leaves a diverged base that only hand git repairs.

## Adds or removes

It adds one call in two commands, and one refusal: a diverged base before a local landing. It adds
no pull logic of its own; when the base may move stays `pull_base()`'s rule. Reordering close so
the push comes before the local merge would remove the window entirely, and isn't proposed: it
would change what a rerun resumes and what `push_failed` means, and the window this leaves is the
seconds between the merge and the push, not the life of the clone.

## Affected

- **Area:** core's landing and release.
- **Files & components:** `scripts/closing.py` (`cmd_close()`'s refusals and its local path,
  `pull_base()` reused), `scripts/sdlc.py` (`cmd_release()`, `_release_refusals()`),
  `skills/close/SKILL.md`, `skills/release/SKILL.md`, `docs/REFERENCE.md`, `AGENTS.md`,
  `tests/test_pull_request.py`, `tests/test_base_pull.py`, close's and release's tests.
- **Downstream:** every host that lands locally with a remote, the factory's train (it lands each
  change through `sdlc.py close`), and autopilot.
- **Contracts:** the writes before a WAIT (the pull is a named exception; here it also runs after
  a yes); *Closing* (every git step refuses rather than forces, a rerun resumes, a refused push
  never fails a close); *Releasing* (`_release_refusals()`); `--check` commands in `READ_ONLY`
  must stay read-only; `sensitive` path `closing.py`; no git call names `main`; the scripts run
  on Windows.

## Constraints

- Never a stash, merge, rebase or reset of the base: the pull is forward only, `pull_base()`'s.
- `close --check` and `release --check` stay read-only: they may read the remote, never move the
  base.
- A close that has already merged (a rerun) never refuses for the remote: the change has landed.
- A dropped change's close and a close under `land = "pr"` are unchanged.
- Tests never reach a real remote.

## Open questions

- ~~An unreadable remote: a note, or a refusal?~~ Resolved: a refusal only when this close or
  release would push (`git.push` names it); a note otherwise (spec R8).
- ~~In this repo read in place, is a range `pull_base()` leaves for the person a refusal at a
  landing?~~ Resolved: yes, with the hand command (spec R7).
- ~~A factory train under `land = "local"`: does begin pull instead?~~ Resolved: no factory
  change; the train follows the move its close pulled in (spec R16).
- ~~How `--check` reads the remote without fetching or moving anything?~~ Resolved: by
  `ls-remote` alone (spec R10).
