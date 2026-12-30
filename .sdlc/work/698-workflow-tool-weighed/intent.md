---
id: 698
slug: workflow-tool-weighed
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T11:55Z
updated: 2026-12-30
shipped: 2026-12-30
idea: [2026-12-30-24, 2026-12-30-27]
depends_on:
serves: [O7]
origin: self
---

# 698 — Claude Code's Workflow tool is weighed against the factory and its spike

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Claude Code's `Workflow` tool runs a script that starts many agents, in parallel or in stages, and
hands each one's result to the next. That overlaps two things the factory plugin builds:

- **The factory's loop** (`tool:Workflow` on `docs/FEATURES.md`'s `factory` entry). `factory.py`
  decides each next step of a change, and the supervisor's session starts the agents it names:
  builder, reviewers in parallel, arbiter, approver.
- **The spike** (`tool:Workflow` on the `/sdlc-factory:spike` entry). A session settles a seed's
  question by trying, in a throwaway checkout, and keeps what it showed.

Both markers read `unevaluated`, so nobody has said whether the plugin should keep its own, and the
retrospective of 2026-12-30 raised a seed for each. 624 weighed the background sessions and kept
`factory.py agent`, but left this marker as it was. The factory's README says that its agents may not
start workflows (`CLAUDE_CODE_DISABLE_WORKFLOWS=1` in `child_env()`) and that a spike's session may,
but not why the factory doesn't use them for its own loop.

- **Moves O7:** the factory's loop and its spike each say why they exist beside a built-in that
  runs agents too, or name the part the built-in should take over.

## Outcome

- `evaluation.md` in the change's folder weighs the tool against each of the two on cost, behaviour
  and availability, as the process guide's *What Claude Code adds* asks. The factory's half goes
  part by part: who decides the next step, the review round's parallel agents, the reply filed as a
  record, the worktree, the person's questions, resuming after the session ends, the machine's
  slots, the cost record.
- Each half ends with its own verdict, **keep** or **wrap**. The two may differ. Nothing is swapped
  here, so neither is an adopt.
- Both `tool:Workflow` markers in `docs/FEATURES.md` carry their verdict's state, and no
  `tool:Workflow` marker is left `unevaluated`.
- `plugins/factory/README.md` says in a few lines why the loop is a script of the factory's own, and
  what a workflow inside a spike is for.
- What the evaluation can't settle without paid runs is written as unknown, with the comparison that
  would settle it named as the person's to run.
- A part worth handing to the built-in later is an unticked line in `notes.md` with its proposed
  seed. No code changes.

## Adds or removes

It adds an evaluation, two marker states and a short README paragraph, and removes nothing. Whether
anything can go is the question it answers, and removing it would be a change of its own.

## Affected

- **Area:** the factory's build loop and its spike; the feature map.
- **Files & components:** `docs/FEATURES.md` (two entries), `plugins/factory/README.md`, and the
  change's own `evaluation.md`, `notes.md` and `checks.md`.
- **Downstream:** `sdlc.py retro`'s harness reading, which stops proposing these two seeds.
- **Contracts:** none. The overlap marker's grammar is used as it stands.

## Constraints

- No code change, and no workflow or paid session started by an agent.
- Only what was read or recorded is stated as fact. The tool's reference shows only inside a session
  that offers it, and the factory's agents run with workflows off, so the facts under *Approach* are
  what the evaluation cites for the tool, marked as read from its reference on 2026-12-30.
- Figures from past workflow runs and past factory runs are not the same work, so they are never set
  side by side as a cost comparison.

## Open questions

## Approach

**The tool, from its own reference in a session on Claude Code 2.1.352:**

- The script is plain JavaScript with no file or shell access; only its agents have tools. It can
  start an agent by its plugin type, on a named model and effort, and hold its reply to a JSON shape.
- Its agents take the session's working folder, or a fresh worktree each. The reference names no way
  to put one in a worktree that already exists.
- It runs in the background of the session that started it. A stopped run resumes only in that same
  session, from the calls that had finished.
- The script has no call that asks the person something.
- At most 16 agents run at once in a workflow, and 1,000 over its life.
- It needs the person's opt-in, or a skill that says to call it, and a setting can turn it off.

**What was recorded:** 33 workflow runs in this repo's sessions on one machine, 234 agents, a median
of 22,764 output tokens an agent. Each agent's transcript holds its commands and its token counts.

**Steps:**

1. Read the factory's side: `verdicts` and the step it names, `cmd_agent()`, `vouched()`,
   `child_env()` and `machine_pool.py`, then `cmd_spike()` and `skills/spike/SKILL.md`.
2. Write the factory's half as a table, one row a part: how the factory does it, by function; what
   the tool gives; covers, partly or no; what moving it would lose. Weigh the review round on its
   own, the part nearest to what the tool does: parallel agents of a known type whose replies must
   hold to a shape.
3. Write the spike's half. The spike already lets its session use workflows, so ask what is left
   that the tool doesn't do: the checkout, the findings filed behind one question, the recorded
   cost, the cleanup. Say too that no spike runs while the register is on GitHub issues
   (`cmd_seed()`), as in this repo now, and what a person has instead.
4. Write cost, behaviour, availability and a verdict for each half.
5. Set the two markers, write the README paragraph beside 624's, put any part worth moving in
   `notes.md`, and add a `checks.md` section for each marker and each verdict.
6. Run `./check.sh`.
