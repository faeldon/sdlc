---
id: 513
slug: autopilot-takes-scoped-seeds
tier: 2
impact: minor
stage: shipped
created: 2026-12-21
opened: 2026-12-21T14:26Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-21-8
depends_on:
serves: [O6]
origin: self
---

# 513 — Autopilot takes unranked seeds the person scoped in, under a ranking they approve

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Autopilot builds only seeds that someone has already ranked. `candidates()` in
`plugins/factory/scripts/autopilot.py` keeps only the `ready` group of `next_up`: high priority, a
bug, a milestone's seeds, the next in a series, or nits. A seed in the `decide` group, an idea nobody
has ranked, is never a candidate, and that holds even when the person names it in `--seeds`.
`--seeds` only narrows the pool; it can't widen it.

On 2026-12-21 the person asked for an overnight run to "zero out the register": build every open
idea and bug except the pull-request seed. The supervisor passed the nine seeds that were in scope
as `--seeds`. `autopilot --preview` found 0 candidates, because all nine were unranked, and the run
couldn't start. The only way round it was to give each seed `Priority: high` with `/sdlc:idea`,
nine edits and nine yeses. That ranking would also have stayed on the entries as the person's own
word, when what they meant was "build these tonight", not "these are urgent".

The person's own words: the selection of seeds "will be either explicitly said by me or evaluated by
the supervisor based on our conversation", and "the classification of ranking of priority should be
also set by the [supervisor] based on its own understanding and knowledge of the instruction. I will
still need to approve that, of course, so I can make changes to prioritization if I need to."

## Outcome

- A run's scope can bring in a seed whatever its rank. A seed the bounds name by id (`--seeds`) is a
  candidate when it is in `next_up`'s `ready` group or its `decide` group (an unranked idea, a low
  one included). With no `--seeds`, candidates are only the `ready` group, as today.
- For each seed brought in that no one has ranked, the supervisor proposes a provisional ranking
  before the preview: an order across the run's candidates and a priority (high, normal or low),
  each with one line on why, from its reading of the person's instruction. The script reads that
  ranking, and `--preview`'s `shown` shows it: each seed, its place, its priority and why.
- Autopilot's one question shows that ranking, and its answers let the person change any of it
  before the yes (`change the ranking`, then a new `--preview` and the question again). `--begin`
  fixes the approved ranking into the run's state with the bounds, and it refuses a ranking that
  changed since the preview showed it.
- The run builds in the approved order. The planner is given the ranking as the order of its
  candidates and may hold a seed back only by a `WAITS:` or `LEAVE:` line saying why. It never
  reorders silently.
- The ranking is the run's own. It is never written to the register: no `Priority:` line is added,
  changed or removed, and a seed the run leaves unbuilt stays as unranked as it was. The run's
  summary lists the ranking it ran under.
- `./check.sh` passes, with tests for: a named `decide`-group seed becoming a candidate, an unnamed
  one staying out, the ranking shown in `shown`, `--begin` refusing a changed ranking, and the
  register unchanged by a run.

## Adds or removes

It adds a way into autopilot's pool (named seeds from the `decide` group) and a provisional ranking
the person approves at the WAIT. The `ready`/`decide` split stays as it is: it is still right for a
run with no named seeds, and for `status`. Marking each seed `Priority: high` in the register would
do the job without any of this, but it records the wrong thing as the person's word ("urgent"
rather than "in tonight's scope") and outlives the run. So the ranking belongs to the run.

## Affected

- **Area:** the factory's autopilot: its candidates, its preview and WAIT, its begin, the planner's
  brief and the summary.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`candidates()`, `preview()`,
  `preview_question()`, `begin_refusals()`, `wave_brief()`, `write_summary()`),
  `plugins/factory/skills/autopilot/SKILL.md` (Step 1 drafts the ranking, Step 2's answers),
  `plugins/factory/agents/autopilot-planner.md` (the ranking as its order), the factory README's
  *Autopilot* and its tests.
- **Downstream:** the person approving an autopilot run, and what the run takes unseen. A wider pool
  means more is built without the person reading each seed first, which is why the ranking is shown
  and approved, and why only seeds named by id are let in.
- **Contracts:** autopilot's WAIT (one yes approves one bounded run, and nothing outside it); the
  register is only read by autopilot and never ranked by it; `[review] sensitive` covers
  `autopilot.py`; and `test_only_autopilot_names_by_autopilot`.

## Constraints

- Nothing new starts without the person's yes: the ranking is shown in the WAIT's `shown` and fixed
  by `--begin`, never changed by the run.
- Autopilot still never writes, ranks or retires a register entry.
- A seed with an `Issue:` line still needs naming in `--seeds`, as today.
- The holds (guards, the plugin's own code, contracts) are unchanged: a wider pool lands no more than
  the holds allow.
- The person's words never go on a command line. The ranking comes from a file the supervisor
  writes, never from arguments that carry free text.

## Open questions

- ~~Where the ranking lives before `--begin`: a file the supervisor writes under `.sdlc/reports/`
  (as `instruction.md` is), hashed into the preview's `shown` the way a seed's drafts are; or
  somewhere else?~~ Resolved: `.sdlc/reports/autopilot-ranking.md`, its hash passed back as
  `--begin --ranking <hash>` (spec R5, R10).
- ~~Does the ranking also cover seeds that are already ranked (`ready`) in the same run, so the person
  sees one order for the whole run, or only the unranked ones, placed among the rest by `next_up`'s
  order?~~ Resolved: one order across every candidate (spec R3, R6).
- What does a priority do inside the run, besides the order: should `low` mean "only if there is
  room", or is the order alone enough?
- ~~The supervisor "evaluated … based on our conversation": should the preview say which seeds the
  person named and which the supervisor judged in scope, so the yes covers each?~~ Resolved: yes,
  each line says `named` or `judged` (spec R5, R7).
- ~~Should `change the ranking` be one of the dialog's answers, or typed?~~ Resolved: a dialog
  answer, approving nothing (spec R9, R16).
