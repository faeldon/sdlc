VERDICT: PASS

## Notes

All the changes kept from round 1 are made:

- **Stale doc lines:** each entry has its text removed before the JSON and `gathered.json` are written, and the test fails if the doc line's words show up in either.
- **`Where:` shapes:** ranges and backticks are read, and the test cases include lists of lines and two places in one `Where:`.
- **Draft refusals:** each one now says how to mend the draft. The unclosed-block and repeated-section cases are tested.
- **Before the post:** `_moved()` refuses a changed base, or auto-merge turned on since the reading, and both have test cases.
- **Tests:** the remote URL forms and the draft pull request are now covered.
- **Tracker methods:** `docs/CONTRIBUTING.md` names all five, and `REVIEW_NEEDS` checks for them.

One nit from round 1 is still true; the base-branch one is fixed.

- NIT: skills/review-pr/SKILL.md:51: when `posted` isn't null the skill says to stop but not to run `review-pr --clear <n>`, so the workspace stays in the git common dir {docs S low}
- NIT: scripts/pull_review.py:90: `_WHERE_RE` reads `**Where:**` but not `**Where**:`, though the reviewer lines accept that bold form; such a finding goes into the body with the raw `**Where**:` line instead of onto its line {robustness S low}

**Done well:** the rework refuses a moved base under every verdict, and it still lets a post through when auto-merge was turned off after the reading, with a test for each direction.

**What I ran:** I read the diff, `scripts/pull_review.py`, `tests/test_pull_review.py`, the spec, the decisions, `build/round-2.md` and the gate record (PASS, `./check.sh --round`). I used only `git status`, `git diff` and file reads, and ran no tests. The `**Where**:` nit comes from reading the pattern.
