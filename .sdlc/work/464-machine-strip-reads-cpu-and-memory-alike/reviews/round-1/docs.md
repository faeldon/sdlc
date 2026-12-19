VERDICT: PASS

- NIT: docs/REFERENCE.md:1273: the edit joined "Gate queue is one line per waiting step…" onto the end of the Machine strip paragraph, so the line is very long. Put it back on a line of its own. {docs S low}
- NIT: docs/FEATURES.md:173: the `Machine strip` entry still says "the CPU load". It now shows CPU and memory as two ratios and one bar. FEATURES.md isn't in the docs list I was given, so this is a hint only. {docs S low}

## Notes
- Done well: REFERENCE.md and `plugins/factory/README.md` both describe the new strip. That covers the `cpu 1.2× · mem 1.1×` heading, the stale format, the single bar, the `status` Machine line and the new `mem_*` reading fields. I compared the `status` line in REFERENCE.md with the `scripts/sdlc.py` diff, and the format matches.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus the diffs of REFERENCE.md, the factory README and `sdlc.py`. I also read the change's intent. I searched the four named docs for the old `cpu <load>/<cores>`, `mem ok` and `mem pressure` wording and found none.
- I did not read `plugins/factory/MACHINE.md`, which the diff also changes. I did not compare the board's markup or tooltips with the docs.
