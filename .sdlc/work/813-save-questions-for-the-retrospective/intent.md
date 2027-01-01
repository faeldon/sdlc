---
id: 813
slug: save-questions-for-the-retrospective
tier: 2
impact: minor
stage: shipped
created: 2027-01-01
opened: 2027-01-01T06:51Z
updated: 2027-01-01
shipped: 2027-01-01
idea: 2027-01-01-4
depends_on:
serves: [O4]
origin: self
---

# 813 — A repo saves its own questions, and the retrospective answers them

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 811 and 812, `sdlc.py records '<query>'` answers a question about any repo's closed changes:
what each stage cost, what review found, which bugs got through. But the question is typed each
time and then lost. Nothing keeps it, no skill runs it, and its answer never reaches the
retrospective's report.

So a repo with a question of its own has two ways to have it answered at each retrospective, and
both are heavy. It can write a script and name it in `retro.indicators`, which has to dig the
numbers out of git again. Or, in this repo, it becomes plugin code that every host then carries.
How the code reviewer's trial is going is one such question: each run and its cost are already in
the records' `session` table.

The person asked for it this way: "we can provide hooks for customization in questions that we need
for our own retrospectives, but primarily, we want the host to take advantage of this database as
well for their own retrospective."

## Outcome

- A repo commits a question once, as a name, a line saying what it answers, and one query. Every
  `/sdlc:retro` after that runs it and gives the answer, and the committed report shows it.
- A repo that writes none still gets a few questions from the plugin that suit any repo, built by
  hand or by the factory. It can change any of them or turn it off.
- A question that fails, is refused or takes too long says why in its place. The retrospective
  carries on.
- A question's answer is about this repo's own changes, and is the same whether the records file
  was reused, rebuilt or built in memory.
- This repo's own questions are files in this repo, and no plugin code names one.
- **Moves O4:** more direction goals cite a figure their repo chose to ask for, beside the ones the
  plugin counts.

## Adds or removes

It adds one kind of file a host may write, a section in the report and a field in `retro`'s JSON.
`retro.indicators` underneath isn't enough: it runs a shell command, and `sdlc.py records` is
deliberately on no allow list and prints JSON that isn't indicator rows. Widening indicators to
read a query would give one key two meanings. Nothing is removed by this change, but a figure a
host now computes with its own script over git can become a saved question.

## Affected

- **Area:** the retrospective and the change records
- **Files & components:** `scripts/retro.py` (`retro()`, `retro_report()`, `render_report()`),
  `scripts/change_records.py` (`run()`, `_authorize()`), `templates/retro.md`, the shipped
  questions, `skills/retro/SKILL.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`
- **Downstream:** every host's next retrospective report gains a section. A host's own override of
  `retro.md` has no place for it until the host adds one
- **Contracts:** *Mechanism vs. policy* (what a question means is the host's), *Retrospectives*
  (read-only but for its report; other repos' figures never pooled with this repo's), *Nothing about
  a project or a workspace*, and the report's template read as `TEMPLATE_READS` says

## Constraints

- A saved question runs under the guard `sdlc.py records` has: read-only, one statement, no
  extension. `sdlc.py records` itself stays off every allow list.
- The report is committed, and in many repos public. By default a question can't read the lines of
  failed output the records keep (`failed_line`), which can hold anything a test printed.
- In the plugin's own repo the records file also holds other repos' rows (571 of its 1,269 changes
  today), and the in-memory build holds none. A saved question must never count theirs as this
  repo's.
- A query can run for ever, and `change_records.run()` has no time limit. The retrospective can't
  hang on one.
- All of a run's questions share one reading of the records, never one build each.

## Open questions

- ~~Where do they live: a folder of `.sql` files in `.sdlc/`, or keys in `.sdlc/config.toml`?~~
  Resolved: files, in `.sdlc/questions/` (R1).
- ~~Does a repo get the plugin's questions copied in once, or read in place until it overrides one?
  How does a repo turn one off?~~ Resolved: read in place; a repo's file of the same name replaces
  one, and a file with no statement turns it off (R1).
- ~~May a repo allow a question to read the failed output lines?~~ Resolved: not at first (R4).
- ~~Which questions does the plugin ship? Each must mean something in a repo with no factory, and
  repeat nothing the report already shows.~~ Resolved: `stops-by-stage` and `bugs-past-review`, the
  person's choice (R12).
- ~~How does a question ask about the window since the last retrospective, rather than all
  history?~~ Resolved: by `:window`, the names of the changes `retro` counts, with `:since` and
  `:today` (R8).
- ~~Are they read from the base branch's commit, or from the main checkout as `.sdlc/config.toml` is
  when `retro` runs?~~ Resolved: a repo's are read from the base branch's commit (R1).
