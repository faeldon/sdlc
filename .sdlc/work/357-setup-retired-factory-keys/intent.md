---
id: 357
slug: setup-retired-factory-keys
tier: 2
impact: minor
stage: shipped
created: 2026-12-13
opened: 2026-12-13T10:14Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-13-12
depends_on:
serves: [O1]
origin: self
---

# 357 — Setup proposes removing a factory key the plugin has retired

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`/sdlc:setup`'s drift check (`drift()` in `scripts/sdlc.py`, with `RETIRED_KEYS`) reads only a
host's `.sdlc/config.toml`, so a host's `.sdlc/factory.toml` is never checked. Since 355 landed, a
host that still sets `gate_jobs` only sees a deprecation warning from `factory.py config` and
`start` (`_machine()` in `plugins/factory/scripts/factory.py`), and setup never offers to remove
the line. Once the `gate-jobs` shim is removed in 1.16.0 (`.sdlc/deprecations.toml`), the setting
is silently no longer read, and a host that never looked at a factory warning finds out only when
its gates behave differently.

The factory's warning also names neither the file nor the line to edit, so a host that doesn't run
setup is told the key is deprecated without being told what to change.

## Outcome

- `/sdlc:setup` reads the base branch's `.sdlc/factory.toml` as well as `.sdlc/config.toml`, and
  for each deprecated or retired factory key it holds (`gate_jobs` first) shows the line, what
  replaces it (`[machine] slots`, or nothing when the default fits) and the release that stops
  reading it, and removes it behind setup's own question. Nothing else in `factory.toml` is
  touched.
- A host with no `.sdlc/factory.toml`, or one setting no such key, sees nothing new.
- The factory's deprecation warning names the file and the key's line to edit, so a host that
  doesn't run setup still knows what to change.
- Tests cover: a host's `factory.toml` with `gate_jobs` reported by `drift` and removed by setup's
  draft; one without it reporting nothing; a change's own `factory.toml` never read in place of the
  base branch's; the factory's warning naming the file and line.
- **Moves O1:** a host set up before 355 stays set up across the release that retires `gate_jobs`,
  without editing a file the plugin wrote by hand.

## Affected

- **Area:** setup's drift check (core) and the factory's config warning.
- **Files & components:** `scripts/sdlc.py` (`drift()`, `RETIRED_KEYS` or a factory list beside
  it), `skills/setup/SKILL.md` and `skills/setup/drafts.md`, `plugins/factory/scripts/factory.py`
  (`_machine()`'s warning), their tests, `docs/REFERENCE.md` (*After an update*).
- **Downstream:** every host with the factory enabled that runs `/sdlc:setup` after an update.
- **Contracts:** a skill's WAIT (setup's yes now also covers removing a factory key); `factory.py`
  never imports `sdlc.py`, and core reads the factory's files only through pinned copies; settings
  are read from the base branch, never the change's checkout.

## Constraints

- Core never imports `factory.py`: what counts as a retired factory key is a list core holds (or
  reads), pinned against the factory's own by a test.
- Setup removes a line only after its one question's yes, and never rewrites any other part of
  `factory.toml`, comments included.

## Open questions

- ~~Should setup check `factory.toml` only when the factory is enabled (`factory_enabled()`), or
  whenever the file exists?~~ Resolved: whenever the base branch's file exists (spec, Alternatives
  rejected).
- ~~Does a deprecated key (still read, as `gate_jobs` is until 1.16.0) go in `drift`'s `report` and
  a retired one (no longer read) in `breaking`, as `.sdlc/config.toml`'s keys do?~~ Resolved: yes,
  by the running version against the key's `until` (spec R2, R3).
