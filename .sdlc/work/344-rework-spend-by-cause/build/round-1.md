I built change 344 and left it uncommitted. Rework spend is now split by what sent the build back, and `retro` reports it. The named tests below pass. I didn't run the full suite; the gate runs it next.

**Slices built**
1. **Splitting one run (R1, R2, R4, R5, R6).** In `scripts/factory_records.py`, each `spend_rows()` row now also carries `task` and `round`. New names: `ROUND_PURPOSE` (copied from `factory.py`), `REWORK_CAUSES`, `REWORK_MISSING` and `rework_causes(show, rows)`. A `rework` run is shared by its round's KEPT lines, counted by role. A later round's `decided` run counts as `answer` and its `direct` run as `direction`. Shares are whole micro-dollars and ten-thousandths of a minute, with leftovers going to the largest remainders, so they add up to the run exactly. Anything the records can't explain counts as `unattributed`, with a reason.
2. **Later rounds (R3).** A later round's `build`, `review` or `arbitrate` rework run is shared equally among the runs that sent the round before back.
3. **Retro's block (R7, R8, R12).** `_cost()` gives `waste.rework_causes`: per-cause figures under `causes`, plus `n`, `coverage` and `missing_because`.
4. **Report and bundle (R9, R10).** The report gets a `Rework by cause:` line after the waste line and a `rework by cause` coverage line. The Cost insight bundle already carried `cost`, so a test now just pins it.
5. **Docs.** `docs/REFERENCE.md` (the `cost` paragraph) and `docs/RETRO-SCORECARD.md` (the waste share's status).

**Tests added** (in `tests/test_retro.py`)
- Unit tests (portable):
  - R1: a run is shared by KEPT line count, and DROPPED lines don't count.
  - R2: `decided` and `direct` runs go wholly to `answer` and `direction`.
  - R3: a later round's review and arbitrate runs are shared among the runs that sent the round back.
  - R4: four kinds of `unattributed`, each with its reason, and `other` for an unknown role.
  - R5: $0.10 split three ways gives 0.033334 / 0.033333 / 0.033333, the same holds for minutes, and a run with no dollars still splits its minutes.
  - R6: rows from a dropped change, reruns, gate-fixes and mends are never split.
- Scratch-repo tests:
  - R7, R12: the figures add up to the rework part, with `n` and coverage, and `retro` writes nothing.
  - R8: `cost` minus the new block is identical with and without `verified.md`.
  - R9: the report line and the coverage line.
  - R10: the Cost bundle carries the block.
- `tests/test_modules.py`: the new names join `RECORD_NAMES`, and `ROUND_PURPOSE` is pinned as shared with `factory.py`.

**Red first.** The six unit tests failed on the missing `rework_causes`, and the two retro tests on the missing `rework_causes` key. My R8 test then failed once on a wrong expectation of mine: without `verified.md`, the `decided` run still counts as `answer`. I fixed the test, not the code. The report test was red before `_rework_text()` existed. The bundle test passed straight away, as the spec predicted.

**Test runs**
- `tests/test_retro.py -k "rework or cost or waste or bundle or report_s_sections"`: 21 passed.
- `tests/test_modules.py`: 140 passed.
- The portable unit tests: 8 passed.
- The feature-map and nothing-local tests: 18 passed.
- ruff check and format on the four changed Python files: clean.

**Changes to `plan.md`.** It is written, and its last section records where the build fills gaps in the spec's design. All are additions:
- Each entry also carries `why`, the reason a share is unattributed, because only the module can read `verified.md`. The reasons are kept in `REWORK_MISSING`.
- The per-cause figures sit under `causes`, beside `n`, `coverage` and `missing_because`.
- `n` counts every weighed change that has a rework run, `unattributed` ones included.

**`notes.md`:** nothing left.

- DECISION: [default] Should `n` in `rework_causes` count every weighed change with a rework run (the changes whose dollars the block covers), or only the measured ones? Going ahead with every such change unless told otherwise.
  - OPTION: every change with a rework run — matches the dollars the block sums, which include `unattributed`; `n` and coverage's measured count can differ
  - OPTION: measured changes only — the same as `waste.n`; but `n` would then undercount the dollars shown
  - WHY: the block's dollars add up to `waste.parts.rework`, so its `n` should count the same changes

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py -k "rework or cost or waste or bundle or report_s_sections"
$ uv run --group dev pytest -q tests/test_modules.py
$ uv run --group dev pytest -q -m portable tests/test_retro.py -k "kept_lines or wholly or sent_it_back or no_arbiter or largest_remainder or rework_part_is_split or one_part or row_dollars"
$ uv run --group dev ruff check scripts/retro.py scripts/factory_records.py tests/test_retro.py tests/test_modules.py && uv run --group dev ruff format --check scripts/retro.py scripts/factory_records.py tests/test_retro.py tests/test_modules.py
$ uv run --group dev pytest -q -n auto tests/test_feature_map.py tests/test_nothing_local.py

I fixed the red gate from round 1: one test was out of date, and it passes now. The gate's other 5,275 tests passed.

**What failed.** `test_the_report_greys_a_thin_headline` checks the exact set of coverage lines in the report. R9 adds a new one, `Coverage, rework by cause`, on purpose. So the test failed on that line being there, not on a fault in the code.

**The fix.** I added `"Coverage, rework by cause"` to that test's expected set in `tests/test_retro.py`. Nothing else changed: no code, and no other test. R8 says the existing cost tests must pass with their assertions unchanged. This test checks the report's coverage lines, not a cost figure, so R8 doesn't cover it.

**What I ran.**
- `tests/test_retro.py -k "greys_a_thin_headline or coverage"`: 2 passed. That includes the failing test, plus the waste-share coverage test that reads the same lines.
- ruff check and format on `tests/test_retro.py`: clean.

I didn't rerun the full suite; the gate will. `plan.md` and `notes.md` are unchanged, and I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py -k "greys_a_thin_headline or coverage"
$ uv run --group dev ruff check tests/test_retro.py && uv run --group dev ruff format --check tests/test_retro.py
