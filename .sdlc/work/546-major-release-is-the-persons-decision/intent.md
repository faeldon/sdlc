---
id: 546
slug: major-release-is-the-persons-decision
tier: 2
impact: major
stage: shipped
created: 2026-12-24
opened: 2026-12-23T23:06Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-23-24
depends_on:
serves: [O4]
origin: self
---

# 546 — A major release is the person's decision, never added up from changes

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A change's `impact: major`, settled at ship, means the person holding the last release "has to
change what they do: something renamed, removed or moved". `next_version()` in `scripts/sdlc.py`
takes the highest impact of the batch as the bump, so one such change makes the whole release a
major one, and `release_due()` makes the release due on it alone. On 2026-12-23 that happened for
real: 517 retired the `sdlc-factory:spec` skill, so the 35 changes since 2.1.0 added up to a
proposed 3.0.0. The person released them as 2.2.0 with `--version`, because to them a major
version marks a release that changes what the product is: a new direction, or a significant body
of capability that changes how it is used. One feature retired, or one introduced, isn't that.

The projects the person looked at agree. EffVer, which JAX, Zarr-Python and Matplotlib adopted,
reserves a major for epochal changes and says a major just to signify removing code makes no
sense; Django breaks a few documented things in each feature release and removes deprecated
features only at an `X.0` it schedules. The plugin itself already makes one major a person's
decision: below 1.0 a `major` is released as `minor`, "since 1.0.0 is its own decision".

The signal a breaking change gives is still worth keeping: a removed skill shouldn't hide among
35 lines of release notes. What is wrong is the name `major`, which says the change decides the
version, and the arithmetic that follows from it.

## Outcome

- A change's impact is one of `breaking`, `minor`, `patch` or `none`, `breaking` meaning what
  `major` means today. `/sdlc:ship`, `sdlc.py ship` and the factory's landing propose and accept
  it; a change shipped with `impact: major` before this one is read as `breaking` wherever
  history is read (`unreleased`, release notes, `retro`, metrics).
- `sdlc.py release --check` on a batch holding a `breaking` change proposes a minor bump, never a
  major, and its notes list each breaking change first, under a heading of its own.
- A major version is made only when the person names it (`/sdlc:release X.0.0`, `--version`),
  1.0.0 included. `release --check` shows the direction doc's *Next major release* beside the
  version it proposes, so the person sees what the last retrospective planned before answering.
- The process guide's impact table, REFERENCE.md's *Releases*, the direction template's *Next
  major release* prompt and the ship and release skills say so, in one place each.
- **Moves O4:** a major release names the direction a retrospective set, rather than the largest
  impact any one change happened to carry.

## Adds or removes

It removes the computed major bump and the below-1.0 special case in `next_version()`, which this
makes general. It renames one impact value and adds a reading of the old one from history, one
notes heading for breaking changes, and the direction doc's *Next major release* text in
`release --check`'s output. Removing the `major` value outright and keeping no signal would hide a
removal like 517's inside a minor release, which is why the change keeps it under a new name.

## Affected

- **Area:** the release loop and the impact a change settles at ship.
- **Files & components:** `scripts/sdlc.py` (`IMPACTS`, `BUMPS`, `next_version()`,
  `release_due()`, `release_notes()`, ship's impact check, release's `--check`), `scripts/retro.py`
  and `scripts/metrics.py` where they read an impact, the factory's landing signal
  (`plugins/factory/scripts/`, `impact: major`), `skills/ship/SKILL.md`, `skills/release/SKILL.md`,
  `plugins/factory/skills/land/SKILL.md`, `plugins/factory/README.md`, `guide/process.md`,
  `docs/REFERENCE.md`, `templates/direction.md`, and their tests.
- **Downstream:** every host. Each host's history holds `impact: major` lines, its retrospectives
  count impacts, and its next release is proposed by this arithmetic. A host's `.sdlc/setup.json`
  records the template it was given, so `templates/direction.md`'s prompt reaches it through
  `/sdlc:setup`.
- **Contracts:** frontmatter values read as text; `impact:` is a frontmatter key whose meaning a
  host's history holds (always Tier 2 by the process doc); `RETIRED_KEYS` and `TEMPLATE_READS`
  when the script reads a new heading; the release's `_release_refusals()`; the metrics trailer
  contract, extended never redefined.

## Constraints

- A host's history is never rewritten: `impact: major` in an old commit stays as written, and is
  read as `breaking` for good, a path kept for history, not a shim.
- The release question still lets the person pick any version greater than the current one.
- A breaking change still reaches the release's notes and the retro's counts as itself, never
  folded into `minor`.

## Open questions

- ~~Should a `breaking` change alone still make a release due, as a `major` does today, or count
  only towards `release.due_after_changes`?~~ Resolved: it alone makes a release due, and counts
  towards `due_after_changes` too (spec R8).
- ~~Does `sdlc.py ship` refuse a new `impact: major`, naming `breaking`, or accept it as an
  alias?~~ Resolved: it refuses, naming `breaking`; `major` is read only from history (spec R4).
- ~~Should a host be able to keep strict SemVer, where `breaking` raises the major version (a
  `[release]` key), or not until a host asks?~~ Resolved: not until a host asks; `--version`
  already lets one (spec, Alternatives rejected).
- ~~Retro is due "after any major release": does that stay, now that a major is the person's
  milestone?~~ Resolved: it stays, and a `breaking` change in a minor release doesn't make one due
  (spec R9).
