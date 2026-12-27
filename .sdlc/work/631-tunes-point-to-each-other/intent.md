---
id: 631
slug: tunes-point-to-each-other
tier: 1
impact: minor
stage: shipped
created: 2026-12-27
opened: 2026-12-27T09:20Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-17
depends_on:
serves: [O4]
origin: self
---

# 631 — The factory's tune and the retrospective point to each other's tune

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

625 made the retrospective point to `/sdlc:setup tune` when its figures argue against a
`.sdlc/config.toml` setting, and left the factory's half undone, since `/sdlc-factory:tune` (616)
wasn't on its base (625's D1, carried as seed 2026-12-27-17). Two pointers are still missing:

- `/sdlc-factory:tune` lists only `.sdlc/factory.toml`'s keys. The core keys that most decide how
  a factory run goes (`commands.check` and `commands.round_check`, the gate every round waits on;
  `commands.land_rest`, what a landing's gate runs; `review.sensitive`, which sets the review's
  depth) are `/sdlc:setup tune`'s, and `sdlc.py tune` holds figures for each of them on this repo
  today (9, 3, 4 and 2 rows). A person who runs only the factory's tune never hears they exist.
- The retrospective's process pass (`skills/retro/SKILL.md`, Step 2) names a tune only for a
  `.sdlc/config.toml` key, and its end line names only `/sdlc:setup tune`. Its counts already hold
  figures that bear on `.sdlc/factory.toml` keys (`pipeline`'s slot waits, base moves, ejections
  and share of runs at full depth), but a finding about one has no tune to name.

## Outcome

- `factory.py tune` reports, for each of `commands.check`, `commands.round_check`,
  `commands.land_rest` and `review.sensitive`, the figures `sdlc.py tune` holds for it, read by
  running that `sdlc.py tune` through `sdlc_path()`, or null with a `why` when it can't be run or
  read. It never imports `sdlc.py` and never reads or writes `.sdlc/config.toml` itself.
- `/sdlc-factory:tune`'s report ends by naming `/sdlc:setup tune` and the core keys among those
  four that have a measured figure (not `unmeasured`, not `few`), on the no-edit path too; with
  none, or with the core figures null, it names nothing.
- The retrospective's process pass treats a figure its counts already hold that argues against a
  `.sdlc/factory.toml` value as a tune finding, disposition `/sdlc-factory:tune`, only where the
  factory is in play; its end line names `/sdlc-factory:tune`, `/sdlc:setup tune` or both, by the
  files the findings' keys live in. A retrospective with none ends with no such line, as now.
- Each tune still edits only its own file, and neither the retrospective nor either tune runs the
  other's tune.

## Adds or removes

It adds one field to `factory.py tune`'s output, one end line to the factory's tune skill, and
widens the retrospective's tune bullet and end line to the factory's file. It's a prescription
(prose telling the model to name a command), and no fact would do instead: the two tunes cover
disjoint files, nothing in either's output says the other exists, and a person tuning the factory
is the one who most needs the core keys that set a round's speed. Merging the two tunes into one
was turned down: each edits one file through its own question, and the factory stays optional.
Having the factory's skill run `sdlc.py tune` itself was turned down too: a factory skill calls
only `factory.py`, so the read goes through `factory.py tune`.

## Affected

- **Area:** the factory's tune and the retrospective's process pass.
- **Files & components:** `plugins/factory/scripts/tuning.py` (the core read and its field, and
  its docstring's "Read-only" line, which gains the one `sdlc.py tune` run),
  `plugins/factory/scripts/factory.py` if `cmd_tune()` passes the path, `plugins/factory/skills/tune/SKILL.md`
  (the end line), `skills/retro/SKILL.md` (Step 2's settings bullet, Step 3's Tune disposition,
  Step 7's end line), `tests/test_factory_tune.py`, `tests/test_skills.py`, the factory README's
  *Mechanism* or tune section where it says what `tune` reads.
- **Downstream:** every factory host's tune report and every host's retrospective report; nothing
  either commits changes.
- **Contracts:** the factory never imports `sdlc.py` and reads core only through its files or by
  running the `sdlc.py` `sdlc_path()` finds (AGENTS.md, *The factory*); a factory skill's every
  script call is `factory.py` (`tests/test_skills.py`); `tuning.py` stays read-only, no agent, no
  host command, no network; the retrospective writes nothing but its report and proposes no value.

## Constraints

- `factory.py tune` runs `sdlc.py tune` at most once a call, and a failure there (no `sdlc`, another
  version, output that won't parse) never fails the factory's tune: its own keys print as today.
- The retrospective reads no tune output: only the figures its counts already carry, and a small
  `n` argues against nothing, as 625 set for the core keys.
- No new nudge, counter or question in `status`, and no new command.

## Open questions

- Should the factory's pointer fire whenever those four keys have measured figures (as the seed
  says), or only when a figure argues against the value, the retrospective's judgment? The seed's
  rule is a fact the script can decide; the second is the skill's judgment, which 616's tune leaves
  to the skill for its own keys.

## Approach

In `tuning.py`, a `core` part: run the `sdlc.py` that `factory.sdlc_path()` gives, `tune`, once,
with `child_env()`, read its JSON, and keep the four keys' `figures` as they are (named by
`CORE_TUNE_KEYS`, a tuple); on any failure, `core` is null and `core_why` says which. Report it
beside `keys`. In the factory's tune skill, Step 4 (and the no-edit stop in Step 1) ends with
`<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.` when
`core` lists any key with a measured row, naming those keys; Step 0 names `core` beside the other
fields. In `skills/retro/SKILL.md`, Step 2's settings bullet gains the factory's keys from the
counts it already holds (slot waits against `machine.slots`, base moves against `land.moves`,
ejections and train sizes against `land.batch`, the share at full depth against `rounds` and
`[light]`), disposition `/sdlc-factory:tune`, only when `prose.factory_skills` is present; Step 3's
Tune disposition names whichever tune owns the key; Step 7's end line names the tunes the
findings need. `tests/test_factory_tune.py` pins `core` (four keys, figures copied, null with a
`why` when `sdlc.py` can't be found or its output won't parse, and no write to `.sdlc/config.toml`);
`tests/test_skills.py` pins the factory skill's end line with its condition and the
retrospective's widened bullet and end line.
