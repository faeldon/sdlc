DECISION: ESCALATE

**Why**

The build is sound: round 2 is PASS from all four reviewers, the round gate is green, and the five changes kept from round 1 are fixed. The only thing holding it is D1 to D3, which concern the host-facing `[cases]` contract and read-only policy. The spec-writer left all three for you, and an approver may not settle or confirm them.

**Open items**

None. No CHANGE is unresolved. The remaining nits are marked `minor` in `findings.md`, and there is no `notes.md`.

**Decisions to confirm**

- ESCALATED: D1: This is how hosts learn that a published contract now requires `{checkout}`, which is yours to decide. `[cases]` came in 313, which closed after Release 1.13.0, so no tagged release has the old form and a release-note line looks enough. This repo's config sets no `release.changelog`, so check that the line actually gets into the release notes.
- ESCALATED: D2: This sets what a host's runner can rely on in the published `[cases]` contract: a bare tree with only what is on `PATH`. The alternative, running `worktree_setup` there, would add a second unprompted host command, which is a policy and cost call. The build documents the bare tree in `docs/REFERENCE.md`, and a runner that fails there reads as unread, not as an empty scope.
- ESCALATED: D3: This is policy: whether `preflight` stays read-only while it makes and removes a temp folder outside the repo. The build and the tests show nothing written to a checkout, an index or the worktree list, but only you can say that counts as read-only.

**For the person at ship**

- **Where to look first:** `_base_tree()`, `_host_scope()` and `_kill_group()` in `scripts/sdlc.py`.
- **Approved contract change:** both `[cases]` commands must now name `{checkout}` and run from the base tree. The spec's *Contracts touched* names this, and it is built that way. A host already running unreleased code with `[cases]` set will see an unread scope or a skipped run until it edits its config.
- **Tip, not merge base:** the intent's Outcome says "merge base", but the spec uses the base branch's tip (R7), and the build follows the spec.
- **Not verified:**
  - The real Windows `taskkill` branch has only a faked test.
  - The paid `run-cases` check against a real `claude plugin eval` runner, listed in the spec's Verification, is still yours to run.

**Release impact**

- IMPACT: patch — `[cases]` isn't in any tagged release yet (313 closed after 1.13.0), so someone on 1.13.0 has nothing to change; this hardens that unreleased feature, and 313 carries the new capability.
