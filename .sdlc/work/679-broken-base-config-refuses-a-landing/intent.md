---
id: 679
slug: broken-base-config-refuses-a-landing
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-29T23:47Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-3
depends_on:
serves: none
origin: self
fixes: [2026-12-30-3]
---

# 679 — A base config that won't parse refuses, never lands locally

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Close decides between a local landing and a pull request from `[git] land` in the base branch's
committed config. `_config_at()` returns None both when the ref is missing and when its
`.sdlc/config.toml` won't parse, and `closing._through_pr()` reads None as `local`
(`land = at["git"]["land"] if at else "local"`). So on a repo set to `land = "pr"`, a config with
a TOML error on the base branch lets anyone land with a plain local close, the one thing the key
is there to stop.

`sdlc._base_land()` has the same fallback (`at["git"]["land"] if at else LAND_MODES[0]`). Release,
publish's tag rule, the retrospective's commit, setup's commit, the register move and
`closing._drops_apart()` read it, so each takes its local route on the same broken config.

Found by a research pass on 2026-12-30, by reading the code; nobody has hit it.

## Outcome

- With a base branch whose committed `.sdlc/config.toml` won't parse, `sdlc.py close` (and
  `close --check`) refuses before any write, naming the base branch and that its config won't
  parse, and what to do: fix it, commit it, and run again.
- The same holds for each command that reads `_base_land()` to choose its route: release,
  `retro-commit`, `setup-commit` and the register move refuse, and none takes its local route.
  A reader that only reports (publish's tag rule, `_drops_apart()`) never answers "local" from an
  unparsable config without the command refusing.
- A base branch with no `.sdlc/config.toml` at all still reads as the defaults, `land = "local"`,
  as today.
- A test for each: a scratch repo whose base holds `land = "pr"` and then a commit that breaks the
  TOML, where close and release refuse and nothing is merged, committed or pushed.

## Adds or removes

It adds one refusal, in place of a silent fallback: the reading of the base branch's `land` tells
"no config" from "a config that won't parse". Removing the fallback alone wouldn't do, since a
missing config must stay the defaults. No key, flag or file is added.

## Affected

- **Area:** how a landing chooses its route: `scripts/closing.py` and `scripts/sdlc.py`.
- **Files & components:** `closing._through_pr()`, `sdlc._base_land()` and its callers
  (`cmd_release`, the tag rule near it, `cmd_register_move`, `cmd_setup_commit`,
  `retro.cmd_retro_commit`, `closing._drops_apart()`), `sdlc._config_at()` only if the two cases
  are told apart there; `tests/test_pull_request.py`, `tests/test_release_pull_request.py`,
  `tests/test_record_pull_request.py`.
- **Downstream:** every host that sets `land = "pr"`. A host on `local` with a broken committed
  config now gets a refusal at close where it used to land: that is the point, and its `status`
  already says the config won't parse.
- **Contracts:** AGENTS.md's *Landing through a pull request* (`_through_pr()`, "read as the
  deploy is") and *Closing* (`_config_at()`); every git step refuses rather than loses.

## Constraints

- A ref with no config stays the defaults: `tests/test_adoption.py`'s bare repo must still close.
- The other readers of `_config_at()` (the cleanup, the deploy, the gate's command, the cases) keep
  their own handling of None; this change is about `land` alone.
- The refusal comes before close's first write, and a rerun after the config is fixed goes on as
  usual. A change already proposed (`PROPOSALS` holds it) still finishes through its pull request.
- The factory's copy of the reading (`landing.through_pr()`) is checked and kept in step if it has
  the same fallback, with the test that pins the copies.

## Open questions

None.

## Approach

Tell the two cases apart where the base's `land` is read. One way: a small reader beside
`_config_at()` that returns the config, or a refusal string when the ref exists and its config
won't parse; `_base_land()` and `_through_pr()` use it. In `_through_pr()` an unparsable config
appends a refusal and returns True, as an unknown `land` value does today, so close stops in
`_close_pr()`'s refusals before any write. Each `_base_land()` caller that chooses a route adds the
refusal to its own list (`cmd_release` already refuses a working-tree config that won't parse;
this is the committed one). Write the tests first: break the committed TOML on a `pr` repo and
assert close, `close --check`, release and one record command refuse and move nothing. Then check
`plugins/factory/scripts/landing.py`'s `through_pr()` for the same fallback and fix it the same
way if it has it.
