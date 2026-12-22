DECISION: ESCALATE

**Why**
All five round 2 reviews pass, and no Critical or High finding is open. But three open reviewer nits each describe a later release run being stopped, and none of them is in `notes.md`, so you should choose what happens to each before this lands. All three fixes are small, and none means the spec or the approach is wrong.

**Open items**
None: no CHANGE from any reviewer is unresolved.

**Decisions to confirm**
None: `decisions.md` has no unticked blocking line and no open default.

**Reasons for escalating**
- ESCALATED: look: `scripts/closing.py: _release_unready()`, F20 (security, round 2) — a `version_files` or `changelog` path written as `./pkg.json` is refused as "isn't committed" although it is committed. `git ls-tree` prints it without `./`, and the configured path isn't normalised. The advice given can't clear it, and this finding isn't in `notes.md`.
  - RISK: low: a host that writes its paths that way can't release through a pull request until it rewrites them; it fails safe, and a local release is unaffected.
- ESCALATED: look: `scripts/closing.py: _release_landed()`, F3 (code; raised round 1, again in round 2) — if you decide a squashed or merge-committed result is not the release (you revert it, say), every later run stays refused. The message offers only the tag route, and this finding isn't in `notes.md`.
  - RISK: medium: releasing is blocked in that repo until someone finds and removes `sdlc-release.json` by hand.
- ESCALATED: look: `scripts/closing.py: _make_release()`, F19 (code, round 2) — if `after_bump` creates and stages a new file and then it, `prepare` or the commit fails, the file is left untracked. A rerun whose `after_bump` stages it again is refused until it is committed, ignored or removed. `findings.md` records it for filing as a nit, but it isn't in `notes.md`.
  - RISK: low: one manual cleanup after a failed release, and the refusal names the file and what to do.

**What you should see at the landing**
- SHOWN: `sdlc.py unreleased` gains an `in_flight` field while a release waits — the plan added it beyond the spec, because a merged release otherwise reads as a tag to make by hand.
- SHOWN: through a pull request, the release commit is made with `commit-tree` — a host's `pre-commit` and `commit-msg` hooks and `commit.gpgsign` don't apply to it (F7), which matters if a host scans for secrets there.

**For you at ship**
- **Look first at:**
  - `scripts/closing.py`, from `_release_pr()` down: `_release_landed()`, `_finish_release()`, `_drop_release_branch()` and the widened `_push_change()`. It is a `[review] sensitive` path.
  - The push guards in `tests/test_skills.py`.
- **Invariant change, as the approved spec's *Contracts touched* names it:**
  - `_push_change()` gains release as a second caller and now accepts `sdlc-release`, including deleting it under a lease.
  - `_push()` gains the finishing run's tag push.
- **Your GitHub check:** the builder's scratch-repo step (rebase merge, then squash) doesn't stand in for a repo test. The fake `gh` tests cover both paths, and only real GitHub shows its squash subject and branch protection.
- **Gate:** the round 2 record is green at `--round` scope.

- IMPACT: minor — a repo with `[git] land = "pr"` can now release through a pull request; `local` behaves as before.

- UNDONE: A release whose pull request was closed, then made locally with the key back at `local`, leaves `sdlc-release` on the remote. A later release through a pull request refuses it and names the command that removes it; release could delete it itself, with the lease. → seed: Release deletes the sdlc-release branch a closed pull request left behind
