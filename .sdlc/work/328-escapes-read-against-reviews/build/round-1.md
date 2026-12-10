I've done the reading. The main finding is that most of the 0.39 escape rate comes from how the rate is counted, not from the window's own changes getting worse. The full table and the three answers are in `notes.md`, and four recurring kinds of failure are now bullets in `.sdlc/REVIEW.md`. Nothing is committed.

**How it was done.** I ran the retrospective's own bug reader on a scratch clone outside the repo, checked out just before the 2026-12-07 retrospective commit. It reproduced that retrospective's figures exactly: 20 escapes over 51 changes, 16 of them factory, 9 untraced. I then read each introducing change's review files from its own commit. Nothing in this repo was written by it, and the clone is deleted. As a Tier 1 change touching two files, it has no `plan.md`.

**What the rate is made of:**
- **Old changes:** only 7 of the 20 escapes came from changes closed in the window. The other 13 came from changes closed before it, some as early as 2026-10-25.
- **One filing day:** 19 of the 20 were filed on 2026-12-04, and 9 came from use in a host repo.

**The three questions:**
1. **Did a review see them and let them through?** 8 of 18 (the other 2 were shipped by hand before review findings were kept).
   - 2 were named outright. One was a code-review nit, raised twice, that predicted the exact stop, and it was answered "minor". The other was a builder default the person confirmed at the landing.
   - 6 had a related finding nearby.
   - None was dropped by the arbiter.
   - The retrospective's "7 and 5 findings on the escaped bugs' paths" for 216 and 244 were matched by file. Read for what they say, they name only 1 of those two changes' 6 escapes.
2. **Were the changes with escapes asked fewer questions?** No, they were asked more: 1.28 vs 0.61 per change at Tier 2 (n 18 / 82), and 1.33 vs 0.23 in the window (n 3 / 48). Changes with escapes are the large ones, and those are asked more anyway.
3. **Do escapes cluster by version, with age set aside?** No.
   - Counting each change's escapes against itself, the factory's rate went from about 0.10–0.13 to 0.14, not from 0.12 to 0.31.
   - Plugin 1.10 / 1.11 / 1.12 came out at 0.06 / 0.15 / 0.14 (n 36 / 26 / 51).
   - Plugin 1.12 and the newer Claude Code moved together, so their effects can't be separated.
   - Within each version, the escapes come from one or two changes on one subject: the evidence check, or autopilot.

**The cause, as far as this goes.** Code that reads what an agent writes was built for the one shape its spec imagined. Evidence citations, the approver's RECOVER and ESCALATED lines, and spec drafts all fit this, and it accounts for 9 of the 20 escapes.

**Added to `.sdlc/REVIEW.md`,** under *The ways this repo's code fails*:
- A reader of what an agent writes, built for one shape (9 escapes).
- A state left behind when a run ends off its main path, which no step clears (3, plus 2 untraced).
- A commit that stages what the change didn't write (2).
- Two versions of the plugin's code in one run (2).

Kinds seen only once are listed in the notes and were not added. `guide/review.md` is unchanged.

**Recommendations, left as unticked items in `notes.md` for the landing to file as seeds:**
- The retrospective should report the escape rate by the window the introducing change closed in.
- It should count a finding against an escape only when the finding names the bug, not when it shares a file.
- A nit that says the run will stop on it should not be answered "minor".
- Reviewers should ask for tests built from real agent replies.
- A builder default that declines to tell agents about a new refusal should be asked before the build goes on.
- This reading is no case for restoring questions as such.

**Checks added (`checks.md`):** one greps `.sdlc/REVIEW.md` for the four bullet titles; one confirms `guide/review.md` is unchanged. I ran both blocks and both pass. The doc tests also pass: `tests/test_defaults.py` and `tests/test_nothing_local.py`, 137 passed.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**A commit that stages what the change didn't write.**" && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**Two versions of the plugin's code in one run.**"
$ git diff --quiet HEAD -- guide/review.md
$ uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
