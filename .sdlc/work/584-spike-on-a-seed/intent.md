---
id: 584
slug: spike-on-a-seed
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T01:48Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-10
depends_on:
serves: [O3]
origin: self
---

# 584 — A spike on a seed, run just before its spec

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Some open questions about a seed can only be settled by trying: whether something is possible at
all, which of two approaches holds up, how a Claude Code built-in behaves in a headless session.
Nothing in the factory tries anything before a spec. Grilling (`skills/idea/grill.md`) sends
Explore agents for facts and files what nobody could settle under "Still open" as a
recommendation. The spec-writer only reads code. So a question that needs an experiment reaches
the spec as a guess, and comes back to the person as an open question or a decision mid-build.

`stage: spike` exists (`guide/process.md`, "trying something to throw away", its cost kept apart as
`Sdlc-Spike`), but only on an open change, set and left by hand, and no `Sdlc-Spike` trailer is in
history yet. In practice spikes happen in the supervisor's session, unrecorded: on 2026-12-26 the
supervisor read the evidence code, eight builder transcripts and Claude Code's docs to settle
whether builders should run with ultracode on. Its findings lived only in that conversation until
they were filed as this seed's notes, and that work filled the context the supervisor needs to track
its changes.

A spike's questions suit ultracode's multi-agent workflows: approaches judged side by side,
research from several angles, claims checked adversarially. The builder is the wrong home for
them. Its evidence check reads each cited command from the builder's own session, its checks hold
the machine's slots, and its worktree has one writer. And across the 8 builder sessions in the open
worktrees on 2026-12-26, builders made no Agent calls at all.

## Outcome

- A person can run a spike on an open seed: an interactive session of its own, which they may start
  with ultracode on, briefed from the seed's entry and design notes and the question to settle,
  working in a throwaway worktree off the base branch.
- It ends by appending a `From a spike` section to the seed's design notes
  (`.sdlc/reports/notes/<id>.md`): the question, what was tried, what it showed, and what was
  thrown away. It then removes its worktree and branch, so nothing of it is left in the repo.
- When the seed is later built, `seed`'s notes carry that section, so the spec-writer reads the
  result with no change to the spec-writer.
- The spike's cost is recorded and reaches the change that builds the seed, so its `Close` commit
  reports it as `Sdlc-Spike`, apart from rework.
- The spike's worktree is never read as a change: `status`, the board, `sweep` and `change_dirs()`
  don't list it.
- **Moves O3:** a spec drafted after a spike raises fewer open questions and decisions than one
  without, which the retrospective can compare once changes carry `Sdlc-Spike`.

## Adds or removes

It adds a skill and the mechanics behind it (making and removing the throwaway worktree, writing
the brief, appending the notes, recording the cost). The work itself is Claude Code's built-ins:
the session, ultracode's workflows and its agents. The skill doesn't redo them. Briefing a session
by hand ("start one with ultracode and explore") wouldn't do the job. The findings have to land in
the notes in the shape the spec-writer and grilling read. The worktree has to be cleaned up and kept
out of every reader of change worktrees. And the cost has to reach the change, or the measure can't
be taken. Removing anything underneath wouldn't do it either: `stage: spike` needs an open change,
which a seed isn't yet. This change keeps `stage: spike` as the by-hand path for a change already
open.

## Affected

- **Area:** the factory plugin (`plugins/factory/`), with core's notes and its stage model as
  readers.
- **Files & components:** a new skill under `plugins/factory/skills/`, a `factory.py` subcommand for
  the worktree, brief, notes and record, the factory README, `docs/FEATURES.md` and
  `docs/PROCESS.md` (pinned by `tests/test_feature_map.py`), `tests/test_skills.py`'s lists of
  skills that write, and `guide/process.md`'s paragraph on `stage: spike`.
- **Downstream:** the spec-writer and `/sdlc:spec` read the notes it appends. `status`, the board and
  `sweep` must not read its worktree as a change. The retrospective reads `Sdlc-Spike`.
- **Contracts:**
  - every writing skill has one WAIT, asked in a dialog with its preview (`tests/test_skills.py`);
  - `.claude/worktrees/` is one worktree per change, which `change_dirs()` and `_change_trees()`
    read;
  - writes before a WAIT;
  - the `Sdlc-*` trailer contract in `scripts/metrics.py`, extended, never redefined;
  - the `[machine] slots` budget;
  - nothing in the repo names a host.

## Constraints

- Ultracode is the person's opt-in, and the skill never turns it on: a `-p` prompt's "ultracode"
  keyword doesn't count (Claude Code's docs), so the session is interactive and started by the
  person.
- The spike commits nothing and pushes nothing. Its worktree and branch are removed when it ends,
  including when it ends early, and a rerun finishes a cleanup that stopped part way.
- The supervisor never runs a spike in its own session.
- Any check the spike runs holds a `[machine]` slot, as a gate does.
- A seed's design notes are only appended to, under the spike's own heading, never rewritten: the
  lines above say whose word each part is.

## Open questions

- ~~Which plugin holds the skill: the factory or core?~~ Resolved: the factory, as
  `/sdlc-factory:spike` (spec R1).
- ~~Where is the spike's cost recorded before a change exists, and how does it reach the change?~~
  Resolved: in `.sdlc/reports/spikes/<id>/records.jsonl`, carried into the change's
  `runs/spike.jsonl` by `open-seed`, and onto `Sdlc-Spike` at close (spec R12, R15, R16).
- ~~How is a spike's session costed when the person runs it interactively?~~ Resolved: from the
  transcripts on the spike's branch since its start, as tokens and minutes, by `sdlc.py
  branch-figures` (spec R13).
- ~~Where does the throwaway worktree live?~~ Resolved: `.claude/worktrees/spike-<id>` on branch
  `sdlc-spike/<id>`, which `DIR_RE` never matches (spec R5, R6).
- ~~Is a spike on an open change in scope?~~ Resolved: no; `--begin` refuses it and names `stage:
  spike` (spec R4).
