DECISION: READY

**Why:** `_agent_transcripts()` takes the place of the three sub-agent loops. It counts a workflow's agents in `branch_figures()` and in both `read_events()` paths. The code reviewer, docs reviewer and behaviour check all gave PASS, and the gate record is PASS. The builder broke each guard (runs collected, once-only read, id shape, window, both callers) and each test went red. The reviewers found no Critical, High or Medium finding, and none of them found a departure from the intent.

**Open items**
- None. The only findings are two style NITs, on the wrapping of docs/REFERENCE.md at 3549 and 3783, and one low-value test-fixture NIT. All three are optional, and the reviewers did not carry them to `notes.md`.

**Decisions to confirm**
- There is no `decisions.md` ledger, so nothing is open.

**What the person should see at the landing**
- SHOWN: Figures for work that used a workflow rise from now on, covering `Sdlc-Spike` seed keys, `Sdlc-Role` and the retrospective's token figures — closed changes keep the figures they were closed with.
- SHOWN: `seed_agent=` minutes sum each agent's own span, so agents that ran side by side add up to more than the clock time — `docs/REFERENCE.md` now says so.
- SHOWN: The behaviour reviewer did not run `branch-figures` on a live session that used a workflow. The builder's own read-only run over this repo's real transcripts found 39 runs and all 277 workflow agents. The other 2 of the 41 run folders hold only a `journal.jsonl` and no agents.

**For the person at ship**
- Look first at `scripts/metrics.py`: `_agent_transcripts()`, `WORKFLOW_RUN_RE` (matched with `fullmatch`, because the id becomes part of a path) and `_subagent()`, which now returns only its events.
- `Sdlc-Role` may carry one more role name, `workflow-subagent`. The intent lists this under *Contracts*, so it is already approved there. The event list and trailer format keep their meaning.

- IMPACT: patch — someone holding the previous release gets more accurate cost figures for spikes and changes that used a workflow. No key, command or trailer field changed.

There is no `notes.md`, so there are no unticked items to give a disposition. No irreversible paths were named, so there is nothing to recover.
