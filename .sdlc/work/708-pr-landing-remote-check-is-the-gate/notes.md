# Notes

- [x] `landing._pr_red()` writes the member back to `live` (with `reproposes`) before it writes the → seed: 2026-12-30-34
  `Scope: pr` FAIL. A process killed between the two leaves a live change with no red record, and
  the next run gates its remainder and proposes it again unpatched. Its named checks then go red
  again and the train puts it back in line, so nothing lands red, but a round is spent. Writing the
  FAIL first would need the gate record to tolerate a FAIL on a change still marked `proposed`.
- [x] GitHub's rollup gives each check run its own `detailsUrl`, but `check_runs()` keeps only the → seed: 2026-12-30-35
  word, so the red attempt names `<pr url>/checks` for every failing check. Keeping the URL would
  let the patch round's builder open the failing job's log directly.
- [x] R7's `unknown` word on a merged pull request (head not the commit close pushed) is covered by → nit: 2026-12-30-36
  `pr_gate()`'s pure test alone; the train's merged-past test covers `FAILURE` and `missing`.
