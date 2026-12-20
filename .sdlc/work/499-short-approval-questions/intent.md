---
id: 499
slug: short-approval-questions
tier: 2
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T10:20Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-37
depends_on:
serves: [O6, O1]
origin: self
---

# 499 — Approval questions are short and plain, with the full terms one answer away

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every skill's approval question is worded by the script and asked literally, and the questions
have grown long and hard to read. The factory's seed question (`seed_question()`, which wraps
`build_question()` in `plugins/factory/scripts/factory.py`) runs to about 250 words: it names the
gate command, every reviewer at each depth, the round limits, the docs-only round, the UI
reviewers' server command, the read-only list, the agent cap and the permission mode, in one
sentence. The one thing that needs the person's eye on a given run (an overlap in the same code, a
risk signal, a hold, a paid run) sits in the middle of it, worded the same as the parts that never
change. `land_question()` in `plugins/factory/scripts/landing.py` is longer still, and
`ship_question()` in `scripts/sdlc.py` reads the same way. A person approving has to read the
whole of it to find what differs from the last run, and someone new to the plugin can't tell what
they are approving at all.

The person, on 2026-12-20, after reading the question that opened 497: "the prompts or the asks of
the different stages for building the changes are now very long and sometimes cryptic, which maybe
users of the SDLC will look at it and feel confused. There's already a lot of text that they need
to review and understand to be able to approve". And: "make the prompt shorter and easier to read.
Quicker, I mean quicker to read, but is already clear and understandable", with "an option to view
more details or explain to me further or elaborate before they make an approval."

## Outcome

- Each approval question opens with one plain line saying what the yes does (open and build this
  seed, land these changes), then lists only what needs the person's eye on this run: a risk
  signal, an overlap in the same code, a hold, a paid run, a spend past the usual. What is the same
  on every run of that skill is left out of the question.
- Each question offers a `show the details` answer that prints the full terms the yes approves,
  worded by the script as today, and asks again, writing nothing.
- The script still words both the short question and the details, so the supervisor and the
  skills never word a question of their own, and a yes approves exactly what the script recorded.
- The factory's build, seed and landing questions are short first, where the text is longest; the
  other skills' WAITs follow the same shape.

## Adds or removes

It removes most of each question's text, moving it to the details, and adds one answer to each
question (`show the details`) and a short form beside each long one. The long form stays, as the
details, because it is what records what the yes approved. Removing the long form outright would
do less: the person would lose the one place the full terms are said.

## Affected

- **Area:** the question builders in the scripts, and every skill's WAIT.
- **Files & components:** `plugins/factory/scripts/factory.py` (`build_question()`,
  `seed_question()`, `patch_question()`, `spec_question()`), `plugins/factory/scripts/landing.py`
  (`land_question()`), `plugins/factory/scripts/holding.py` (`held_question()`),
  `scripts/sdlc.py` (`ship_question()` and the questions the skills word inline), the skills'
  `SKILL.md` WAIT sections, `tests/test_skills.py` (`test_every_wait_asks_in_a_dialog`,
  `test_every_wait_names_its_preview`), and the golden question tests.
- **Downstream:** every person approving a step, in this repo and in hosts; `scripts/metrics.py`,
  which reads a dialog's answer in the WAIT's span as the approval, and must not read
  `show the details` as one; the hold's `run` digest and the seed's `shown` hashes, which name what
  a question showed.
- **Contracts:** AGENTS.md's skills invariant (one WAIT heading, its literal question in an
  `AskUserQuestion` dialog of 2–4 answers, its yes options carrying the preview); the build
  skill's "Ask `start`'s `question` literally, as printed; never word your own"; the four-answer
  limit, which `show the details` takes one slot of.

## Constraints

- The supervisor and the skills never word a question: the short form and the details are both
  the script's.
- A yes approves exactly what the details say, whether or not the person opened them; nothing the
  details hold may be left out of what the run does or the record says.
- `show the details` is never an approval: metrics, the hold and the WAIT all read it as a
  question asked again.
- Each dialog keeps at most four answers.
- Whatever needs the person's eye on a run (risk signals, same-code overlaps, holds, paid runs,
  a yes that approves itself) is in the short form, never only in the details.

## Open questions

- ~~Is the short form a second string beside today's, or one structure the skill renders both
  from?~~ Resolved: two strings and a list, `question`, `details` and `typed`, all the script's
  (spec R1).
- ~~Which answer does `show the details` displace where a question already offers four?~~
  Resolved: `no` where the dialog has one; on a Tier 2 seed, `change the tier`, which goes to
  `typed` (spec R5).
- ~~Does `show the details` print in the chat or in the yes option's preview?~~ Resolved: in the
  chat, then the same dialog is asked again (spec R8).
- ~~Does every skill's WAIT move in this change?~~ Resolved: the factory's build, seed and landing
  questions only; ship's and the core skills' follow in a later change (spec Requirements).
- ~~What decides "needs the person's eye"?~~ Resolved: the facts each command already computes,
  set per form (spec R4).
