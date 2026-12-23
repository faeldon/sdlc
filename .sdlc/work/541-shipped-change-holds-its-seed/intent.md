---
id: 541
slug: shipped-change-holds-its-seed
tier: 1
impact: patch
stage: shipped
created: 2026-12-23
opened: 2026-12-23T11:58Z
updated: 2026-12-23
shipped: 2026-12-23
idea: 2026-12-23-14
depends_on: []
serves: [O2]
origin: self
fixes: [2026-12-23-14]
---

# 541 — A seed whose change is shipped but not closed still reads as being built

## Problem

`next_up()` in `scripts/sdlc.py` counts a seed as taken only when a change it is given names it on
its `idea:` or `fixes:` line. All three of its callers give it `analyze()`'s `open` list: `status`
(`cli_status()`, both the text report and `--json`) and the board's register (`board.py`'s
`register()`). That list leaves out every change whose stage is in `STAGE_LIFECYCLE["closes"]`,
which is `shipped` as well as `dropped`. So a change that has shipped but not closed frees its
seed. That covers a change waiting on `/sdlc:close`, a change a landing train put back, and a
change in a train between its commit and its close. The seed is then listed under Next up as ready
(or `next in series`) with `/sdlc-factory:build <id>` beside it.

Following that command would open a second change for work already shipped. The seed path's own
refusal ("an open change already takes it") and `/sdlc:intent <id>` read the same standing from
`status --json`'s `next_up.seeds`, so neither stops it. The nits a shipped change takes in on its
`Nits taken in:` line are freed the same way.

Met on 2026-12-23 with two seeds: 2026-12-22-14, while 535 was put back by a train, and
2026-12-22-15, while 534 was in its train. The register said to build 2026-12-23-9 again while 538
was landing.

## Outcome

- A change at `stage: shipped`, not yet closed, holds every seed its `idea:` or `fixes:` line
  names, and every nit it takes in, exactly as an open change does. The seed's state is
  `building`. It isn't listed under Next up's ready groups, and it is counted in `N being built`
  with the change beside it in `status --all`. `startable` leaves it out, and so does the board's
  Seeds count.
- A dropped change still frees its seeds, as today: close removes it and the seed stays in the
  register for someone to build.
- An `After:` seed taken by a shipped change counts as taken. A seed that waits on it stays
  `waiting` until that change's `Close` commit lands, as it would for an open change.
- `status`, `status --json` and the board agree, because the rule lives in one place.
- A test in `tests/test_sdlc.py` puts a change at `stage: shipped` whose `idea:` names a seed, and
  checks `next_up()`'s standing for that seed is `building` and its row is in no ready group. The
  test fails on today's code. A second test, the same with `stage: dropped`, checks the seed is
  still ready.
- **Moves O2:** a seed whose work has shipped is never offered for a second change.

## Adds or removes

It widens what holds a seed from the open changes to the open and shipped ones, in one place. It
adds no key, refusal or reader. The `dropped` exclusion already in `next_up()` (its `live` set)
keeps doing what it does. Nothing underneath would do instead: `open` must keep leaving shipped
changes out, because everything else that reads it (the columns, `Needs you`, `closing`) means
the changes still being built.

## Affected

- **Area:** the register's ranking (Next up), which `status`, `status --json`, the board, the
  factory's seed path, `/sdlc:intent <id>` and autopilot's candidates all read.
- **Files & components:** `scripts/sdlc.py` (`next_up()` and the list its three callers pass it,
  or `analyze()` giving that list once), `scripts/board.py` (`register()`), `tests/test_sdlc.py`,
  and `tests/test_board.py` if the board's call changes.
- **Downstream:** every host's `status` and board. A host with a change waiting on close sees its
  seed under `N being built` instead of ready.
- **Contracts:** AGENTS.md's *The register* (`inbox_entries()`) and *The board*. The board's
  register is still one `next_up()` call, never ranked again.

## Constraints

- `analyze()`'s `open` keeps its meaning: no change to the columns, `Needs you`, `closing` or
  anything else that reads it.
- The board and `status` still make one `next_up()` call each, on the same list.
- AGENTS.md's `## Architecture` section is at its 400-line cap, so the change adds no net lines
  there.

## Open questions

- Should a shipped change's seed show beside it with a word saying it is waiting on its close (`—
  535, shipped`), or as any change being built? The Approach shows it as being built, with no new
  wording.

## Approach

Give `next_up()` the changes that hold seeds, the open ones and those at `stage: shipped`, from
one place. That place is either a list `analyze()` returns beside `open` (such as `holding`: every
change whose stage isn't `dropped`), or a helper the three callers share. `status` text, `status
--json` and the board's `register()` then pass that list. Inside `next_up()`, the `live` set
already leaves a dropped change out of `taker` and the nit claims; keep it, so passing a dropped
change by mistake still frees its seed. Say in `next_up()`'s docstring that a shipped change holds
its seeds until close. Add the two `tests/test_sdlc.py` cases from the Outcome, with a shipped
change in a worktree as `analyze()` finds it, and run the board's register test to confirm its
count leaves the seed out.
