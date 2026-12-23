- KEPT: code: C1: scripts/pull_review.py:233: the `stale` entries keep whole doc lines from the pull request's tree, and those lines reach the JSON and the docs reviewer's prompt
- KEPT: code: C2: scripts/pull_review.py:89: `_PLACE_RE` misses `path:N-M`, so the finding drops into the body, and `` `path`:N `` also leaves a stray backtick in the posted text
- KEPT: code: C3: scripts/pull_review.py:367 and 390: the refusals for a stray line and an unknown heading don't say what the draft accepts or where the line goes
- KEPT: security: C4: scripts/pull_review.py:509: `_moved()` checks neither a changed base nor newly enabled auto-merge, so an approval can cover a diff or a merge the question never showed
- KEPT: test: C5: scripts/pull_review.py:357: draft refusals don't say how to mend the draft, two of them have no test, and the draft reader is tested with few shapes
- KEPT: test: C6: tests/test_pull_review.py: no test covers the SSH, `ssh://` or HTTPS remote forms that `_remote_of()` must match
- KEPT: test: C7: tests/test_pull_review.py: the spec's draft pull request case has no test, and nothing asserts `is_draft`
- KEPT: docs: C8: docs/CONTRIBUTING.md:448: the tracker methods for `review-pr` leave out `upstream_unavailable()` and `login()`, which `pull_review.py` calls and `REVIEW_NEEDS` doesn't check

## Notes

**What I ran**
- `uv run --group dev pytest -q -n 2 tests/test_pull_review.py`: 83 passed.
- I read `build/round-1.gate.md`: PASS, `./check.sh --round`, `Scope: round`. I didn't run the gate.
- The rest I checked by reading the code and by grepping it, the tests and past findings. I didn't reproduce C2 or C4 by running them.

**For the builder**
- **C3 and C5 overlap** on the refusal wording. One edit to `_read_draft` answers both; C5 adds the missing tests and draft shapes.
- **C1:** `_gather` writes `out` to `gathered.json` too, so removing `text` there clears both places.
- **C2:** the skill asks for `<path>:<line>`, and R11 is met for that shape. I kept it because past `Evidence:` lines often cite ranges, which a session may copy into `Where:`.
- **C4:** this goes beyond R19's three checks. It adds refusals and contradicts none of them.

**Unsure**
- **C6:** reading the regex, the three standard URL forms should match, so the gap is only in the tests. A remote using an SSH host alias (`git@github-work:o/r.git`) would be refused. Running `review-pr` in such a checkout would confirm it. That is outside this change's list.
