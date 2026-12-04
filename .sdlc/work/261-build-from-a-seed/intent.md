---
id: 261
slug: build-from-a-seed
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T09:38Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-34
depends_on:
serves: [O3]
origin: self
---

# 261 — Build from a seed in one answer: the intent, a Tier 2's spec and the run behind one yes

## Problem

Starting a factory build from a register seed takes three steps and two answers today:
`/sdlc:intent <id>` drafts the intent and asks to create the change (its worktree, branch and,
in this repo, its public GitHub issue); the person then types `/sdlc-factory:build NNN`; and that
skill asks its own question, which for a Tier 2 is where the spec-writer's draft is approved
alongside the run. The hand-off between the two is a command, because a skill can't start another
skill, and core's `/sdlc:intent` can't start the spec-writer: `sdlc` never runs `factory.py`
(AGENTS.md, *The factory*).

The person mostly accepts the intent as drafted; the spec is what they review. On 2026-12-04 this
repo opened 253, 254, 255, 259 and 260 that way, each `yes, for the factory`, each then a typed
`/sdlc-factory:build`, and each a second question, one of them (254) the spec's. Autopilot
already opens a seed's change itself (`open_seed()` drafts the intent privately in its report
folder, then runs `sdlc.py new`), but only inside a bounded unattended run.

## Outcome

- `/sdlc-factory:build` accepts a register id as well as a change number.
- Given a seed, it drafts the intent privately, with no worktree, branch, issue or commit, and
  for a Tier 2 runs the spec-writer on that draft straight away.
- It then asks one question showing the intent (with its tier, `serves:` and `origin:`), for a
  Tier 2 the spec draft, and the run (gate, reviewers, models, `max_runs`), as build's question
  shows it today.
- The one yes creates the change through `sdlc.py new` (worktree, branch and issue), writes the
  approved intent and, for a Tier 2, `spec.md`, and starts the build. Nothing public or committed
  happens before it.
- The question keeps the parts separable: `edit the intent`, `revise a requirement` (Tier 2),
  `change the tier`, `no`. A no writes nothing and leaves the seed in the register.
- For a Tier 1, a seed reaches a running build in one answer; for a Tier 2, also in one, the
  spec-writer's run being the only spend before it, which the question says.
- Building an existing change by number works exactly as today.
- **Moves O3:** a factory change stops its person once to start, not three times.

## Constraints

- Core still never runs `factory.py`; the factory opens the change through `sdlc.py new`, as
  autopilot does.
- The intent and spec the yes approves are the ones written, byte for byte (`write-spec`'s rule),
  and the issue is never opened before the yes.
- `serves:` and `origin:` stay the person's to approve, shown in the question as `/sdlc:intent`
  shows them, since the retrospective counts them as the person's call.
- `/sdlc:intent`'s `yes, for the factory` keeps working for a person who wants the change opened
  first.

## Open questions

- ~~Where do the private drafts live before the yes: the git common dir (as train and autopilot
  state do), or a scratch folder under `.sdlc/reports/`?~~ Resolved: `.sdlc/reports/seeds/<id>/`
  (spec R1), beside autopilot's drafts.
- ~~Should `/sdlc-factory:spec` take a seed id the same way (intent and spec in one answer, no
  build), or only build?~~ Resolved: only build, in this change.
- ~~Should a batch of seed ids, as `/sdlc:intent` takes with `;`, open and build several in one
  question?~~ Resolved: no; `seed` refuses `;` and points to `/sdlc:intent`'s batch (spec R2).
- ~~258 edits build's `SKILL.md` overview and Step 4: does this wait on it, or go first?~~
  Resolved: no `depends_on:`; they edit different paragraphs.
