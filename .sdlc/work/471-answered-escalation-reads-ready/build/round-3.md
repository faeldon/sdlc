I reworded the `read the escalation` sentence in `docs/REFERENCE.md` (lines 1027–1028) as the reviewer asked, and changed nothing else this round.

- KEPT docs/REFERENCE.md:1027–1028: the sentence now reads "…and, with no such reason, no decision line at all in its ledger and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`), `read the escalation` (…". The three conditions are one list again, and the action follows them directly.

I didn't rerun the suite. Instead I searched `tests` and `docs` for the old wording ("no such reason and no decision line") and found no matches, so nothing pins it.

- UNTESTABLE: none

## Evidence

```
$ ! git grep -n "no such reason and no decision line" -- tests docs
```
