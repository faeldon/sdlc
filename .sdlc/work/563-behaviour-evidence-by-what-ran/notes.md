# Notes

- [x] `evidence._wrong()` keeps a `role` parameter it no longer reads, now that its → nit: 2026-12-25-9
  `RUNS_THE_CHANGE` branch is gone (563): drop it with its one caller in `_judged()`.
- [x] `EVIDENCE_NOTE`, the header of every new evidence record, still says "A reply's → nit: 2026-12-25-10
  `## Evidence` cites commands; the script checks each against this record's last run of it",
  which is the builder's and the resolver's alone now; a behaviour record's header could say its
  record alone is judged.
