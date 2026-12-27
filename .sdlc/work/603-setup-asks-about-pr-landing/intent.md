---
id: 603
slug: setup-asks-about-pr-landing
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:19Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-24-25
depends_on: [595]
serves: [O1, O2]
origin: self
---

# 603 — Setup asks whether changes land through pull requests

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Today setup never asks about `[git] land`: a first setup only mentions `sdlc.py pr-check` in its
report (`skills/setup/SKILL.md`, its last step), and a repo already set up stops before any
question, so a host on the GitHub tracker updating to the release with pull-request support is
never told it exists. Attribution, by contrast, is asked whenever `config`'s `git.attribution` is
null, on a first setup or a later one (`skills/setup/drafts.md`), because `readiness`'s
`attribution` item says `not chosen` and so `complete` is false. `[git] land` has no such item, so
nothing ever brings the choice to a host that would want it, and a host that wouldn't is never
asked once and done.

## Outcome

On a repo whose `archive.target` is `github`, setup asks whether changes land through pull
requests, beside the attribution question, on a first setup and once on an update: an unset
`git.land` there is a `readiness` item (`not chosen`), so `complete` is false and an updating
host's setup nudge shows. The question shows, as its evidence, facts the script reads through the
tracker: whether the base branch is protected and requires pull requests, whether an organisation
owns the repo, and how many people pushed to the base branch lately (none on a new repo); it
recommends `pr` only when they point that way, and nothing when they can't be read. Before a yes
it runs `pr-check`, and a yes it refuses is said with what to do. The answer is written either
way, `land = "local"` included, so it is asked once. On a first setup, a yes also puts the
register on issues, with nothing to move; on an update, it runs the switch 595's `pr-check`
covers, through `/sdlc:setup register` where the register still has to move. A repo on the local
tracker is never asked.

- **Moves O1:** a host that works through pull requests gets them from its first setup, not after
  finding a key in the reference.
- **Moves O2:** a host switching gets `pr-check` before the switch, never after a stranded commit.

## Adds or removes

Adds a `readiness` item for `git.land` on the GitHub tracker, a tracker read of the three facts,
and one setup question with its write. Removing something would not do it: the reason the choice
is never met is that nothing asks it, and attribution shows asking once, written down, is the
plugin's way. It removes the report's bare mention of `pr-check`, which the question replaces.

## Affected

- **Area:** setup and its readiness report; the GitHub tracker's reads.
- **Files & components:** `skills/setup/SKILL.md`, `skills/setup/drafts.md`, `scripts/sdlc.py`
  (`cmd_readiness()`), `scripts/trackers/github.py` (the facts), `docs/REFERENCE.md` (*After an
  update*, *Landing through a pull request*), their tests and the setup case's fixture.
- **Downstream:** every host on the GitHub tracker, whose `readiness` becomes incomplete until it
  answers, and whose `status` nudges it to run setup.
- **Contracts:** `readiness`'s `complete` errs towards false; `breaking` and `RETIRED_KEYS` (no key
  is renamed or dropped); setup's one yes commits only `setup_writable()` paths and never pushes
  the base branch; core never calls `gh` (the tracker does); `test_the_set_up_fixture_is_complete`;
  skills' invariants (one WAIT, narrow `allowed-tools`).

## Constraints

- A host on the local tracker sees nothing new, and `complete` doesn't change for it.
- The facts are read, never set: no branch protection or repo setting is changed.
- A fact that can't be read is shown as unknown, and the question then recommends nothing.
- Asked once: an answer of either kind is written, and setup never asks again while it is set.

## Open questions

- ~~What counts as "pushed to the base branch lately": a window in days, a count of commits, or
  distinct authors since some date?~~ Resolved: distinct authors of the base branch's commits over
  the last 90 days, by GitHub login, bots left out, one page of 100 (spec R3).
- ~~Does a yes on an update move the register in the same setup run, behind the same yes, or say
  `/sdlc:setup register` as the next step?~~ Resolved: the next step; a `pr` that `pr-check`
  refuses writes nothing and names `/sdlc:setup register`, then `/sdlc:setup` (spec R9).
- ~~Does `readiness` count an unset `git.land` as incomplete for a host already set up, which makes
  every GitHub host's status nudge once after the update?~~ Resolved: yes, through
  `land_unchosen()`, shared by `readiness` and `setup_nudge()` (spec R1, R2).
