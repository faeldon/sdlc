---
id: 561
slug: setup-tunes-settings-from-history
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T15:41Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-29
depends_on:
serves: [O5]
origin: self
---

# 561 — Setup tunes a host's sdlc settings from what its history shows

## Problem

A host sets its `.sdlc/config.toml` once, at setup, from what its task files suggest, and nothing afterwards says whether those settings still fit how its changes actually run. The keys that make changes faster exist (`commands.round_check` with `commands.land_rest`, `retro.test_times`, the `[review]` lists that decide depth, `[machine] slots`), and the figures that would show which one matters are already recorded: gate seconds and waits in each change's records and on its `Close` trailers, the machine history's measured fit, the retrospective's `metrics`, `spend` and `tests` blocks. Nothing joins the two. On 2026-12-24 another repo's factory supervisor, whose builds took two to three hours, had to work out by hand which of `land_rest`, `SDLC_CPUS`, `[machine] slots` and measured fit were its levers, and found that a whole-suite gate, run again at every landing, was the biggest single cost while `land_rest` sat unset. Often what a key needs is code in the host first (a test split for `round_check`, a test command that reads `SDLC_CPUS`), which no setup run proposes either.

## Outcome

- `sdlc.py tune`, read-only, prints each config key setup knows (`CONFIG_KEYS`) with its value, its default, and the figures from the host's own history that bear on it, each with its `n`, and `unmeasured` with why where no record holds one (a builder's own check runs, per-command slot waits): never a guess.
- `/sdlc:setup tune` reads that, and with a short prompt that gives the goal (changes done faster without weakening review) proposes three kinds of change: a config edit that works on its own, shown as a diff and committed by `setup-commit` behind setup's one question; a change to the host's code, filed as a seed in the host's register, carrying any config key that only works once that code exists, so the two land together; and a gap in the plugin itself, through `/sdlc:bug`'s upstream path.
- With nothing worth changing, it says so and writes nothing.
- **Moves O5:** agent minutes and gate time per change fall in hosts that run it, since each lever is named against its own figures.

## Adds or removes

It adds one read-only command and one argument of setup. The figures it prints are the retrospective's and the records' own, read through the readers that already parse them (`retro()`'s blocks, `run_records.py`), never a second parser. The alternative, a prompt alone telling the model where to look, was turned down: gathering the figures is the same every run, so it belongs in the script, and prose that tells the model what to read is what the simple-harness direction cuts.

## Affected

- **Area:** setup and the script's read-only commands.
- **Files & components:** `scripts/sdlc.py` (a `tune` command, `CONFIG_KEYS`' descriptions, `READ_ONLY` and `ALLOW_RULES`), `scripts/retro.py` (the figures it already computes, reached for tune), `skills/setup/SKILL.md` and a side file for the `tune` argument, `docs/REFERENCE.md`, `docs/FEATURES.md`, `tests/`.
- **Downstream:** every host that reruns setup; the register, which gets the seeds tune proposes; the setup-commit path, which commits the config edits.
- **Contracts:** setup's WAIT (what its one yes approves); `setup_writable()`, which never commits under `work_rel()`, so the seeds go through `inbox-commit`; `READ_ONLY` (a command there runs with no prompt, so `tune` must run no host command and reach no network); mechanism vs. policy, since a proposal is the host's to take; nothing about a host is ever named in the plugin's repo.

## Constraints

- `tune` writes nothing and runs no host command: `retro.evidence`, `retro.indicators` and `retro.test_times` run only in `retro`, so tune reads their last results from the last retrospective's report or says `unmeasured`.
- Setup never edits a host's code: a code change is only ever a seed.
- A config key that depends on host code never reaches `setup-commit` ahead of that code.
- Nothing weakens review to win speed without the person seeing it: a proposal that would lighten a review (shrinking `[review] sensitive`, say) is shown as such.

## Open questions

- ~~Does the yes that commits the config edits also file the seeds (setup-commit for the config, then inbox-commit for the register, as two commits), or are the seeds handed to `/sdlc:idea` to file?~~ Resolved: the one yes files them, seeds first by `inbox-commit`, then the config by `setup-commit`, two commits (spec R17, R18).
- ~~Which figures does `tune` print in its first version, and which wait for later: the factory's are 2026-12-24-30's, but a hand-built change's gate seconds and stops are core's.~~ Resolved: the spec's Design table, the hand gate's seconds included; the factory's settings and machine history wait for 2026-12-24-30 (spec R3, R4, R9).
- Should `retro` or `status` nudge to run it when its figures cross a line (gates waiting past an hour, `round_check` set without `land_rest`), and which line?
