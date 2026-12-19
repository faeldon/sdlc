---
id: 470
slug: landing-track-slow-gate-and-train
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T13:04Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-28
depends_on: []
serves: [O6]
origin: host
closes: [469]
fixes: [2026-12-19-28]
---

# 470 — The landing track shows the slow gate as its own step, and every change in a train as landing

## Problem

**The board can't tell a slow gate from the gate, and reads the changes below a train's tip as
still ready (2026-12-19-28, #469).** `gate <NNN> --land --build`, the base branch's
`[commands] build` run once at a train's tip, records the landing step `gate`
(`_record_land(root, folder, "gate")` in `plugins/factory/scripts/factory.py`'s `cmd_gate()`),
the same as the plain gate, and `LAND_STEPS` (`factory.py`, with its pinned copy in
`scripts/factory_records.py`) has no `build`. `_record_land()` keeps `SINCE:` while the step and
round hold, so through a slow gate that runs for many minutes (a browser-journey run, say)
`runs/land-step.md` still says `STEP: gate` from the gate's start, and the board's track
(`scripts/board.py`'s `LAND_TRACK`/`LAND_AT`) shows the gate still running, with the gate's time
growing. The step's timing row in `runs/land-times.jsonl` then folds the slow gate into the gate.

And the gate and the build run on the stack's tip, so only the tip's change records them: each
change below it keeps its last step, `stack`. The cards stay under Landing (any landing step puts
a change there, `factory_records.landing()`), but their tracks show one change at the gate and the
rest still at the rebase, though the whole train is gating. (The report also said the person read
the changes as ready; that column comes from elsewhere, and is not this change's.)

## Outcome

- `gate <NNN> --land --build` records a landing step of its own, `build`, with its own `SINCE:`,
  in `LAND_STEPS` and in `factory_records.py`'s pinned copy; the plain gate still records `gate`.
- The board's track places `build` at the gate's position, labelled `slow gate`, so a card reads
  "slow gate" with the slow gate's own start, and `land-times.jsonl` keeps the gate's and the
  slow gate's seconds apart.
- While a train gates or builds at its tip, every live change in the train below the tip records
  the same step (`gate` or `build`) with its own `TRAIN: k of n`, so each card reads as landing at
  that step; a change already closed, ejected or not yet stacked is left as it is. When the tip's
  step ends, each change's next step replaces it as today.
- A bisected gate (a red tip gated again by prefix) records `gate` only on the changes in the
  prefix it gates.
- Tests cover each: the build step and its label, a train of three where the two below the tip
  read `gate` then `build` with their own `TRAIN:` lines, a bisect prefix, and the pinned copies.

## Adds or removes

Adds one landing step value, `build`, and writes the train's current step into the lower changes'
`runs/land-step.md`. Nothing underneath would do instead: the record is the board's only source for
a landing's step. It removes nothing; an older record without `build` still reads.

## Approach

In `cmd_gate()`, record `"build" if build else "gate"`. Add `build` to `LAND_STEPS` in
`factory.py` and `factory_records.py` (pinned by `tests/test_modules.py`), and to the board's
`LAND_AT` at the gate's position (2) with `LAND_LABEL["build"] = "slow gate"`. For the train, a
small helper in `landing.py` (or beside `_record_land()`) takes the train's order and the gated
prefix and calls `_record_land()` for each live, stacked change in it; `cmd_gate()` calls it with
`--land` when `landing.train_names()` names the change, passing the prefix it gates (the whole
stack at the tip, the bisect prefix otherwise). The tip's own record is written as today. The
landing tests in `tests/test_train.py` and the board's in `tests/test_board.py` get the cases the
Outcome lists. `land-times.jsonl` needs no change: a new step writes its own row when replaced.

## Constraints

- `factory.py` never imports `sdlc.py`; the board reads only the records, through its pinned copies.
- A record the script writes is still vouched where it was vouched before; `land-step.md` is not a
  verdict and isn't vouched.
- No step is added to what the loop runs (`RUN_STEPS`): only what is recorded.
- Nothing names the repo the report came from.

## Open questions

- Does a change below the tip also record `recheck` and `review` from the tip, or only `gate` and
  `build`? This change takes only the two that run on the tip alone.
