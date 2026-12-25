---
id: 572
slug: landing-gate-runs-remote
tier: 2
impact: minor
stage: shipped
created: 2026-12-25
opened: 2026-12-25T10:26Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-17
depends_on:
serves: [O5]
origin: self
---

# 572 — A landing gate that runs on GitHub

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every landing train's tip is gated by `gate --land`, which runs the base branch's `[commands] check`
on this machine at a gate's share of the pool. In this repo that is the full `./check.sh`: 10 of 18
slots for nine to ten minutes (561's landing gate on 2026-12-25 took 566s), while builders and
their round gates wait on the cores. `.sdlc/config.toml` says so on purpose: "every landing runs
`check` in full on this machine", since `round_remote` (565, 567) runs on Linux alone and there is
no `land_rest`, so no round gate is ever reused at a landing. A red tip's bisect
(`bisect_check`, `./check.sh --failed`) runs here too.

The round gate already runs off the machine, on GitHub Actions on the private gate mirror, holding
one core here while it waits, with exit 75 falling back to the local command. The landing gate,
the longest run the factory makes, has no remote form at all. The person asked on 2026-12-25 that
"the test on the tip that runs the full gate as well as the long check should be run through the
github", and chose, of the shapes shown, the whole landing gate on GitHub's Linux runners.

## Outcome

- A base branch can name a remote form of its landing gate, a `[commands]` key beside `check` (say
  `land_remote`), and this repo names `./check.sh --remote`: the whole of pytest on the mirror's
  runners, across its shards, not `--round`'s subset, with the lint and the format check there and
  only the `claude plugin validate` steps here.
- `gate --land` runs it first, holding one agent slot's share while it waits, never a gate's; on its
  exit 75 with the tree as it found it, it runs `check` here, as today. A red from the remote is a
  red tip, bisected as today.
- The landing's gate record says the run was remote, so a landing gated off the machine is told
  apart from one gated here, and the landed change's `gate=` reads as it should.
- With the key unset, every landing gates exactly as today, so a host sees nothing new.
- `.sdlc/config.toml`'s comment and the docs no longer say every landing runs `check` in full here.
- **Moves O5:** a landing holds one core here for its gate, not a gate's share, so builds no longer
  wait behind it.

## Adds or removes

It adds one optional `[commands]` key and its remote run at the landing, by the round gate's own
path (`_held_run()`, `REMOTE_FALLBACK_EXIT`, `tests/remote_gate.py`, `gate.yml`) rather than a
second one, and a full-suite mode of `./check.sh --remote` beside `--round --remote`. It removes
nothing: the local `check` stays as the fallback. Removing the landing gate in favour of
`check.yml`'s run after the push was not weighed: that run gates nothing.

## Affected

- **Area:** the factory's landing gate, this repo's gate scripts and workflow, and the config the
  core reads.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_gate()`'s `--land` path),
  `plugins/factory/scripts/train.py` (the tip's gate, the bisect, `reusable_gate()`'s scope rules),
  `scripts/sdlc.py`'s config defaults and `docs/REFERENCE.md`'s *Configuration* for the new key,
  `check.sh`, `tests/remote_gate.py`, `.github/workflows/gate.yml`, `.sdlc/config.toml`, the factory
  README's landing section, `docs/CONTRIBUTING.md`'s *The round gate off this machine*, and their
  tests (`tests/test_remote_gate.py`, the landing and train suites).
- **Downstream:** a host that sets the new key; the landing's gate records, which `reusable_gate()`,
  `Sdlc-Landed:`'s `gate=`, the board and the retrospective read.
- **Contracts:** `_run_check()` stays the one place the factory runs a host's command; every heavy
  step holds its weight of `[machine] slots`; a gate record is a verdict only while the records
  ledger vouches for it; a new config key gets its default in `load_config()` and its entry in
  REFERENCE.md; nothing public names the agent, and the mirror stays private.

## Constraints

- Accepted, said when chosen: with round gates already remote, nothing runs the whole suite on
  macOS before a change lands. This change must not hide that: the docs say it.
- A remote run's verdict counts only for the tree that lands, as a local gate's does.
- The fallback on exit 75 keeps a clone with no mirror, or a mirror that can't run, landing as today.
- The remote run fits inside the factory's `GATE_TIMEOUT` with its validates, or the budget says why.

## Open questions

- ~~Does `bisect_check` go remote by the same key, by a key of its own, or stay here?~~ Resolved:
  it goes remote, as the person decided, by a key of its own, `bisect_remote`, falling back to
  `bisect_check` on 75 (spec R1, R3 to R6).
- ~~What does the landing's gate record say of a remote run, and what `gate=` does it carry?~~
  Resolved: a `Remote: <key>` line on any attempt a remote decided, `Scope:` unchanged, and `gate=`
  stays `full` (spec R4, R7, R8).
- ~~Is the new key the core's or the factory's alone?~~ Resolved: the core's, both keys, in
  `CONFIG_KEYS["commands"]` beside `round_remote` (spec R1).
- ~~How many shards, and does the remote budget grow for a full suite?~~ Resolved: four shards and
  `BUDGET` unchanged until a remote run is timed; the person's first manual run decides
  (spec Verification).
