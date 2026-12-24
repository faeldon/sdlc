- KEPT: test: C1: tests/test_release_pull_request.py:1104: add assertions so a teammate's commit that was on `sdlc-release` before the local release is never kept in `REF`, and the next proposal still refuses it
- KEPT: test: C2: tests/test_release_pull_request.py:1219: add a closed-release case where the remote tip is the record's `commit` and `pushed` is older, asserting `REF` is the tip and the next proposal goes on

## Notes
- **What I ran:** no tests. Every Bash call, even `git status` and `grep`, stopped after about 300s with "the machine's slots stayed short". I judged both changes by reading `spec.md`, the release code in `scripts/closing.py`, `tests/test_release_pull_request.py` from line 560 to the end, and the start of the gate record, which says `GATE: PASS`.
- **Not read:** I didn't read `intent.md`, `plan.md` or the diff. I also couldn't search the other test files for something that would already catch either mutation.
- **C1:** `_leave_proposal()` (`closing.py:4234`) is correct as written, so this is only a missing test. With `keep = left["sha"] or next(iter(ours), None)`, the ref would take their commit, and `_release_foreign()` would then accept it as release's own and let the next proposal overwrite it.
    - The R2 test (line 1104) checks neither `REF` nor the next proposal.
    - The R11 test (line 1290) pushes their commit only after the release.
    - Asserting `REF == left` is slightly stronger than `REF != tip`.
- **C2:** every closed-release test I read has `pushed` equal to `commit` or set to None, so `keep = next(iter(ours), None)` would pass them all.
    - The case to add stops just after `_push_change` while remaking the release, which the change's description calls correctly. The spec's edge-case title ("the last push never went") describes the other side, where the tip is `pushed`.
    - R9 needs the case you describe: under that mutation the ref keeps the older commit and the next proposal is refused.
- **To settle by running:** apply each mutation and run `tests/test_release_pull_request.py`. Both should pass now and fail once the new assertions are in.
