Two changes are kept: C5, a docs fix, and none of the code changes. C1, C2 and C3 go against what the spec chose on purpose, and C4 describes behaviour the code already had.

- DROPPED: code: C1: spec: scripts/sdlc.py:3856: a pull request on a branch named like a change, whose change ended on the base branch or never was one, shows in neither section — R4 and the Design say ownership is decided by the branch name and `fork` alone, "never by walking the base branch's history", so the board's poll pays nothing. R4's own check counts `012-sort-drafts` from the repo as owned.
- DROPPED: code: C2: spec: scripts/sdlc.py:6157: a pull request the person opened from their own fork gets `/sdlc:review-pr N`, which refuses the author's own — R6's table gives a fork's unapproved one `/sdlc:review-pr N`, yours. The spec's rejected alternatives turn down reading the login (`gh api user`) to keep R12's "GitHub is asked no more often", and the intent's resolved question settles a fork's as the person's step.
- DROPPED: code: C3: spec: scripts/sdlc.py:15202: `intake` now reads the pull-request listing over the network when it is due, writes the cache, and calls `remote_proposals()` just for its note — R15 names `pr_reading.for_status(home, cfg, [])` (asked only when due) and "`remote_proposals()`'s note". The Design says `intake` writes `PR_CACHE` as `status` does and stays in `READ_ONLY`. The history walk happens only when a teammate's change pull request is open, and it costs time but nothing more.
- DROPPED: code: C4: false: scripts/trackers/github.py:483: fork pull requests now use up the listing's limit, so a teammate's retrospective can drop off unsaid — the old code already sliced `rows[:limit]` before filtering out forks, so forks always used up the limit. That is no regression, and the spec says so. `_say_others()` not checking `more` predates this change: the diff touches only its filter.
- KEPT: docs: C5: docs/REFERENCE.md:1874-1878: the paragraph says a fork's pull request is always the person's. In `_unowned_step()`, a fork's that is stopped is `waits on its author` and not yours. The paragraph also leaves out a member's `waits on its author to merge it` step.

## Notes

What I read:
- `intent.md`, `spec.md` and `decisions.md`.
- The diffs of `scripts/sdlc.py`, `scripts/trackers/github.py`, `scripts/land_record.py` and `scripts/pr_reading.py`.
- `_say_others()` and `OTHERS_LISTED`, `DIR_RE` and `RECORD_BRANCH_RE`.
- REFERENCE.md's new paragraph, and `build/round-1.gate.md`: the round-scope gate passed.

I ran no tests; reading the code and the spec was enough to settle each claim.

C1 and C2 describe real holes, but the spec chose them deliberately. If the person wants them closed, that is a spec amendment, not rework in this round. C3's history walk could be avoided by working the note out from the listing directly, since that part of `remote_proposals()` comes before its walk. It is small enough to carry as a nit.
