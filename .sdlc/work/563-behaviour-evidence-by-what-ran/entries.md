# 563-behaviour-evidence-by-what-ran — entries

## [2026-12-25-9] [nit] drop `_wrong()`'s unused `role` parameter and its caller in `_judged()`

Left undone by 563-behaviour-evidence-by-what-ran, filed as a nit when it landed: `evidence._wrong()` keeps a `role` parameter it no longer reads, now that its `RUNS_THE_CHANGE` branch is gone (563): drop it with its one caller in `_judged()`.
See .sdlc/work/563-behaviour-evidence-by-what-ran/notes.md in its commit.

Theme: refactor
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 563-behaviour-evidence-by-what-ran

## [2026-12-25-10] [nit] make `EVIDENCE_NOTE` say the citation check is the builder's and resolver's alone, and a behaviour record is judged alone

Left undone by 563-behaviour-evidence-by-what-ran, filed as a nit when it landed: `EVIDENCE_NOTE`, the header of every new evidence record, still says "A reply's `## Evidence` cites commands; the script checks each against this record's last run of it", which is the builder's and the resolver's alone now; a behaviour record's header could say its record alone is judged.
See .sdlc/work/563-behaviour-evidence-by-what-ran/notes.md in its commit.

Theme: docs
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 563-behaviour-evidence-by-what-ran
