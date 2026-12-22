
**What changed in this draft**

- The two close fixes (the old R22 and R23), the nits line and the design text for them are gone. The docs requirement, R24 before, is now R22.
- This change no longer touches how close lands or drops a change, so `tests/test_pull_request.py` should now need no edit at all.

**Questions I resolved**

- **Does a release share close's record and lifecycle?** No. It gets its own record, `sdlc-release.json`, and its own `RELEASE_LIFECYCLE`. It reuses `proposal_state()` to read the pull request.
- **What is the branch called?** `sdlc-release`, always, rather than `release-X.Y.Z`. A version that changes while waiting then updates the same pull request.
- **What if another change lands while the release waits?**
  - If the version and notes are unchanged, the bump is remade on the new base without asking.
  - If they changed, it asks again.
  - If GitHub merges the release before that, the finishing run asks before tagging and adds the late change to the tag's notes.
- **Does publish wait for the tag?** It already refuses without one, so publishing is possible once the finishing run has tagged. I added one small relaxation, only for `land = "pr"` (R21): without it, a tag that stayed local could never be published once the base moved on.

**For you to decide**

1. **A policy change.** The one forced push, today only for a change's own branch, would also serve `sdlc-release`. `AGENTS.md` and its guard tests in `tests/test_skills.py` change with it. If you say no, a release can't be brought up to date after the base moves.
2. **Deleting the remote branch.** Your outcome says release removes its branch, so the finishing run deletes it from GitHub. Close leaves a change's branch there. If you'd rather match close, that step goes.
3. **When the tag is pushed.** I push it only when `git.push` names release, which is the default on GitHub. A repo with `push = []` gets a local tag, and publish sends it. Your outcome could also mean always pushing it, which would override that setting.
4. **When `prepare` runs.** It runs when the release is proposed, so a broken build stops it before anything is public. The built files then sit in the main checkout until the merge, and another build could overwrite them. Running it after the merge avoids that, but a failure there leaves a merged version with no tag.
5. **A `status` line you didn't ask for (R19).** Without it, `status` would keep recommending a release that is already proposed.

**Where I differ from the intent**

- The local base goes to the remote's tip, not only to the merged commit. The tag still names the merged commit.
- "Existing tests pass unchanged" holds for release, publish and close behaviour. The push guards in `tests/test_skills.py` change with the policy, and a few test registries gain rows.

**Nits**

- **Taken:** none.
- **Left:**
  - 2026-12-22-24 and 2026-12-22-25 go to 532, as you asked.
  - 2026-12-22-21 is cost S, but two existing close tests pin `pr-check`'s advice list and the repo settings it reads, and you asked for those tests to pass unchanged.
  - 2026-12-22-19 and 2026-12-22-22 are cost M and the same problem, so one could be retired into the other.
  - 2026-12-22-23 is cost M and about close's handoff in this repo, which this change doesn't touch.
