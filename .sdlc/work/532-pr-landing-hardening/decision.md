DECISION: READY

**Why**
All five reviews of round 1 pass with no Critical or High finding, and the gate's second attempt is green. The test reviewer found a test or `checks.md` section for every requirement that needs one. The GitHub check left to the person can't be run offline, so it doesn't stand in for a test the repo could run.

**Open items**
None: no reviewer asked for a CHANGE.

**Decisions to confirm**
- SETTLED: D2: spec R4 sends prose unchanged when no keyword stands directly before a reference, and the Design's list of what may sit between them has no link text, so quoting `#12` and leaving the link target is what the spec asks; whether GitHub follows that target is not proved, and belongs to the throwaway-repo check below.

**What the person should see at the landing**
- SHOWN: `skills/setup/SKILL.md` has some existing wording shortened to stay within 150 lines — it is text every host's setup reads.
- SHOWN: `docs/REFERENCE.md` says a quoted reference "closes nothing" — only the GitHub check can prove that, and the sentence and the code both need changing if it fails.

**A check only the person runs**
- PERSON: in the same throwaway pull request body, also try "fixes [`#1`](the issue's URL)", the exact text `defused()` sends for D2's case, and check issue 1 stays open; the maintainer

**For the person at ship**
- Look first at `defused()` and its pattern in `scripts/trackers/github.py`, then `_landed_drop()` and the branch tip read at `verify` in `scripts/closing.py`. Both files are sensitive paths.
- The optional tracker method `defused(text)` and the `delete_branch` key of `proposal(None)` were approved in the spec (R18, Design).
- The `pr-check` line `merged branches deleted` was approved in spec R13, and setup's two mentions in R15.

- IMPACT: patch — landing through a pull request gets safer and its recovery paths work, with one more line of advice from `pr-check` and a mention in setup; nobody has to do anything differently.

- UNDONE: `defused()` quotes a reference that stands right after a closing keyword. A link whose text is words, "fixes [the crash](https://github.com/o/r/issues/12)", has the words between the two, so its URL is left as it is. Whether GitHub closes an issue by such a link can't be told offline: try it beside the quoted reference in the throwaway repo the spec's Verification names. → seed: Defuse a linked issue URL after a closing keyword if GitHub follows it
