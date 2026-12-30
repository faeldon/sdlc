---
id: 747
slug: a-review-leaves-the-change-and-its-records-whole
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:15Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-30-69, 2026-12-30-45, 2026-12-30-58]
depends_on:
serves: [O2, O6]
origin: self
fixes: [2026-12-30-69, 2026-12-30-45, 2026-12-30-58]
---

# 747 — A review leaves the change as it found it, and no direction or finding is lost during a run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

While a factory run is under way, three things can go missing or change without anyone being told.

**A reviewer's git command can change the change it is reviewing.** Reviewers are told to change
nothing, and nothing checks that they didn't. On one change a behaviour reviewer ran `git stash` in
the worktree, though its instructions forbid it. On another, one copied the worktree and ran `git
checkout <old commit> -- <file>` in the copy. A worktree's `.git` is a file naming the original's git
folder, so the old file was staged in the real worktree. The landing then refused with `uncommitted
outside the change's folder`, naming a file nobody had edited, and the train stopped. Had it been
staged unseen, an old version of the file could have landed. Both reviewers wanted the same thing, to
run the code from before the change, and nothing tells them how to do that safely.

`session_edits()` already stops a run when an agent changes a file that is the person's or the
script's, but only for the builder and the resolver, and only for the files in `WATCHED`.

**A direction given mid-run can vanish.** `factory.py tell`, which writes the person's direction, and
`factory.py decisions`, which files the agents' decisions, each read `decisions.md` and write it back
with no lock. Started together as two real processes 40 times, both lines survived 21 times, the
decision was lost 16 times and the person's direction 3 times. A lost decision is filed again by the
next `decisions`, since the agent's report still holds it. A lost direction is gone for good: `tell`
exits 0 and removes the file that held the words. It takes two sessions, or autopilot beside a person,
on one change. `factory.py answer` has no lock either.

**A reviewer joining a later round drops earlier rounds' findings.** `_judge_rounds()` judges every
round against the reviewers the diff calls for now. When a rework touches a sensitive path, a page or
a doc and another reviewer joins, a round that had finished reads as incomplete. `carry` then leaves
its findings out of `findings.md`, and a nit it weighed high never reaches `notes.md`, so nobody is
asked about it. It is rare here: 1 of 143 changes with more than one round had a reviewer join later,
and its `findings.md` lacks three nits.

It also takes in the nit 2026-12-30-46: `panel_reading()` loads the base branch's config a second time
for `[light]` values `load_config()` has already put in `cfg`, so its `REFUSED_UNFLOORED` case can
never be reached.

- **Moves O2:** a person's direction, a review's findings and the build itself can no longer be lost
  or changed by another step of the same run.
- **Moves O6:** a landing no longer stops on a file nobody edited, and a review's verdict rests on
  code the review didn't change.

## Outcome

- When an agent that may not edit ends its session and the worktree's files, or what is staged, differ
  from when it started, the run says so before it goes on: which paths moved, whether in the files or
  the index, which agents were running, and how to put it back. That covers the build's rounds, a
  patch round's and the landing's.
- What the script and the person write in the change's folder meanwhile is never read as an agent's
  change, and a git command that only reads, such as `git status`, never trips it.
- A reviewer that wants to run the code from before the change is told a way that can't reach the
  worktree, and a test proves a git command run there leaves the worktree's files and index alone.
- `tell`, `decisions` and `answer` run at once on one change keep every line. A test runs them as
  separate processes, and fails on today's code.
- A round that had finished keeps its findings when another reviewer joins later: they are in
  `findings.md`, and its high-value nit is in `notes.md`.
- No review is skipped that runs today. A round written only for the person's answer still asks for
  every reviewer it asks for now, the security reviewer included.
- `panel_reading()` reads the base branch's `[light]` values once, and a change's own config still
  can't shorten its panel.
- `./check.sh` passes.

## Adds or removes

It adds one check, that a session which may not edit left the worktree alone, one lock on
`decisions.md`, and one mark, that a round had finished. It removes a second config read and a case
that can't be reached.

Prose alone wouldn't do for the first: the rule against `git stash` is already in the reviewer's
instructions, and was broken. The new prose only gives reviewers the safe way they lack. For the
second, taking the records ledger's own lock won't do as it is: `tell` already takes it inside its
write, and it can't be taken twice.

## Affected

- **Area:** the factory's build loop, its patch rounds and its landing's reviews.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_agent()`, `cmd_tell()`,
  `cmd_decisions()`, `cmd_answer()`, `_judge_rounds()`, `cmd_carry()`, `agent_findings()`,
  `write_findings()`, `panel_reading()`), perhaps `run_state.py`, `landing.py` and `patch_round.py`,
  the reviewers' and the arbiter's prompts, the factory's README, and the factory's tests.
- **Downstream:** every factory run in every host. A run that went on unseen may now stop.
- **Contracts:** agents that judge have no Write and no agent commits; the records ledger vouches for
  each record; no agent edits an approved spec; the scripts run on Windows.

## Constraints

- `complete` in `_judge_rounds()` keeps its meaning. `answer_round()` reads it to decide whether a
  short panel is enough, so changing it would let the security reviewer be left out. The findings'
  readers need a mark of their own.
- The check never moves a file, the index, a branch or the stash by itself unless the spec says why
  that can lose nothing.
- Reviewers run side by side in one worktree, so the check can say what moved while an agent ran, but
  not always which one moved it. It never blames one it can't name.
- An answer the build session writes to `decisions.md` with its own `Edit` isn't covered by a lock,
  and this change doesn't claim it is.
- A change already part way through a run when this lands carries on.

## Open questions

- ~~What happens when something moved? Recommended: the run stops, naming the paths and the command that
  puts them back, for the person to run. Putting it back by script could throw away work.~~
  Resolved: the run stops and names the undo; the script puts nothing back (spec R2, R3, R5).
- ~~Are the git commands that write also refused before they run, for agents that may not edit? A `git
  stash` followed by `git stash pop` leaves nothing for a check at the end to find, yet the other
  reviewers read half a change in between. Claude Code can refuse a command by a rule, but a rule
  matches how a command is written, so it can't be the only guard.~~ Resolved: not in this change;
  the approved spec has no such requirement.
- ~~How does a reviewer get the code from before the change: a command it runs, such as `git archive`
  into its own scratch folder, or a folder the script makes for it?~~ Resolved: a `git archive`
  command it runs, given in its prompt (spec R8, R9).
- ~~Is a round that had finished before a restart or an upgrade marked the same way as one before a
  rework?~~ Resolved: yes, the same mark (spec R14).
