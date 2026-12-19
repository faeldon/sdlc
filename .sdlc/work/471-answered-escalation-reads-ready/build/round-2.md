I added the three documentation edits the reviewers kept in round 1, and the full gate still passes (7241 passed, 69 skipped). No code changed this round, and the work is still uncommitted.

- KEPT docs/REFERENCE.md:1028: after "no decision line at all in its ledger" I added "and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`)". The page now matches what `needs_of()` does: a settled, superseded or missing line still counts as unanswered.
- KEPT docs/REFERENCE.md:2444: after "files each once by its text" in the Findings bullet I added "(a `- FINDING: none.` line, or an empty one, says there is none and files nothing)".
- KEPT plugins/factory/README.md:861: I added the same note to the factory's own description of findings: a finding whose text is only `none` (any case, any punctuation) or nothing says there is none and files nothing.

About 50 test files read these docs, so I ran the full gate instead of choosing a few. `plan.md` and `notes.md` are unchanged.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 471
```
