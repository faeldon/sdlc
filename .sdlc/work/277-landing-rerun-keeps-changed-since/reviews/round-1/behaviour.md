VERDICT: PASS

The rerun of `land` after a failed commit now keeps the "Changed since its last review" lines and `unreviewed=<n>`.

- **The change:** `_unreviewed_at_test()` in `landing.py` now reads the unreviewed paths at `stage: shipped` as well, but only when `_commit_failed()` is true. That is when `HEAD` has no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. A change that already landed, or one a person shipped and committed by hand, still reads nothing.
- **The end-to-end path:** the new test runs this path. The first `land` fails on a hook, which leaves the change at `stage: shipped`. `land-check` reports "changed since its last review: README.md". After the hook is removed, the rerun commits with the paths in its body and `landed` trailer `{by: person, unreviewed: 1}`. It then reads nothing for the landed change. The test passed.
- **Gate:** the gate record `build/round-1.gate.md` is `GATE: PASS` (Exit 0).

## Notes
- The intent is Tier 1 and has no `spec.md`, so I judged against its Outcome and Approach.
- The Approach allows either keeping the paths in a record or computing them at `shipped`. The change computes them at `shipped`, which the Approach permits.
- The change folder has no `checks.md`, so there were no acceptance checks to read.
- I did not run the whole suite; the gate record covers it.

## Evidence
$ cat .sdlc/work/277-landing-rerun-keeps-changed-since/build/round-1.gate.md
$ git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) -- plugins/factory/scripts/landing.py tests/test_land.py
$ grep -n "def _commit_failed" -A12 plugins/factory/scripts/landing.py
$ uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q
