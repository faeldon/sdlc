VERDICT: PASS

The new test passes. A landing rerun after a failed commit now carries the changed-since-review paths and `unreviewed=<n>`. I ran only that one named test, plus a read of `_commit_failed`.

The end-to-end path is the test itself. It makes a hand edit after review and fails the commit with a hook, so the change is stamped `stage: shipped`. It then reruns `land`. The rerun's commit body has `Changed since its last review: README.md`, and `Sdlc-Landed` has `unreviewed=1`. A change already landed, its commit made, still reads nothing.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The Approach allows either design, and the change takes the second: it computes the paths at `shipped`, only while `_commit_failed()` is true. If a rebase had moved files, the paths would differ from the first attempt's. That cannot happen here, because the rebase comes after the commit.
- The gate's record for this round, `build/land-2.gate.md`, reads `GATE: PASS`. I did not rerun the gate.

## Evidence
$ cat .sdlc/work/277-landing-rerun-keeps-changed-since/build/land-2.gate.md
$ uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q
