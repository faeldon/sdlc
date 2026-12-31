---
id: 769
slug: trial-code-review-beside-ours
tier: 2
impact: minor
stage: shipped
created: 2026-12-31
opened: 2026-12-30T23:01Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-24
depends_on:
serves: [O6, O7]
origin: self
---

# 769 — Trial /code-review beside our code reviewer on Opus, and measure which to keep

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory's code reviewer may be missing important bugs that Claude Code's own `/code-review`
finds, and nothing on real changes says which of the two is worth its cost.

On 35 past changes, `/code-review` on Opus found 22 important problems no other reviewer found, 8 of
them bugs that were later reported. Our code reviewer on Opus found 7 that `/code-review` missed. Our
code reviewer on Sonnet, which is what runs today, found none of its own. Rewording ours didn't close
the gap.

That test can't settle it. Those changes had already passed our review, so what ours caught at the
time was fixed and doesn't show. Each reviewer also ran once. And about 4 in 10 findings from each of
the two on Opus were false, while today's arbiter, whose job is to drop false ones, has kept 314 of
the 323 changes reviewers asked for since 2026-12-10. Every false one kept is work for the builder.

- **Moves O6:** important bugs in a risky change are caught before it lands, so fewer are reported after.
- **Moves O7:** if the built-in does the job alone, our code reviewer can go; if it doesn't, that is
  settled by figures.

## Outcome

- With the trial on, a change's first review round at full depth runs `/code-review` and our code
  reviewer, both on Opus, on the same build before anything is fixed. Neither sees the other's findings.
- The arbiter weighs both sets without being told who raised what. It marks each finding important,
  minor or false, and joins two that describe one fault.
- Only important findings go back to the builder. Minor ones are written to `notes.md`.
- Other reviewers, later rounds, light-depth changes and landings work as they do today.
- A `/code-review` that changes a file, fails or doesn't finish never stops the change. It is retried
  once; then the change goes on without it and doesn't count toward the trial.
- One command shows, for each reviewer: the important problems it alone found, those both found, its
  false findings, its cost and time, and the rework its findings caused. It also shows how many
  changes have counted, and the spend.
- After 30 counted changes, or $150 of the trial's own reviewer and arbiter spend, the trial stops by
  itself and the next change is reviewed as today. The command then gives the result of a rule fixed
  before the first change: keep a reviewer that alone found at least 5 important problems; if neither
  did, keep the cheaper one. A trial that stopped short says so and gives no result.
- The same command can print a sample of 40 findings, kept and dropped, with nothing saying who raised
  each or how it was marked, and what is needed to rebuild the code each was raised on. That is enough to
  have them judged blind before the result is used. The result is always printed with a reminder that
  it needs this, and that more than 1 in 5 disagreements means it can't be used yet.
- The trial is off unless a repo turns it on, and this repo turns it on. With it off, nothing the
  factory runs, writes or prints changes.
- The person decides what stays. Nothing removes a reviewer by itself.

## Adds or removes

It adds a temporary trial: one more session in the first round, a severity on the arbiter's answers
while the trial runs, and a report. It is kept apart so it can be taken out whole once the person has
decided, and that later change removes either the trial and one reviewer, or the trial alone.

Changing a setting wouldn't do instead. `[models]` can put our reviewer on Opus, but at both depths,
and it can't run `/code-review` or count who found what. Running `/code-review` by hand beside each
change would add no code, but its findings would arrive after the fixes, when the two can no longer be
compared, and it would depend on someone remembering 30 times. Nor would a line in the arbiter's
prompt do for the measuring: the counts have to come from a script reading the records.

## Affected

- **Area:** the factory plugin's review rounds
- **Files & components:** `plugins/factory/scripts/factory.py` (which reviewers a round expects, each
  one's model, the arbiter's prompt and how its answer is read), a new module beside it for the trial,
  `scripts/run_records.py` (how kept and dropped lines are read), the arbiter's agent file and prompt,
  `.sdlc/factory.toml`, the factory's README, `docs/FEATURES.md`
- **Downstream:** the builder's rework, the approver, the landing question, `tune`, the retrospective's
  review figures and the board all read a round's reviews and what the arbiter kept
- **Contracts:** every `claude` session starts through `_claude()`; agents that judge can't write; a
  record is a verdict only while the ledger vouches for it; settings are read from the base branch; no
  host's name leaves its repo

## Constraints

- A change is never held up by the trial: a missing or broken `/code-review` run is skipped.
- `/code-review` must not edit, commit or push. The change's files are checked before and after it.
- The rule, the number of changes and the spending limit are fixed before the first counted change. A
  change to any of them, or to a reviewer's model, starts the count again.
- `/code-review` is started with its level given, `medium`, as the backtest ran it. With none it reuses
  the level last typed on the machine.
- `/code-review` belongs to Claude Code and can change with an update. Each run records the version it
  ran on, and the report shows when it moved.
- Its findings come in a shape of its own, with no `VERDICT:` line, sometimes with a second look that
  didn't finish. A run whose findings can't be read counts as failed, never as "found nothing".
- What the arbiter drops as false or minor stays readable at the landing, as today.
- Autopilot's runs behave as they do today unless the spec shows that including them is safe.

## Open questions

- ~~Should the arbiter run on Opus during the trial?~~ Resolved: yes. On 12 past changes it dropped 32 of 47
  false findings against Sonnet's 18, and no more important ones.
- ~~What happens to a finding that is true but goes against the spec? Both models dropped two known bugs this
  way.~~ Resolved: its own `spec` mark, written to `notes.md`, never sent to rework or counted as false (R12, R13).
- ~~Does the arbiter grade the other reviewers' findings too?~~ Resolved: no, only these two reviewers' (R12).
- ~~Do findings our reviewer raises again in round 2 count?~~ Resolved: no, only round 1's (R3).
- ~~Where do the trial's figures live, so that they outlast each change's folder?~~ Resolved: in each
  change's committed run records, read from history, with nothing kept by hand (R14).
- ~~Who runs the blind judge?~~ Resolved: a session the person approves, once, when the trial has ended,
  as the backtest was judged. It is used once, so the plugin gets no judge of its own.
- ~~Does `/code-review` count toward the limit of 35 agent runs?~~ Resolved: yes, as two, since it may be
  retried once.
