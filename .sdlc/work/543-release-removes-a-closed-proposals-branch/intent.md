---
id: 543
slug: release-removes-a-closed-proposals-branch
tier: 2
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T12:06Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-23-5
depends_on: []
serves: [O3]
origin: self
---

# 543 — Release removes the sdlc-release branch a closed pull request left behind

## Problem

A release through a pull request pushes its commit to `sdlc-release` on `release.remote` and keeps
the release's record, `RELEASE_RECORD` in the git common dir, with the commit it pushed
(`pushed`). When that pull request is closed without merging, and the person then makes the release
locally, `_release_pr()` in `scripts/closing.py` reads the record as `begins` and returns None. It
does that when the base branch's `[git] land` is back at `local`, and `cmd_release()` then makes
the release on the base branch as it always did.

Nothing in that path deletes `sdlc-release` from the remote, and nothing tells the person it is
still there. Once the record is gone, the next release through a pull request reads the branch's
tip as a commit release didn't push. `_release_foreign()` then refuses with "holds commits release
didn't push, which it never overwrites", and names a `git push --delete` for the person to run by
hand. That is a stop for a branch the plugin itself pushed, and the person has to judge whether the
commit on it is safe to throw away.

Left undone by 534-release-through-a-pull-request, carried forward when it landed (its `notes.md`).

## Outcome

- After a release whose pull request was closed unmerged is made another way, `sdlc-release` is
  gone from the remote, deleted with a lease naming the commit release pushed there. Alternatively
  it is still there, and the release's report says so, with why and the one command that removes
  it.
- A commit anyone else pushed to `sdlc-release` since release pushed its own is never deleted. The
  lease refuses it, and the refusal names it, as `_release_foreign()` does today.
- The next release through a pull request after such a release doesn't stop on the leftover
  branch release itself pushed.
- The question the release asks names the deletion before it happens, so the yes covers it. A
  release whose question names no deletion deletes nothing.
- Tests in `tests/test_release_pr.py` (or beside the existing release-through-a-pull-request
  tests) cover the leftover branch deleted, the branch left when someone else pushed to it, and a
  later proposal that no longer stops on it. Each is against a bare remote.
- **Moves O3:** a release after a closed pull request doesn't stop the next one.

## Adds or removes

It adds one deletion of a branch the plugin pushed, with the same lease `_drop_release_branch()`
already uses after a merged release, in one more case: a closed one. It adds no key. Nothing
underneath would do instead. The record is the only place that knows release pushed the commit,
and the local path forgets it, so either the deletion happens while the record still says so, or
the record outlives the local release.

## Affected

- **Area:** releasing, `closing.py`'s release through a pull request (534) and the local release
  that follows a closed one.
- **Files & components:** `scripts/closing.py` (`_release_pr()`, `_drop_release_branch()`,
  `_release_foreign()`, the release's question), `scripts/sdlc.py` (`cmd_release()` and the record
  it forgets), `scripts/run_records.py` if `RELEASE_LIFECYCLE` gains a move, `docs/REFERENCE.md`
  (*Releases*), and the release tests.
- **Downstream:** every host that lands releases through a pull request and once closed one.
- **Contracts:** AGENTS.md's *Only the named steps push*. `_push_change()`, the one forced push,
  is called only where the repo lands through a pull request, for `sdlc-release` alone, by
  `_propose_release()` and `_drop_release_branch()`, with a lease naming the exact commit expected.
  It is also behind the question release already asks, and `git.push`.

## Constraints

- The force push stays `_push_change()`'s, called only from `_propose_release()` and
  `_drop_release_branch()`, for `sdlc-release` alone, with its lease. The base branch is always
  refused.
- No deletion without the question naming it first.
- A commit release didn't push is never deleted or overwritten.
- AGENTS.md's `## Architecture` section is at its 400-line cap, so the change adds no net lines
  there.

## Open questions

- ~~Where does the deletion happen?~~ Resolved: in the local release that follows the closed pull
  request, while the record still holds `pushed` (spec, *Where the deletion happens*).
- ~~Does a deletion follow `git.push`, as release's other pushes do?~~ Resolved: yes; with it off,
  the branch is left and the report gives its command (R4, R5).
- ~~Should the record outlive a local release made after a closed proposal?~~ Resolved: no; only
  the ref `refs/sdlc/proposed/sdlc-release` is kept when the branch is left (R9).
