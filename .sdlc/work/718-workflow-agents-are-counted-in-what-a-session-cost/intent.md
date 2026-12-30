---
id: 718
slug: workflow-agents-are-counted-in-what-a-session-cost
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:49Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-41
depends_on:
serves: [O5]  # inferred: O5 (Light footprint), judged by what a change or a spike cost
origin: self  # proposed from 2026-12-30-41
---

# 718 — What a session cost includes the agents its workflows started

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A spike that uses Claude Code's `Workflow` tool looks far cheaper than it was. `sdlc.py
branch-figures` adds up the session and the agents it started, but only those filed in
`<session>/subagents/`, matched by the `toolUseId` in each one's `.meta.json`. A workflow's agents
are filed one level down, in `<session>/subagents/workflows/wf_<id>/`, with no `toolUseId`, so none
is counted. Most of a workflow's tokens are its agents', and the plugin offers workflows for a spike
(698), so the figure is most wrong where it matters most.

A change's own sessions have the same gap: `read_events()` finds agents the same way, so a change
built by hand with a workflow closes with too few tokens on its `Close` commit, for good.

The link exists. The session records each launch as a result holding the run's id (`runId`), tied to
the `Workflow` call that made it. In this repo's transcripts on 2026-12-30, each of the 41 workflow
folders traces to exactly one such call, and none of their 277 agents has a `toolUseId`.

- **Moves O5:** the cost of a spike or a hand-built change that used a workflow includes its agents.

## Outcome

- `sdlc.py branch-figures` counts the tokens and time of every agent a workflow started, when the
  call that launched it is on the spike's branch and in its window.
- A change's `Close` commit counts them too, each under its own agent type (`workflow-subagent`
  unless the workflow named another).
- A workflow launched for something else is charged to no spike or change.
- Every figure for a session with no workflow is what it is today.

## Adds or removes

It adds one way to find an agent's transcript, in one helper that takes the place of three copies of
the same loop. No new command, key or trailer field. It removes the README's note that this cost is
missed.

## Affected

- **Area:** what a change or a spike cost.
- **Files & components:** `scripts/metrics.py` (`branch_figures()`, `read_events()`, `_run()`,
  `_subagent()`, the module docstring), `plugins/factory/README.md`, `docs/REFERENCE.md`,
  `tests/test_metrics.py`.
- **Downstream:** `Sdlc-Spike`'s seed keys, `Sdlc-Role` and the retrospective's token figures rise
  for work that used a workflow. Changes already closed keep the figures they were closed with.
- **Contracts:** the event list and trailer format keep their meaning; `Sdlc-Role` may carry one more
  role name.

## Constraints

- Measuring never refuses: a missing folder, an unreadable file or a launch with no `runId` is left
  out, and the rest is counted.
- `runId` comes from a transcript and becomes part of a path, so only one shaped `wf_` and then
  letters, digits and hyphens is used.
- `metrics.py` stays pure: no subprocess, no import of `sdlc.py`.

## Open questions

## Approach

**One helper** in `scripts/metrics.py` gives the transcripts of the agents a set of entries started.
From the session's folder and its counted entries it returns, each once:

- each `subagents/agent-*.jsonl` whose `.meta.json` names a tool call in those entries, as now;
- each `subagents/workflows/<runId>/agent-*.jsonl` whose `runId` is in the result
  (`toolUseResult.runId`) of a `Workflow` call in those entries.

A run resumed under the same id is launched twice into one folder, so each folder is read once.

**The three places that look for sub-agents use it**: `branch_figures()`, and `read_events()` for the
person's session and for a factory agent's. The rule for which entries count doesn't change, so an
agent follows the call that started it. That is what keeps a supervisor's other work out: run over
this repo's sessions, today's rule charges none of the 41 launches to any change closed since
2026-12-10.

**An agent's minutes** are its first entry to its last, summed, as for any sub-agent. Agents that ran
side by side therefore add up to more than the clock time, which `docs/REFERENCE.md` says beside the
spike's figures.

**Docs.** The factory README's last sentence on spikes (*Its recorded cost misses a workflow's agents
for now…*) is replaced by one saying they are counted. `branch_figures()`'s docstring and the
module's say where both kinds are found.

**Tests**, in `tests/test_metrics.py`, on transcripts in the shape Claude Code writes:

- a spike's workflow agents are counted, in tokens and minutes; a workflow launched before the
  window or on another branch isn't;
- a run launched twice under one id is counted once;
- a change's `read_events()` gives its workflow agents under their own type, and leaves out one
  launched outside the change's entries;
- a launch with no `runId`, a `runId` that isn't the expected shape, and a missing folder each leave
  the other figures as they were;
- the existing expected figures stay unedited.
