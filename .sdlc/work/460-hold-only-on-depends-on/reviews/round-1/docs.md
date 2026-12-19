VERDICT: PASS

No doc this change made false is left uncorrected. I found no stale or missing doc line.

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:208-212: the edit left the paragraph unevenly wrapped. A line is much longer than its neighbours, after "A `depends_on:` id that names a dropped change…". {docs S low}
- NIT: plugins/factory/README.md:53-57: the same, one line overruns after "That answer approves the run the question names (the". {docs S low}
- Done well:
  - The README, the build skill and the `holding.py` docstrings all state the new rule the same way: only `depends_on` or an unreadable path holds, and a same-code overlap is shown and held only when typed.
  - The README's `runs/held.md` entry now says `SEEN:` covers every overlap, and that a release reads only a new `depends_on:` wait.
  - I found no other doc that describes the old same-code hold. `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't mention it.
- Read: the diff, `intent.md`, the four named docs, and the factory README, the build skill and `holding.py`. I ran only greps. The `autopilot.py` hold call at line 1528 passes through `got["hold"]` and needed no doc change.
