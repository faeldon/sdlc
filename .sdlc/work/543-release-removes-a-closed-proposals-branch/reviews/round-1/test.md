VERDICT: CHANGES

- CHANGE: tests/test_release_pull_request.py: nothing fails if the ref kept after a local release points at a teammate's commit (R11, "never deleted or overwritten"). With `keep = left["sha"] or next(iter(ours), None)` in `_leave_proposal()`, every new test still passes by my reading. `test_a_commit_somebody_pushed_is_never_deleted` checks neither `REF` nor the next proposal, and `test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal` pushes theirs only after the release. The next proposal would then take their commit for release's own and overwrite it. Extend the first test (at least the `before` case): after the release, assert `_git(root, "rev-parse", REF) != tip`, call `_back_to_pr(root)`, assert the next proposal is refused with "never overwrites", and assert `_branch(remote) == tip`.
- CHANGE: tests/test_release_pull_request.py: the spec's edge case "The branch was remade and the last push never went", where `pushed` and `commit` differ, has no test for what is kept. In every new case they are equal or `pushed` is None, so `keep = next(iter(ours), None)`, ignoring the remote's tip, passes. Add a case: propose, land another change, propose again stopped just after `_push_change` (so the tip is `commit` and `pushed` is the older one), close the pull request, set `local` and release with no key. Assert `REF` is the remote's tip and that the next proposal goes on (R9).

## Notes

**Coverage.** R1–R13, R15 and R16 each have a test that reads as failing without the change, apart from the two gaps above. R14 is covered by `checks.md` and the existing line-cap test.

- R2 covers a push before `--check`, after it, and between the last read and the lease.
- R5 runs every printed command.
- R15 covers all four failure points.
- R16's `shown` and `untracked` cases would catch an over-eager removal. The `ignored` case also holds through `_untracked()` leaving ignored files out.

**checks.md, *The docs name the deletion*.** I did not run it. By reading the diff, I expect it to pass now and to fail without the change. It joins lines and squeezes spaces before it greps, so a rewrap won't break it, and it only reads files.

**Gate record** (`build/round-1.gate.md`, `./check.sh --round`, `Scope: round`):

- Attempt 1 failed: `1 failed, 7866 passed, 108 skipped in 824.22s (0:13:44)`. The failure was `tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`.
- Attempt 2 is `Verdict: PASS`, `Exit: 0`. Its recorded tail does not include a pytest count.

I ran no tests. No finding rests on a run; both rest on reading the code and tests, and I did not try either mutation.

- NIT: scripts/closing.py:4236: when the branch can't be read and `pushed` differs from `commit`, the kept ref takes `pushed`, though the remote may hold `commit`; the next proposal would then stop on release's own commit {robustness S low}
