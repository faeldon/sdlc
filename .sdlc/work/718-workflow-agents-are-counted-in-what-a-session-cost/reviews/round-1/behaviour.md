VERDICT: PASS

## Notes

The change has no `checks.md`, so there were no acceptance checks to read.

I found nothing that stops this change. Two things I did not run:
- I did not run `branch-figures` against a live session that used a workflow. The real-transcript claim in the intent (41 launches, 277 agents) is unchecked.
- I did not run the full suite. The gate record `build/round-1.gate.md` is the suite's result for this round: PASS, `Scope: round`, exit 0.

The spec names no command beyond `sdlc.py branch-figures` and the `Close` commit's figures. The closest path I could run was the change's own tests.

## Evidence

I read `intent.md`, the gate record, and the diff to `scripts/metrics.py`, `docs/REFERENCE.md`, `plugins/factory/README.md` and `tests/test_metrics.py`.

I ran `pytest tests/test_metrics.py -n 2`, with 2 as my CPU share. All 302 tests passed in 3 seconds.

What the code does:
- **One helper:** `_agent_transcripts()` takes the place of the three copies of the sub-agent loop. It is used by `branch_figures()` and by both `read_events()` sites, for the person's session and for a factory agent's.
- **Existing agents:** it still finds `subagents/agent-*.jsonl` by the `.meta.json` `toolUseId`, as before.
- **Workflow agents:** it also finds `subagents/workflows/<runId>/agent-*.jsonl`. It takes the `runId` only from a `toolUseResult` whose `tool_result` block answers a `Workflow` tool call among the counted entries. A workflow launched outside those entries is therefore charged to nobody.
- **Run id shape:** `runId` must fully match `wf_[A-Za-z0-9-]+` before it becomes part of a path.
- **Resumed runs:** the runs are held in a set, so a run launched twice under one id is read once.
- **Unreadable input:** a missing folder, an unreadable `.meta.json` or a launch with no `runId` is skipped. It does not raise.
- **Purity:** `metrics.py` is still pure, with no subprocess and no import of `sdlc.py`.
- **Docs:** `_subagent()` now returns only the events, which both callers expect. The module docstring and the `branch_figures()` docstring are updated. The README note that this cost is missed is replaced. The REFERENCE note on side-by-side minutes is added.

The new tests cover the spike window, branch exclusion, a run launched twice, an id with the wrong shape, a missing folder, and a launch with no `runId`. They also cover the role name in `read_events()`. The diff adds no edits to existing expected figures.
