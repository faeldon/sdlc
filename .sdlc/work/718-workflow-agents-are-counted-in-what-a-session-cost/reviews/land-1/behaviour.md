VERDICT: PASS

No spec has a named end-to-end path beyond `sdlc.py branch-figures`, and checks.md doesn't exist for this Tier 1 change. The code matches the intent. I found no failures.

## Notes
- **checks.md:** none exists, so there are no acceptance checks to read.
- **`_agent_transcripts()`:** it matches a workflow's `runId` to a `Workflow` tool_use id in the counted entries. Only `wf_[A-Za-z0-9-]+` is accepted, and the `runId` set dedupes a run launched twice under one id. A missing folder or unreadable meta file is skipped, so measuring never refuses. This matches the Outcome.
- **`read_events()` and `branch_figures()`:** both call the helper. A workflow's agents are charged only when their launch is among the entries counted for that change or spike. The `.meta.json` rule for ordinary sub-agents is unchanged.
- **Docs:** the REFERENCE.md and factory README edits match the intent. I'd note two cosmetic points, neither a CHANGE. REFERENCE.md has two over-long lines, and the module docstring's `read_events` wording is slightly redundant.
- **Not run:** the live-transcript figure for a spike that used a workflow, because it needs the 41 real workflow folders. The unit tests cover that shape.

## Evidence
- The landing gate record `build/land-1.gate.md` says `GATE: PASS` (`./check.sh --remote`, exit 0). I did not run the full gate again.
- `pytest tests/test_metrics.py -n 2` gave 302 passed. The workflow-specific tests (`-k workflow`) gave 3 passed.
- `sdlc.py branch-figures 718-workflow-agents-are-counted-in-what-a-session-cost --since 2026-12-30T00:00Z` printed valid JSON. It showed 6 sessions, 23 elapsed minutes, 0 agent minutes, and non-null token figures, with `why: null`. I read the diff of `scripts/metrics.py`, the docs and the tests. It shows `_subagent()` now returns its events list, and its callers are updated.
