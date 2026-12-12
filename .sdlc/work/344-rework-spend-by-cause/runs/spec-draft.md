---
id: 344
slug: rework-spend-by-cause
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 344 — A factory change's rework spend is split by what sent the build back · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Each requirement is checked by a test in `tests/test_retro.py`, unless it names another file. Every test builds its records in a scratch repo with neutral examples.

1. R1. A run of the factory's `rework` task tagged `round: R` is shared among the reviewer roles named on the `- KEPT:` lines in `reviews/round-R/verified.md`, weighted by how many lines each role has. `- DROPPED:` lines never count. A test fails unless two `code` KEPT lines and one `test` KEPT line split a $0.90 rework run into $0.60 for `code` and $0.30 for `test`, with nothing for a role whose lines were all dropped.
2. R2. A `decided` run counts wholly under the cause `answer`, and a `direct` run wholly under `direction`. A test fails if either run puts any share under a reviewer role.
3. R3. A `build`, `review` or `arbitrate` run whose part is `rework` (a round after the run's first, tagged `round: R`) is shared by the runs that sent round R−1 back. Those are the `rework`, `decided` and `direct` runs tagged `round: R−1`. Each of those sending runs weighs the same, and each brings its own split from R1 or R2. A test fails unless a round-2 review run after one round-1 `rework` run (all of its KEPT lines from `code`) and one round-1 `direct` run splits half to `code` and half to `direction`.
4. R4. A rework run whose records can't say why it ran counts under `unattributed`. That covers four cases: it has no `task` or `round`; its `verified.md` is missing or has no KEPT line; it follows a round, but no run sent round R−1 back; or its task is none of the six above. Its share is never dropped and never added to another cause. A KEPT role not in `REVIEWERS` counts under `other`. A test builds a change with rework runs but no `reviews/` folder (the shape of a change from before the arbiter) and fails unless the whole of its rework sits under `unattributed`, with no error.
5. R5. A run's shares add up to exactly what the run cost. They are worked out in whole micro-dollars and whole ten-thousandths of a minute. Any leftover units go to the largest remainders, and a tie goes to the cause that comes first in `REWORK_CAUSES`. A run with no dollars (`usd` None) adds no dollars to any cause, but its minutes are still split and it still counts in `runs`. A test fails unless $0.10 split three equal ways gives 0.033334, 0.033333 and 0.033333 (adding to 0.1), and the same holds for minutes.
6. R6. Only runs whose part is `rework` are split. Runs in `rerun`, `gate-fix`, `mend`, `ejected`, `dropped`, `untagged`, `build`, `spec` or `land` add nothing to any cause. A test fails if a dropped change's `rework` task run, or a `rerun` of a rework, shows up in the split.
7. R7. `retro`'s `cost.waste.rework_causes` gives, for each cause in `REWORK_CAUSES` that has any runs: `usd`, `minutes`, `runs`, `rounds` and `changes`. `rounds` counts the distinct (change, round sent back) pairs that gave the cause a share above zero. The block also carries `n`, `coverage` and `missing_because` (`_coverage()`). Coverage is taken over the weighed changes that have a rework run, and a change counts as measured only when none of its rework share is `unattributed`. The block covers the same changes as `waste`. Its dollars add up to `waste.parts.rework.usd`, and its minutes to `waste.parts.rework.minutes`, to four places. With no rework run in the window, `rework_causes` has no causes and its `n` is 0, never a $0 row. A test fails if any of this doesn't hold.
8. R8. Every figure `retro` shows today keeps its value. `test_retro_reports_cost_per_landed_change_and_waste`, `test_row_dollars_sum_to_the_changes_cost`, `test_each_row_counts_in_one_part` and the other existing cost tests pass with their assertions unchanged. A new test fails unless `cost` minus `waste.rework_causes` is the same with and without a `verified.md` in the records.
9. R9. The report's `## Cost` section shows a `Rework by cause:` line right after the waste line. Causes are ordered by dollars, highest first, with `other` and `unattributed` last. Each shows its dollars, rounds and runs, and the line ends with its `n`. The *Coverage* lines gain a `rework by cause` line (`_coverage_line()`). A test renders `retro --report` and fails unless both lines appear with the fixture's figures.
10. R10. The Cost pillar's insight bundle (`insight_bundles()`) carries `cost.waste.rework_causes`, so the `sdlc:insight` agent's Cost question gets the split. A test fails if the bundle leaves it out.
11. R11. All the record reading happens in `scripts/factory_records.py`, through the caller's `show`. The module still runs no subprocess and doesn't import `sdlc.py`, and `retro.py` doesn't name `verified.md` or `costs.jsonl`. The new names (`rework_causes`, `REWORK_CAUSES`, the copied `ROUND_PURPOSE`) join `RECORD_NAMES`. `ROUND_PURPOSE` is pinned to `factory.py`'s value by `test_every_shared_name_is_the_factorys`. The checks are the existing tests in `tests/test_modules.py` (`test_no_factory_record_is_named_outside_its_reader` and the module's shape test), which must pass with the new names listed.
12. R12. `retro` still writes nothing. The R7 test keeps the `_state(root) == before` check that the existing cost test makes.

## Design

**Facts checked in the code.** The design rests on these:
- Since change 174, every `runs/costs.jsonl` row the factory writes carries `purpose`, `task`, and either `round` or `land` (`factory.py` `cmd_agent()`, lines 7344–7356; `record_cost()`'s docstring).
- A `rework` task is tagged `round: state["round"]` (`rnd`, `_task()` line 6606). It reads exactly `reviews/round-<rnd>/verified.md`'s kept lines and writes `build/round-<rnd+1>.md` (lines 6732–6752).
- `decided` and `direct` are tagged `state["round"] or state["built"]` and write `build/round-<reviewed+1>.md` (lines 7349–7350, 6786–6822).
- `ROUND_PURPOSE` (`build`, `review`, `arbitrate`, `decided`, `direct`) is `build` in a run's first round and `rework` after it. The `rework` task is always `rework` (`purpose_of()`, `TASK_PURPOSE`).
- `KEPT_RE`'s first group is the reviewer role, as `read_verified()` reads it.
- `spend_rows()` is already the one reader of a run's spend, and `retro._cost()` its only caller.

So no new field is needed in `costs.jsonl`, and `factory.py` doesn't change.

**`scripts/factory_records.py`.**
- `spend_rows()` adds two fields to each row it returns: `task` (a string or None) and `round` (an int or None), copied from the row. Every existing field and part stays as it is.
- New `REWORK_CAUSES = (*REVIEWERS, "answer", "direction", "other", "unattributed")`. These are core's own names.
- `ROUND_PURPOSE` is copied from `factory.py` under its own name.
- New `rework_causes(show, rows) -> list[dict | None]`, parallel to `rows`:
  - A row whose part isn't `rework` gets None.
  - Every other row gets `{"sent": R | None, "usd": {cause: float}, "minutes": {cause: float}}`.
- How the split is worked out:
  - The **sending map** of a round R is built from the rows of any purpose tagged `round: R` whose task is `rework` (KEPT line counts read through `show("reviews/round-R/verified.md")`; `unattributed` when the file is missing or has no KEPT line), `decided` (`{answer: 1}`) or `direct` (`{direction: 1}`). Each of those rows is normalised and weighs the same, and the arithmetic uses `fractions.Fraction`, so the sum stays exact.
  - A `rework`, `decided` or `direct` row uses its own map, and its `sent` is R.
  - A `build`, `review` or `arbitrate` rework row uses round R−1's sending map, and its `sent` is R−1. With no sending row at R−1, it is `{unattributed: 1}`.
  - Any other row is `{unattributed: 1}`, with `sent` None.
  - `verified.md` is read once per round.
- Shares are split by largest remainder over integer units (R5). The module's docstring gains a paragraph stating the rule.

**`scripts/retro.py`.**
- `_cost()` calls `fr.rework_causes(show, rows)` once per change, next to `spend_rows()`, reusing the same `show`.
- Over the `measured` changes (the ones `weighed()` already picks), it adds up each cause's `usd`, `minutes` and `runs`; `changes`, the changes with a share for that cause; and `rounds`, the distinct `(change name, sent)` pairs with a share for that cause.
- It puts the result in `waste["rework_causes"]` with `n` and `_coverage()`. The `why` for a change counted as missing is, in this order: `runs recorded before rounds` (a row with no `task` or `round`), `no arbiter record` (a `rework` run with no KEPT line to read), `no round sent it back`.
- `_cost_text()` adds the R9 line, and `_coverage_lines()` adds the `rework by cause` line.
- The insight bundle needs no new path: `"cost"` is already in the Cost pillar's paths (`INSIGHT_PATHS` at `retro.py` 5054), and only `changes` is left out of it (line 5241). R10's test pins this.

**Docs.**
- `docs/REFERENCE.md` *Retrospectives*, in the `cost` paragraph: name `waste.rework_causes`, the causes, the sharing rule, and the missing reasons.
- `docs/RETRO-SCORECARD.md`'s *waste share* status: note that rework is split by cause.
- `AGENTS.md` isn't touched; nothing it says becomes false.

**Boundaries.**
- Always: read only from records, keep every existing figure, and count what can't be read as `unattributed`.
- Ask first: any change to `factory.py` or to the `costs.jsonl` row shape, and any split of `mend`, `gate-fix` or `rerun`.
- Never: run an agent or a git write, change `Sdlc-*` trailers or `metrics.py`, add per-change cause rows to `--metrics` output, change `hosts_figures()`, or read a builder's report prose.

## Contracts touched

- **`factory_records.py` is pure.** No subprocess, no import of `sdlc.py`, and history read only through `show`/`listing`. `rework_causes()` takes `show` from the caller. The copied `ROUND_PURPOSE` is pinned by `test_every_shared_name_is_the_factorys`, and the new names join `RECORD_NAMES`, so `test_no_factory_record_is_named_outside_its_reader` keeps `retro.py` from opening a record itself.
- **`factory.py` is never imported or run by core.** It doesn't change. Core only reads the files a run left.
- **`costs.jsonl` rows are read by older retrospectives, so a change to them must be additive.** Nothing is written to them. `spend_rows()`'s output gains fields, and none is renamed or removed.
- **`retro` is read-only but for its report.** No new write; R12 checks it.
- **Metrics: "extend, never redefine".** Trailers and `metrics.py` are untouched. `cost.waste` gains a key, and every value it had keeps its meaning (R8).
- **Autopilot's calls are never folded into the person's.** A `decided` run follows a ledger answer that may be autopilot's (`DECIDED_AUTOPILOT`), and its cost row doesn't say which. So the cause is named `answer`, never "the person", and REFERENCE.md says it covers both. Splitting them is left open below.
- **REVIEW.md, "A finding counted for the wrong reviewer".** The split names factory roles taken from `verified.md` and never feeds `Sdlc-Findings`, so nothing here reads as ship's review.
- **The scripts run on Windows.** No new I/O: reading goes through `show`, and `fractions` is from the standard library. The new tests that need no git can be marked `portable`.

No invariant has to change.

## Alternatives rejected

- **Adding a `trigger` or `round` field to `costs.jsonl` in `factory.py`.** Every row since 174 already carries `task` and `round`, and the join to `verified.md` is exact. A new field would cover only future runs, and it would touch the factory for no gain.
- **Sharing by reviewer (each role equal, whatever its line count).** A role with one kept line would weigh the same as one with eight. Line count is the closest record of the work the builder was asked to do.
- **A multi-cause bucket (`code+test`).** Mixed buckets multiply, each with a tiny `n`, and they can't answer which one cause sends builds back most. Shares still add up exactly.
- **Splitting only `rework` task runs and leaving later rounds' reviews and arbitration unattributed or in their own bucket.** `ROUND_PURPOSE` puts those runs in `rework` too, so the band would leave a large share of rework without a cause. A follower run takes the cause of the round that made it happen.
- **Splitting `gate-fix`, `mend` and `rerun` the same way.** Each one's part already names its cause. `gate-fix` is the red gate. Mends are already split by cause in `runs/mend-causes`, which `autonomy_counts()` reports. A `rerun` is the same step run again, not something a finding sent back.
- **Asking an agent which findings a builder addressed, or reading the builder's report.** The intent's constraints rule out judgement after the fact, and prose isn't a record.
- **Weighting the runs that sent a round back by their dollars.** A run can report no dollars, and the weights would then change with pricing. Equal weights per sending run are stable and come from records alone.

## Verification

- `./check.sh` passes: ruff check, ruff format --check, pytest, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_retro.py -k "rework or cost or waste"` and `uv run --group dev pytest -q tests/test_modules.py` pass. The existing cost tests pass unedited (R8).
- `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
- The person's check, on real data: in the main checkout, `uv run --quiet --script scripts/sdlc.py retro` prints JSON whose `cost.waste.rework_causes` causes add up to `cost.waste.parts.rework.usd`. `unattributed` should be a minority, except for changes built before the arbiter. `uv run --quiet --script scripts/sdlc.py retro --report` shows the `Rework by cause:` line and its coverage line. This depends on the repo's own history, so it is the person's look, not a requirement's check.

