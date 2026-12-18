---
id: 437
slug: release-units
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T04:19Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-9
depends_on:
serves: [O3]
origin: self
---

# 437 — Release units, each with its own paths and version

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The person wants to create a repo that holds several libraries, mostly Claude skills, each released
on its own version: each library or skill tracks its own version. `/sdlc:release` can't serve it.
It keeps one version per repo:

- `release.version_files` must all agree (`read_versions()`);
- there is one `release.tag` pattern (`_release_tag()`), and the newest tag is the one boundary;
- `unreleased()` takes every change `closed_changes()` finds since that one tag and adds their
  impacts into a single bump (`next_version()`);
- `release_due()`, `status`'s *Unreleased* and *Release due*, the changelog, `publish` and the
  shims in `.sdlc/deprecations.toml` (`shims_due()`) all follow that one version.

So such a repo either leaves release off and bumps each skill's version by hand inside its change
(losing the derived bump, the changelog, the tag and the due nudge, most of what release is for),
or splits into one repo per skill (losing the shared process docs and the changes that cross
skills).

## Outcome

- `[release]` may hold a list of units, each with a `name`, `paths`, `version_files`, `tag` (such
  as `{name}/v{version}`) and `changelog`, and the keys `after_bump`, `prepare` and `publish`
  where a unit needs its own.
- A landed change belongs to every unit whose `paths` its landed diff touches, read from history
  (the change's commits on the base branch's first-parent line), so a change needs no new
  frontmatter and the person never names its units. Its one `impact:` applies to each unit it
  touches.
- Each unit has its own boundary (its newest tag), its own bump, its own release-due rule and its
  own changelog section. `status` names each unit that is due, and what is unreleased per unit.
- `/sdlc:release` bumps every due unit in one release commit, with one tag per unit, behind its one
  question, which names each unit, its version and its tag; `/sdlc:release <unit>` releases that
  unit alone. `/sdlc:publish` pushes and runs each released unit's `publish`.
- A repo with no units is one implicit unit with `paths = ["."]`, reading today's keys: every host
  that exists today sees exactly what it sees now, and no migration or setup drift.
- Refusals: setup and `release` refuse two units whose tag patterns could match one another's
  tags, a unit with no `version_files`, and two units sharing a version file. A landed change that
  touches no unit's paths is listed in `status` as releasing nothing, never dropped silently.
- A shim in `.sdlc/deprecations.toml` gains a `unit =` key once units exist; one without it, in a
  repo with units, is a problem `release` names.
- Tests cover each of these, `docs/REFERENCE.md`'s *Releases* says how units work, and
  `./check.sh` passes with `sdlc.py drift` reporting nothing here.
- **Moves O3:** a repo of separately versioned skills releases each from its own history, with no
  version bumped and no tag typed by hand.

## Adds or removes

It adds the units list to `[release]` and makes the release code per unit: the version read, the
tag boundary, the bump, the due rule, the changelog and the shims. Nothing underneath can be removed
instead: the single version is kept as the one-unit case rather than replaced, so today's keys and
behaviour stay. It removes nothing.

## Affected

- **Area:** release and publish (core script and skills), `status`, setup.
- **Files & components:** `scripts/sdlc.py` (`read_versions()`, `_release_tag()`, `unreleased()`,
  `closed_changes()` boundaries, `next_version()` callers, `release_due()`, `cmd_release()`,
  `cmd_publish()`, `_release_tags()`, `shims_due()`, `deprecations()`, `load_config()` for the new
  key, the *Unreleased* and *Release due* status sections), `skills/release/SKILL.md`,
  `skills/publish/SKILL.md`, setup's drafts where they offer release keys, `templates/changelog.md`
  if a unit's section needs its name, `docs/REFERENCE.md` (*Releases*), `docs/FEATURES.md`,
  `docs/PROCESS.md`, and tests.
- **Downstream:** every host that releases. A host with no units must see no change at all.
- **Contracts:** `[release]`'s meaning (a config key added: `RETIRED_KEYS` untouched, drift
  unaffected for hosts without units); `_release_refusals()`, which keeps the release commit to
  the files release changed; only the named steps push (`_push()` via `_push_plan()`, tags
  included); never write `main` into a git call; the release and publish WAITs, each still one
  question; nothing public names a host.

## Constraints

- One question per release and per publish, however many units it covers.
- A release commit still holds only what release changed: the units' version files, changelogs and
  what `after_bump` regenerates, never unrelated work.
- No new frontmatter on a change: which units it belongs to comes from history alone.
- Works the same on Windows (`tests/test_windows.py`).

## Open questions

- ~~Is a change's unit set read from its landed commit's diff, or from the paths its folder's
  snapshot lists?~~ Resolved: the landed diff, from `_change_base()` to the change's commit (spec R4).
- ~~Should an intent be able to override the impact per unit, now or only once a host needs
  it?~~ Resolved: not now; each change's one `impact:` applies to every unit it touches.
- Does `/sdlc:release` with no argument release every due unit, or ask which?
- ~~Where does a unit's changelog section go when several units share one changelog file?~~
  Resolved: one section per unit after the marker, in config order, `{{version}}` rendered as
  `<name> <version>` (spec R8).
