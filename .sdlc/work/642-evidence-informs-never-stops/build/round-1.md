I picked up 642 from an earlier builder session that ran out of context: it had finished the whole change and written a report, but the report was never filed. I reviewed its uncommitted diff against the spec, redid every requirement's break-and-restore proof in this session, and ran the full gate last. The gate passed (remote run 52179383900), and I edited nothing after it.

# Round 1 report: 642, the evidence check informs the reviewers and never stops a build

## Slices built (all inherited, checked against the spec)

1. **The citation judge is gone (R1–R5, R12).**
   - `evidence.py` is down from 1,763 lines to 870.
   - `_judged()` still refuses a report with no record or an untrusted record (R4, wording unchanged).
   - After that it reads only the record, never the reply. A builder's or resolver's record must have a call that gave an exit in any run (R3). The behaviour check still needs one in its latest run (R5). Otherwise the problem is `RAN_NOTHING`.
   - Every judge name listed in R12 is gone from `plugins/factory/scripts` and `scripts`.
2. **No citation records are written (R6, R7).**
   - `MEND_MARKERS` now holds only `RAN_NOTHING → no-evidence` and `EVIDENCE_NO_RECORD → no-record`.
   - `replaced_digest()`, `never_ran_line()` and the `runs/never-ran.jsonl` writing are removed.
   - No new run writes a `Replaced:` header.
3. **Past windows read as before (R8).** `MEND_CAUSE_NAMES` and `NEVER_RAN_SHAPES` keep every name, and the three R8 tests are unchanged in the diff.
4. **`record_findings` in the retrospective (R9).**
   - `run_records._record_findings()` counts the reviewers' `- CHANGE:` lines in `reviews/<round>/<role>.md` that name a `*.evidence.md` path. It skips `verified.md`.
   - `retro.py` adds up `count`, `changes` and `n`, and adds one clause to the spurious-stops line.
5. **Prompts (R10, R11).**
   - `builder.md` and `resolver.md` now ask for a prose `## Evidence`.
   - The `evidence` part of `mend.md` now asks for the same thing the script checks.
   - The mend line in `skills/build/SKILL.md` was updated to match.
   - `reviewer-code.md`, `reviewer-test.md` and `approver.md` each gained a short paragraph pointing at `build/<kind>-<n>.evidence.md`.
6. **Docs (R13).** Updated:
   - the factory README: *Shown, not said*, the mend paragraph, the never-ran row and the module paragraph;
   - `docs/REFERENCE.md`, `docs/RETRO-SCORECARD.md`, `docs/FEATURES.md`, `docs/CONTRIBUTING.md` and `.sdlc/REVIEW.md`;
   - `evidence.py`'s docstring and `EVIDENCE_NOTE`.

## Tests, and what they prove

- **R1:** `test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations`, with one case for each of the eight former causes.
- **R2:** `test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations`, the same eight cases in a patch round.
- **R3:** `test_a_builder_report_whose_session_ran_nothing_stops` and `test_a_patch_report_whose_session_ran_nothing_is_mended`.
- **R4:** the existing record tests, including `test_an_edited_record_is_not_read`.
- **R5:** the four behaviour tests. Their behaviour assertions are word for word as before; see the decision below.
- **R6:** `test_factory_agent.py::test_a_mending_session_records_no_replaced_line`.
- **R7:** `test_a_ran_nothing_mend_writes_no_citation_record` and `test_the_never_ran_record_decides_nothing`.
- **R8:** `test_autonomy_counts_read_each_mend_cause`, `test_autonomy_counts_split_never_ran` and `test_retro_autonomy_splits_never_ran`.
- **R9:** `test_autonomy_counts_read_the_findings_that_rest_on_a_record` and `test_retro_autonomy_sums_the_findings_that_rest_on_a_record`.
- **Removed:** about 55 tests that pinned the judge, and the `evidence-327-behaviour*` fixtures, which nothing reads now.
- **Re-recorded:** three prompt copies under `tests/prompts/`.

## Broken runs (in this session)

Each break was made with Edit and the named tests were run. Each test failed on its assertion. The code was then put back with Edit and the tests rerun green. A final grep found nothing left of the breaks.

- **R1, R2:** `_judged()` refused a reply that had no `## Evidence`. The `[no-evidence]` case went red in both the build-round test and the patch-round test.
- **R3:** an early `return []` for roles other than the behaviour check. Both ran-nothing tests went red: one got `[]`, the other `next: gate`.
- **R4:** the vouching guard was turned into `if False and …`. `test_an_edited_record_is_not_read` went red.
- **R5:** the behaviour check counted any run (`<= latest`). `test_a_behaviour_check_that_ran_nothing_stops` went red.
- **R6:** `evidence_run_text()` wrote `Replaced: abc` for a mend or reask. Both R6 tests went red.
- **R7:** `RAN_NOTHING` was mapped to `never-run`. `test_a_ran_nothing_mend_writes_no_citation_record` went red on `builder 1 never-run`.
- **R8:** `never-run` was dropped from `MEND_CAUSE_NAMES`. `test_autonomy_counts_read_each_mend_cause` went red on its assertion, and `test_autonomy_counts_split_never_ran` went red on a missing `never-run` key.
- **R9:** the `verified.md` skip was removed. The count test went red with 3 ≠ 2.
- **R10–R13** are proved by the four sections of `checks.md`, so they need no broken run. **R14** is proved by the gate.

## Tests run

- `test_evidence_record.py`, `test_patch_round.py`, `test_retro.py` and `test_modules.py` together: 797 passed. I ran these with `-n 4` before noticing my share is 1 core; every later run was single-process.
- R1–R5 named tests after restoring: 23 passed.
- R6 and R7: 3 passed.
- R8 and R9: 5 passed.
- `ruff check .` and `ruff format --check .`: clean.
- `sdlc.py accept 642`: all four checks pass and leave the tree unchanged.

## The lists the docs restate

- `git grep` for `record_findings`, `never_ran` and `spurious_stops` across `docs/`, both READMEs and `scripts/` finds the new key described in `docs/REFERENCE.md` and `docs/RETRO-SCORECARD.md`.
- Both docs say the citation causes come only from changes built before 642.
- A grep for "evidence check", `` `$ <command>` `` and `Replaced:` outside the tests finds only history (`DIRECTION.md`, past retros), `evidence.py`'s note on old records, and `sdlc.py`'s ship behaviour check, which belongs to core and is out of scope.

## Notes

- `plan.md` is still the scaffold the script wrote. In a factory build the plan is the builder's choice.
- The R4 wording "no command it cites can be checked" is kept as it was, so the existing tests pass unchanged.

## Decisions

- DECISION: [default: spec] R5 says four behaviour tests pass "with their assertions unchanged", but two of them also assert the builder's side of the citation judge, which R1, R10 and R12 remove. I kept every behaviour-check assertion word for word and changed only the builder halves: one call to the removed `never_ran_findings` and one builder citation stop are gone, and the builder mend's "Run each command named again" is now asserted absent. Going ahead with this unless told otherwise.
  - OPTION: keep the behaviour assertions, change the builder halves — the behaviour check stays pinned as R5 asks, and R1, R10 and R12 hold; R5's wording is met for the behaviour role alone
  - OPTION: leave both tests exactly as they were — meets R5's words, but keeps `never_ran_findings` and the "Run each command named again" mend, against R1, R10 and R12
  - OPTION: split each into a behaviour test and a builder test — same result as the first, with more test renames
  - WHY: R5 is about the behaviour role, so its assertions are the ones to keep word for word

No `- SKIP REVIEW:` lines: the diff changes behaviour in `factory.py`, `evidence.py`, `run_records.py` and `retro.py`, so the full panel should review it.

## Evidence

All the commands below passed. The pytest runs gave 797, 23, 3 and 5 passed. Ruff was clean. All four acceptance checks passed. The leftover-break grep found nothing. The factory check reported "Remote gate passed: run 52179383900" and both plugin validations passed.

```
$ uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_evidence_record.py tests/test_patch_round.py tests/test_retro.py tests/test_modules.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations tests/test_evidence_record.py::test_a_builder_report_whose_session_ran_nothing_stops tests/test_patch_round.py::test_a_patch_report_whose_session_ran_nothing_is_mended tests/test_evidence_record.py::test_an_edited_record_is_not_read tests/test_evidence_record.py::test_a_behaviour_check_that_ran_nothing_stops tests/test_evidence_record.py::test_a_behaviour_check_is_judged_by_its_record_alone tests/test_evidence_record.py::test_a_behaviour_check_s_red_is_not_a_stop tests/test_evidence_record.py::test_a_behaviour_mend_says_what_the_script_checks
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_mending_session_records_no_replaced_line tests/test_factory_agent.py::test_a_ran_nothing_mend_writes_no_citation_record tests/test_factory_agent.py::test_the_never_ran_record_decides_nothing
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_autonomy_counts_read_each_mend_cause tests/test_retro.py::test_autonomy_counts_split_never_ran tests/test_retro.py::test_retro_autonomy_splits_never_ran tests/test_retro.py::test_autonomy_counts_read_the_findings_that_rest_on_a_record tests/test_retro.py::test_retro_autonomy_sums_the_findings_that_rest_on_a_record
$ ! grep -n -E 'False and not factory|c\["run"\] <= latest|Replaced: abc|no section"|RAN_NOTHING, "never-run"|if role not in RUNS_THE_CHANGE:' plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 642
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 642
```
