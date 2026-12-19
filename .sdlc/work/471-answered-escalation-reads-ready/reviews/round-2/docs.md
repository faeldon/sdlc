VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1028: The inserted line makes the sentence read wrongly. It now says "with no such reason and no decision line at all in its ledger, and not every `D<n>` … answered, `read the escalation`", so the new clause hangs off the end of a list and the action is cut off from its condition. The wording also needs the exception to be a single condition: `read the escalation` doesn't show if every `D<n>` the `- ESCALATED: D<n>:` reasons name is answered. Edit: rewrite lines 1027–1028 as "…and, with no such reason, no decision line at all in its ledger and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`), `read the escalation` (…". Line 1028 is correct as it stands in meaning, but the first three words need the "and" folded in as above.
- CHANGE: [context] plugins/factory/README.md:864-865: The new text runs past the width of the surrounding wrapped lines. The line is about 115 characters, where the other lines in the paragraph are about 100. Edit: rewrap it. This is minor, but the README is wrapped consistently. If you decide the width doesn't matter, treat this as a NIT only.

Both of last round's kept changes on the Findings text (REFERENCE.md:2444 and README.md:861) were made and read correctly. The first kept change (`read the escalation`, line 1028) was made in substance, but the edit landed as a separate clause that doesn't parse, so it is raised above.

## Notes
- NIT: docs/REFERENCE.md:1028: the `refs` field read by `needs_of()` could be named once in REFERENCE.md, but it's internal. {docs S low}
- Done well: the `- FINDING: none.` exception is placed exactly where a reader meets the filing rule, in both REFERENCE.md and the factory README, with the same wording in each.
- Read: the diff for docs/REFERENCE.md and plugins/factory/README.md, plus REFERENCE.md lines 1018–1035. I ran no commands beyond `git status` and `git diff`. I did not re-read the code that implements the "answered" check, so the "settled, superseded or missing doesn't count" detail rests on the earlier round's reading.
