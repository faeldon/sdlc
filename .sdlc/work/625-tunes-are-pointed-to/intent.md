---
id: 625
slug: tunes-are-pointed-to
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T04:52Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-15
depends_on:
serves: [O4]
origin: self
---

# 625 — The retrospective and the factory's tune point to tune when the figures say a setting is off

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Nothing ever points to `/sdlc:setup tune`, which proposes `.sdlc/config.toml` settings from the
repo's own history (`retro.tune()` in `scripts/retro.py`), nor to `/sdlc-factory:tune`, which does
the same for `.sdlc/factory.toml` from the factory's run records (added by 616). Each runs only when
someone remembers it. Status's `■ Setup` line fires only when a plugin update changed what setup
drafts, plain `/sdlc:setup` never runs tune, and the retrospective, release and status never name
it. So a setting the figures argue against (a gate too slow for its share, reviewers at a depth the
rounds never need) stays as it was set on day one.

The two tunes don't point at each other either. `/sdlc-factory:tune` leaves out the core keys that
most decide how fast the factory runs (`commands.check`, `commands.round_check`, `land_rest`,
`[review] sensitive`, which sets the review depth), since `sdlc.py tune` covers them, and edits only
`.sdlc/factory.toml`. A person who runs only the factory's tune never hears that those keys have
figures too.

## Outcome

- When the retrospective's process pass (`skills/retro/SKILL.md`, Step 2) finds a figure that
  argues against a setting's value, the finding names the setting, the figure and its value, and
  the report (Step 7) ends with a line naming `/sdlc:setup tune`, and `/sdlc-factory:tune` too when
  the setting is the factory's.
- A retrospective whose figures argue against no setting ends with no such line.
- `/sdlc-factory:tune` ends its report by naming `/sdlc:setup tune` when `sdlc.py tune` holds figures
  for the core keys that shape a factory run (the gate and round gate, `land_rest`,
  `[review] sensitive`), and says which. Each tune still edits only its own file.
- No new nudge, counter or question in `status`, and no new command: `tests/test_skills.py` pins the
  new end line and its condition in the retro skill, as it pins the others.

## Adds or removes

It adds one conditioned line to the retrospective's report, and one thing for its process pass to
look for. This is a prescription, and no fact would do instead: tune is reachable but never
reminded, and the retrospective is already the moment the plugin reads the history tune reads,
already nudged every few closes, so the line costs no new nudge, read or question. A `Tune due`
counter in `status` was turned down as one more thing for status to say, and folding tune into the
groom as not the register's job.

## Affected

- **Area:** the retrospective's skill text, and the factory's tune skill.
- **Files & components:** `skills/retro/SKILL.md` (Step 2's process pass, Step 7's end lines),
  `plugins/factory/skills/tune/SKILL.md` and `factory.py tune` (616) for its pointer, the
  factory's tune tests, `tests/test_skills.py`, and, if the process pass needs the tune figures it doesn't have,
  `scripts/retro.py`'s counts. `docs/REFERENCE.md`, *Retrospectives*, if it lists the report's end
  lines.
- **Downstream:** every host's retrospective report, and every factory host's tune report; nothing
  either writes or commits changes.
- **Contracts:** none of the WAIT's terms change (the line is in the report after the commit, as
  the other end lines are). O5's light footprint: the pass must not read `sdlc.py tune`'s whole
  output when its own counts already hold the figures.

## Constraints

- The retrospective never runs tune, edits a config, or proposes a value: it names the command, and
  tune's own question decides.
- The `/sdlc-factory:tune` half names a skill 616 adds; land 616 first, or the line names a command
  that isn't there yet. With the factory off, only `/sdlc:setup tune` is named.
- Read-only but for its report, as now: no new state, cache or record.
- The factory's tune never edits `.sdlc/config.toml` and never imports `sdlc.py`: it reads core's
  figures only by running `sdlc.py tune` through the `sdlc.py` it already finds (`sdlc-path`), or
  through copies of core's parsing pinned by tests, as the factory reads core's files today.

## Open questions

- Which figures the process pass weighs against a setting: those its own counts (`metrics`, the
  gate and stop figures) already hold, or a cut of `sdlc.py tune`'s keys added to its counts?
- Does the factory's tune name `/sdlc:setup tune` whenever those core keys have figures, or only
  when a figure argues against its value (the same judgment as the retrospective's)?
- Is "argues against a setting" the pass's judgment, said as a finding with its figure, or a fixed
  rule the script computes (a key whose figures cross a bound)? The script's `tune` proposes and
  scores nothing today.

## Approach

In `skills/retro/SKILL.md`, the process pass (Step 2, 3) gains a bullet: a figure from its counts
that argues against a setting's value (the key, its value and the figure) is a finding whose
disposition is tune, named as `/sdlc:setup tune` for a `.sdlc/config.toml` key and
`/sdlc-factory:tune` for a `.sdlc/factory.toml` key, never a seed and never a proposed value. Step 7
gains an end line, as its others are worded: `<n> setting(s) the figures argue against: run
/sdlc:setup tune` (and `/sdlc-factory:tune`), only when the pass found one. Prefer the figures the
retro's counts already carry; add a field to `retro.py`'s counts only where a setting's figure is
missing, so the pass never reads tune's whole output. `tests/test_skills.py` pins the bullet and the
line. In the factory's tune, the report's end gains the pointer: `factory.py tune` reports which
core keys `sdlc.py tune` holds figures for (read through `sdlc-path`), and the skill names
`/sdlc:setup tune` with them; the factory's tune tests pin it, and that it still never writes
`.sdlc/config.toml`.
