I resolved the one conflict in `AGENTS.md`. The conflict markers are gone. I ran no tests, because the file is documentation only. Only grep for leftover markers and the new wording, which is listed below.

**What I kept from each side:**
- **The change before it (HEAD):** the longer sentence about ship's marker. It says the marker holds ship's review rounds, which `findings --shipping` records and `preflight --fixes` and the question read (`review_rounds_of()`). It also keeps the clause about a deep diff keeping each path's content as an unreferenced blob that `git gc` prunes.
- **261:** the count. Its change adds the seed path as a seventh named write before a WAIT, so "outside the six above" now reads "outside the seven above". I did not take 261's shorter wording of the sentence, because it would have dropped the review-rounds text.

I didn't open the other four changes' diffs or specs. I read only the conflict hunk in `AGENTS.md`, and nothing else was touched.

I noticed nothing else to report.

## Evidence

$ grep -n 'outside the seven\|<<<<\|>>>>' AGENTS.md
