---
id: 322
slug: evidence-false-stops
tier: 2
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T03:54Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-18, 2026-12-08-19]
depends_on:
serves: [O3, O6]
origin: host
fixes: [2026-12-08-18, 2026-12-08-19]
---

# 322 — The evidence check stops no change for a command that did run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Twice on 2026-12-08 the evidence check (`plugins/factory/scripts/evidence.py`,
`evidence_problems()`) sent a change to `hand` over commands its agent had run, and each time
the change's mend and its paid fresh reask failed the same way. A change at `hand` can only be
shipped by hand, so each one cost a wasted fresh session and a landing the factory couldn't do.

**A `cd` home after a trip to a scratch folder (2026-12-08-18).** 313-host-skill-cases' round-3
behaviour reviewer set up a scratch host under `/tmp` and ran `factory.py` there
(`cd /tmp/behaviour313r3e…/host && uv run … factory.py cases 001`). Then, back in its worktree, it
ran `uv run --group dev pytest -q -n 4 tests/test_host_cases.py …`, `sdlc.py config` and
`grep -n -i "inconclusive" docs/REFERENCE.md` bare, three times each, and its session record
(`build/round-3.behaviour.evidence.md`) holds each with its exit. It cited them as
`cd <path-to-clone> && <command>`, the placeholder written in literally, as AGENTS.md asks for any
home path. 305's `cd`-home rule (`_home_cd()`) accepts that leading `cd` only while `_stayed()`
finds no call that moved elsewhere, and the scratch-folder calls count as moves, so all four
citations were "never ran". All five round-3 reviewers passed. In Claude Code a `cd` outside the
session's working directories doesn't carry to the next call: the shell goes back to where it
started, so the bare commands did run in the worktree. The bug's own words name the placeholder,
but the placeholder is already accepted: the move rule is what refused it.

**A classifier refusal read as a run with no exit (2026-12-08-19, from a host).** A builder's long
test command, sent in one response alongside other calls, came back from Claude Code's auto mode
as "The server-side auto mode classifier gave no verdict for Bash: another call in this response
was changed after auto mode reviewed it, or could not be confirmed unchanged". The record wrote
that run as `Exit: none (…)`, and the check judges a citation by its latest run, so a citation
whose latest run has no exit is a problem. The mend's rerun hit the same refusal, and so did the
reask's. Then the change went to `hand`, although the builder's report says its 58 tests passed.
The refusal is the harness's, about the call's company in its response, not the command's own
result.

## Outcome

- A citation led by `cd <dir> && `, where `<dir>` is the session's own checkout (its path, or the
  bare `<path-to-clone>`), counts as run when the session ran the rest of it from its own
  checkout, even after calls that went elsewhere, as long as the record shows that call ran at
  home. A `cd` into any other directory still has to have run, and a citation never borrows a run
  from the main checkout or another worktree.
- A run the harness refused before it ran (a classifier with no verdict, or a permission refusal
  that never started the command) counts as no run for judging, so the citation is judged by the
  latest run of that command that has an exit. With no such run it is still a problem, worded so
  the agent knows to run the command again on its own.
- The builder's and the behaviour reviewer's prompts tell the agent to run each command it will
  cite in a response of its own, never alongside other calls, so the classifier's refusal of
  parallel calls doesn't reach a cited command.
- 313's round-3 behaviour reply and a record of 2026-12-08-19's shape each read with no problem in
  a test, and a citation of a command that never ran, or ran only elsewhere, still fails.
- **Moves O3:** neither kind of false stop reaches a person or takes a paid reask.
- **Moves O6:** a stop on evidence means the evidence is missing, not that the harness got in
  the way.

## Affected

- **Area:** the factory's evidence check and the agents whose replies it judges
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_stayed()`, `_home_cd()`,
  `session_calls()`, `evidence_problems()`, and the refusals' words),
  `plugins/factory/agents/builder.md`, `plugins/factory/agents/reviewer-behaviour.md`, the
  factory README's evidence section, tests
- **Downstream:** every factory run's `verdicts`, its mend and reask, and the landing's checks of
  a resolver's reply; autopilot, which lands only what `verdicts` passes
- **Contracts:** the evidence rules in `evidence.py`'s docstring (a citation is judged by its
  latest run; no record, no judgement); `factory_records.py`'s copies pinned by tests;
  "Nothing about a project or a workspace" (test data stays neutral)

## Constraints

- No citation passes on a run the record doesn't hold, or on a run that did start and failed.
  Only a refusal from before the command started is left out of the count.
- A record is never rewritten: the latest run that has an exit is chosen when it is read, not by
  editing what was written.
- The fix doesn't depend on a host's paths. A `cd` elsewhere is judged from what the record
  shows, not from where this machine keeps its scratch folders.

## Open questions

- ~~Can `session_calls()` tell a classifier's no-verdict, or another refusal from before the
  command ran, from a run that started and never returned, from what the `stream-json` stream
  holds? Or does the check have to match the refusal's words?~~ Resolved: it matches the
  refusal's words, which the record already holds (spec R1).
- ~~Does the stream record the working directory each call ran in?~~ Resolved: no; each
  `## Run` starts at home and the harness's `Shell cwd was reset to` line brings a session back
  (spec R6).
- ~~Should a cited command whose only runs were refused before they started be a stop at all?~~
  Resolved: still a stop that spends the mend, worded to rerun it alone (spec R3).
