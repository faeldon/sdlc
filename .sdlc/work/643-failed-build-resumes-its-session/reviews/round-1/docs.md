VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1286: the new paragraph says "reported, never retried" and then names the build exception, which is correct. The `cmd_agent()` docstring words it the same way. {docs S low}
- Done well:
  - The diff updates the factory README in the two places that count: a prose paragraph on what a failed session does, and the `runs/` file listing.
  - It also updates the `cmd_agent()` docstring.
  - The README states the once-a-round limit, the vouching, and that the resume keeps its model and effort.
- Not checked: whether any doc outside the factory README names the "reported, never retried" rule. A grep found no mention of `runs/builder.sessions` or `failed-builds` in README.md, AGENTS.md, CONTRIBUTING.md or REFERENCE.md beyond the plan-gap line at REFERENCE.md:1021, which this diff doesn't make false.
- Read: the AGENTS.md rules on the factory, the intent, the full diff, and the factory README hunks. I didn't read the whole of REFERENCE.md and CONTRIBUTING.md. I searched them for `resume`, `RESUMES` and `builder.sessions`, and found nothing the diff makes false.
