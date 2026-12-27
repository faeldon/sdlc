---
id: 619
slug: retro-times-every-gate
tier: 1
impact: minor
stage: shipped
created: 2026-12-27
opened: 2026-12-27T01:22Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-6
depends_on: [603, 617, 618]
serves: [O4]
origin: self
---

# 619 — The retrospective times patch-round gates, slow gates and acceptance checks

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective's pipeline figures (`scripts/retro.py`, `_gate_spreads()` and `_gated()`) give a
median, a slot wait and a trend against the last window for round gates, round checks and landing
gates, and `retro.test_times` gives each test's time. Three other timed steps never reach those
figures, so a retrospective can't say whether patching, building or checking is what got slower:

- **Patch-round gates.** `build/patch-<k>.gate.md` holds each attempt's `Seconds:` and `Waited:`
  (596's patch round 1 took 506.6 seconds), but `run_records.gate_kind()` names only `round-` and
  `land-` files, so `pipeline_counts()` passes them over.
- **The slow gate.** `build/land-<n>.build.md`, the base branch's `[commands] build` run once at a
  train's tip, is read nowhere but as part of `Sdlc-Use`'s summed `build` line, which has no
  median and no trend.
- **Acceptance checks.** `sdlc.py accept` prints each check's `seconds`, but the attempt it writes
  to `build/land-accept.md` keeps only `exit` and `passed` per check, so the time is lost. The
  landing's `runs/land-times.jsonl` keeps the whole `checks` step's seconds, which retro reads only
  for its `resolve` rows.

- **Moves O4:** a retrospective names the slow step, by kind and by check, from records the run
  already leaves.

## Outcome

- The retrospective's pipeline `gates` holds a `patch` kind beside `round` and `land`, from every
  `build/patch-<k>.gate.md` attempt: its seconds and slot wait, the same figures, `by_class` split
  and last-window trend the other two have.
- It holds the slow gate apart, `build`, from every `build/land-<n>.build.md` attempt: its median
  seconds and how many ran, with the same trend.
- `accept`'s attempt in `build/land-accept.md` records each check's seconds on its line, and the
  retrospective gives the acceptance checks' median seconds, the train's whole `checks` step from
  `runs/land-times.jsonl` beside it, and the slowest checks by name, as `test_times` names a slow
  test. An attempt written before this change has no seconds and counts in none of them.
- A change built by hand counts in none of these, as today. A figure with nothing under it is null
  with its `n`, never 0.
- Tests pin each: a patch gate's attempts reach the `patch` figures and no other; a build record's
  reach `build`; an accept attempt's seconds round-trip from the record to the figure; an old
  attempt with none is left out.
- `./check.sh` passes.

## Adds or removes

It adds a gate kind, a figure for the slow gate and one for acceptance checks to the retrospective's
read-only output, and a `seconds` field to each check's line in `land-accept.md`. Nothing
underneath would do it instead: the patch and build records already hold their seconds and only the
readers miss them, while the per-check seconds are dropped when the record is written, so the writer
has to keep them. Reading `Sdlc-Use` instead would give one summed number per change, with no
per-attempt median and no check names.

## Affected

- **Area:** the retrospective's pipeline figures, and the factory's acceptance record.
- **Files & components:** `scripts/run_records.py` (`gate_kind()`, `pipeline_counts()`, a reader for
  `land-accept.md`'s per-check seconds), `scripts/retro.py` (`_gate_spreads()`, `_pipeline()`,
  `_pipeline_speed_text()`), `scripts/sdlc.py`'s `accept` record writer, `docs/REFERENCE.md`'s
  *Retrospectives*, and their tests.
- **Downstream:** the retrospective's report and JSON; anything reading `land-accept.md`
  (`landing_accepts()`, the board), which must still read a line with the new field and one without.
- **Contracts:** `pipeline_counts()` never raises and makes up no zero; a figure no record holds is
  null with its `n`. The `Sdlc-*` trailer contract is untouched: nothing new goes on a commit.

## Constraints

- A `land-accept.md` written before this change still reads, and its attempts count as unknown,
  never as 0 seconds.
- `round` and `land` figures are unchanged by the new kinds: no patch or build attempt is counted
  in them.
- The retrospective stays read-only.

## Open questions

- Should `/sdlc:ship`'s gate run by hand be timed too? Nothing records it today, and timing it
  would mean ship runs `commands.check` through a script. Proposed: no, leave it to its own seed.
- Should a bisect's attempts get their own figure, rather than only a count? Proposed: no; a
  bisect runs part of `check`, and its count already says how often it ran.

## Approach

In `run_records.py`, `gate_kind()` names `patch` for `patch-<k>.gate.md` and `build` for
`land-<n>.build.md`, and `pipeline_counts()` reads their attempts as it reads the others; readers
that match on `kind` keep `round` and `land` exact. `sdlc.py accept`'s record writer adds
`, <s>s` to each check's line (`- <name>: exit 0, passed, 0.7s`), and a reader in
`run_records.py` parses it back, None for a line without. In `retro.py`, `_gate_spreads()` covers
`patch` and `build` as it covers `round` (seconds, wait, `core_seconds`, `by_class`, the trend by
`_gate_seconds()`), and a new `accepts` figure gives the per-check median, the `checks` step's
median from `runs/land-times.jsonl`, and the slowest checks by name; `_pipeline_speed_text()`
prints a line for each. REFERENCE.md's *Retrospectives* names the new figures.
