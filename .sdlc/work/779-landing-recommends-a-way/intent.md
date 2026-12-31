---
id: 779
slug: landing-recommends-a-way
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T01:25Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-36
depends_on:
serves: none
origin: self
---

# 779 — The landing question recommends landing directly for two or more changes, and a pull request for one

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Where a repo lands through pull requests and the account may also land directly, the factory's
landing question offers both ways and recommends neither. The plain `yes`, which proposes, comes
first, and `yes, land directly` third, whatever the size of the batch. The person has to know which
suits the batch.

It depends on how many changes there are. Pull requests go one at a time: each change waits for its
own checks and its merge before the next is proposed. In five recent landings in this repo those
checks took 15 to 20 minutes a change. A direct landing gates the whole batch once, about 18
minutes here, and then closes each change with no wait. So a batch of two or more lands sooner
directly, and a single change takes about as long either way, with its checks run before it reaches
the base branch rather than after.

## Outcome

- When the landing question offers both ways and names two or more changes, `yes, land directly` is
  the recommended answer and comes first.
- When it offers both ways and names one change, the plain `yes`, through a pull request, is the
  recommended answer and comes first.
- Where the base branch names no `[commands] check`, a direct landing would check nothing before the
  changes land, so the plain `yes` is the recommended answer and comes first for any number of changes.
- The question says why in a sentence. For a batch, it also says that the pull requests' checks,
  where the base branch names any, run only once the changes are on the base branch.
- Both ways stay on offer, the person still chooses, and every answer does what it does today. A
  plain `yes` still means pull requests, and the question still says so.
- A question that doesn't offer the direct way is unchanged, byte for byte.

## Adds or removes

Adds a recommendation to one question, and changes the order of its answers. It adds no config key,
no new way of landing and no refusal. Removing the choice wouldn't do instead: the direct way is a
role's to use, and a person may want a teammate's look at a batch.

## Affected

- **Area:** the factory's landing question.
- **Files & components:** `plugins/factory/scripts/landing.py`, `plugins/factory/skills/land/pr.md`,
  perhaps `plugins/factory/skills/land/SKILL.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`,
  `tests/test_land_direct_train.py`.
- **Downstream:** whoever lands a factory batch in a repo with `[git] land = "pr"` and a `direct`
  role their account holds. Nobody else sees a difference.
- **Contracts:** the land skill's WAIT (its literal question, its options and which of them approve),
  and that a direct landing happens only on `yes, land directly`.

## Constraints

- A recommendation approves nothing. A dismissed, empty or timed-out dialog is still a no.
- A clear batch, which lands without asking, and autopilot never land directly, as today.
- The count is of the changes the question names. One the marshal adds later is still proposed
  through a pull request.
- The script words the recommendation, never the skill.
- `/sdlc:close`, which lands one change and already puts its pull request first, doesn't change.

## Open questions

- ~~Does `yes, with a change`, which gives a change another impact, keep landing through pull requests
  when the direct way is recommended?~~ Resolved: yes, as today.
