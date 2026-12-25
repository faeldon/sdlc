---
id: 576
slug: shards-split-by-time
tier: 1
impact: none
stage: shipped
created: 2026-12-25
opened: 2026-12-25T11:59Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-22
depends_on:
serves: [O5]
origin: self
---

# 576 — The remote gate splits its shards by measured test time

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The remote gate (`tests/remote_gate.py`, 565) runs pytest in four shards on the gate mirror, and a
gate ends with its slowest shard. `split()` deals the test files greedily by file size (largest
first, each to the lightest shard), and file size doesn't track run time: on 2026-12-25 (run
51776479223, 571's round 2) the shards' pytest steps ran 268 s, 269 s, 363 s and 196 s, so that gate
waited about 2.5 minutes past the mean, holding its agent slot here the whole time. The split is
made on the runner, from the scratch commit alone, so it can only use what that commit carries.

## Outcome

- Each remote run reports how long each test file took on its shard, and the dispatching side
  keeps those times, outside every tree, beside the gate's other state in the git common dir.
- The next run's scratch commit carries the times it has, and `split()` deals files greedily by
  measured time, largest first, falling back to file size for a file with no time yet (scaled so
  the two mix), and to today's split exactly when no times exist.
- The repo's history gains nothing: the times live only in the git common dir and in the throwaway
  scratch commit, which is deleted with its ref; `gate.yml` stays byte for byte as it is, so the
  mirror's copy needs no update.
- **Moves O5:** the shards finish closer together, so a remote gate takes about as long as its
  mean shard rather than its slowest, and its slot is held that much less.

## Adds or removes

It adds a measurement and one small state file; no config key, no new workflow input, no step. A
fixed split committed to the repo was not taken: it goes stale as tests change and would need its
own refresh. Changing `gate.yml` to pass the split as an input was not taken: the mirror's copy
would need updating, which 572 also avoids.

## Affected

- **Area:** the round, patch and (after 572) landing gates run on GitHub Actions.
- **Files & components:** `tests/remote_gate.py` (`shard()` printing per-file times, `run`
  reading them from the run's log and adding them to the scratch commit's tree, `split()`),
  `tests/test_remote_gate.py`, `docs/CONTRIBUTING.md`'s *The round gate off this machine*.
- **Downstream:** only this repo's remote gate; the helper is this repo's, not the plugin's.
- **Contracts:** `[review] sensitive` names `tests/remote_gate.py`, so it gets the deep review; the
  helper's exits (0, 1, 75, 2) and what a red run prints stay as they are; nothing it prints names
  the mirror (565).

## Constraints

- A run whose times can't be read or kept still passes or fails as it would today: measuring never
  turns a gate red or into a 75.
- The scratch commit is still built from a temp index outside the tree; adding the times file moves
  no branch, index or `HEAD`.
- With no times, the split is today's, byte for byte, so the first run after the change is unchanged.

## Open questions

- Read the times from the run's full log (`gh run view --log`, larger than the `--log-failed` read
  today), or have each shard print one compact line the helper finds?
- Keep only the newest run's times, or a rolling figure per file (say the last few runs' median)?

## Approach

On the runner, `shard()` runs pytest with per-test durations reported (`--durations=0
--durations-min=0`, or a junit file it then sums per file) and prints one tagged line per test
file with its total seconds. On this side, after a run that reached its pytest steps, `run` reads
those lines from the run's log and merges them into a times file in the git common dir. When it
builds the next scratch commit, it adds that file to the temp index at a fixed path the runner
reads. `split()` takes an optional `{file: seconds}` map: a file with a time weighs its time, one
without weighs its size scaled by the measured files' seconds per byte, and with no map it weighs
size exactly as today. Tests: `split()` with times balances a case size gets wrong; with no times
it returns today's split; a file missing from the map falls back to size; a run whose log has no
time lines keeps the file as it was and the gate's exit unchanged; the scratch commit carries the
file and no branch, index or `HEAD` moves.
