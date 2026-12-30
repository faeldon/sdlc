---
id: 705
slug: this-repo-lands-through-pull-requests
tier: 1
impact: none
stage: shipped
created: 2026-12-30
opened: 2026-12-30T06:34Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-31
depends_on:
serves: [O3]
origin: self
---

# 705 — This repo lands through pull requests, with a direct landing for its admin

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

This repo's `.sdlc/config.toml` sets `[git] land = "local"`, so every change here lands by a local
fast-forward and nothing here has ever gone through a pull request. Landing through a pull request
(536, 555), a direct landing beside it (682, 686) and the remote reads that keep a local base in
step (681, 683, 685) were all built here and proven only against fakes: each left a check only a
person can run on a real repo with `land = "pr"`. The repo's owner wants to try pull requests on
some of the next seeds while still landing directly on others.

## Outcome

`sdlc.py config` in this repo prints `git.land` as `pr` and `git.direct` as `admin`, read from the
base branch. From the change after this one, `sdlc.py close <NNN> --check` words its question for a
pull request and, for the admin account, also offers `yes, land it directly`; the factory's
landing question offers `yes, land directly` the same way. `sdlc.py pr-check` reports `land` as
`pr`, `direct` as `admin` and no unmet prerequisite. The gate passes.

## Adds or removes

It adds one key, `direct = "admin"`, and changes one value, `land`, in this repo's own config. No
code, rule, check or refusal is added: the mechanism is already there, and nothing underneath
could be removed to get the same effect.

## Affected

- **Area:** this repo's own setup.
- **Files & components:** `.sdlc/config.toml`, its `[git]` section and the comment above `land`;
  `.sdlc/setup.json` if `sdlc.py record` says it moved; any context doc that says this repo lands
  locally (`docs/CONTRIBUTING.md`, *When a change lands*, `.sdlc/SDLC.md`), only where it would
  now be false.
- **Downstream:** every later change, release, retrospective, setup refresh and factory tune in
  this repo, which read `land` from the base branch. Hosts are not touched: the key is this
  repo's own.
- **Contracts:** AGENTS.md, *Landing through a pull request* and *Only the named steps push*: no
  code changes, so neither moves. `land` is read from the base branch, so this change itself
  lands the local way.

## Constraints

- No change to any script, skill, default or guide: a host's defaults stay as they are.
- `direct` is one of `admin`, `maintain` or `write`; `admin` is the role the owner's account holds.
- The comment above `land` says when and why it changed, and names no agent.
- The tests that read this repo's own config still pass.

## Open questions

- Releases, retrospectives, setup refreshes and factory tunes go through a pull request under
  `pr`, with no direct answer. Is that acceptable for the test? Recommended: yes, and a seed if it
  proves slow.

## Approach

Edit `.sdlc/config.toml`'s `[git]` section: `land = "pr"`, a new `direct = "admin"` line, and the
comment reworded to say the landing question was answered `local` at setup on 2026-12-28 and
changed on 2026-12-30 to try pull requests beside direct landings. Run `sdlc.py record` from the
change's checkout if `sdlc.py drift` reports anything, and correct any sentence in the context
docs that says this repo lands only locally. The check is `sdlc.py config` and `sdlc.py pr-check`
printing the new values, and the gate.

- **Moves O3:** nothing yet: the stops a pull-request landing adds or saves are read once changes
  land that way.
