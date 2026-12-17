---
id: 430
slug: ask-what-a-change-could-remove
tier: 2
impact: minor
stage: shipped
created: 2026-12-17
opened: 2026-12-17T14:49Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-15-19
depends_on:
serves: [O3, O4, O5]
origin: self
closes: [390]
---

# 430 — The loop asks what a change could remove, not only what it adds

## Problem

Nothing in the loop asks "what could we remove instead?" (2026-12-15-19, issue #390). The intent
template (`templates/intent.md`) has no prompt for whether removing or changing something
underneath would do instead of adding a rule, field, check or special case. A spec's *Alternatives
rejected* weighs a subtraction only by chance. And the retrospective's passes all lean toward adding:
review bullets, skill rules, tighter reviews, more required fields.

The cost shows in this repo's own history: the user-only guard took four changes in three days
(377, 392, 425 and the one replacing it) before anyone asked whether it should exist at all, and
each new refusal or required field adds a stop that nothing ever counts against its value. A host
reading the plugin's guide is taught to add, never to remove.

## Outcome

- `templates/intent.md` gains one prompt asking what the change adds or patches, and whether
  removing or changing something underneath would do it instead; `/sdlc:intent` and the factory's
  intent drafting fill it; a change with nothing to subtract says so in a line.
- `templates/spec.md`'s *Alternatives rejected* names the subtraction option whenever the intent
  names an addition, and the spec-writer's brief says so; a test pins the template's prompt and the
  brief's clause.
- The retrospective gains one Process question from countable figures:
  - repeat patches: a run of changes editing the same rule, file or theme, each proposed as a
    `rethink <X>` seed;
  - added against removed: review bullets, required fields, `start` refusals and host rules at
    each end of the window, naming each rule that caused stops.
- The principle is stated once, in `guide/process.md`, where a host's `SDLC.md` may add its own
  hotspots without restating it; `sdlc.py record` is run so `.sdlc/setup.json` matches.
- `./check.sh` passes, and `sdlc.py drift` reports nothing here.
- **Moves O3:** fewer stops added without a reason that outweighs them.
- **Moves O4:** the retrospective's direction weighs removals beside additions, from figures.
- **Moves O5:** the plugin and its hosts carry less that nothing needs.

## Affected

- **Area:** the process contract (guide and templates), the intent and spec stages, the
  retrospective.
- **Files & components:** `templates/intent.md`, `templates/spec.md`, `guide/process.md`,
  `skills/intent/SKILL.md`, `plugins/factory/agents/spec-writer.md`, `plugins/factory/agents/intent-writer.md`
  and the factory build skill's intent drafting, `scripts/retro.py` and its report, `.sdlc/setup.json`,
  `docs/REFERENCE.md`, tests.
- **Downstream:** every host: the guide and templates are read by every host, and a host's template
  override won't have the new prompt until setup refreshes it.
- **Contracts:** `defaults/` and `templates/` keep one shape (`tests/test_defaults.py`); every prompt
  sits in a guide slot; a template heading the script reads goes into `TEMPLATE_READS` if it starts
  reading one; `.sdlc/SDLC.md` holds only this repo's answers; the retrospective stays read-only but
  for its report and counts only what records show, `unmeasured` otherwise.

## Constraints

- No new required field and no new refusal: the prompt and the retro question ask, never stop a
  change.
- A host's existing intents and specs, written before the prompt, read as they do today.

## Open questions

- ~~Which countable signals make a "repeat patch" (the same file, the same rule id, the same theme,
  within how many changes)?~~ Resolved: the same path touched by 3 or more closed changes within 7
  days, tests, records and hotspots left out, and declared `reworks:` chains (spec R6, R7).
- ~~Is "added against removed" counted from the plugin's own files only, or from a host's rules
  too?~~ Resolved: every repo counts its own docs and template overrides; the plugin's guides and
  templates only in the plugin's own repo (spec R8).
