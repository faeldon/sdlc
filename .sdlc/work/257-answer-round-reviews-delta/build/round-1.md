I built change 257 and left it uncommitted. In a round where the person's answer is the only new work, `verdicts` now asks only the reviewers that the answer's changed paths call for, and never security. The full gate passed on the final tree: 4428 passed, 30 skipped, and plugin validation passed. HEAD is unchanged at `ada30d5`.

**`plan.md`** is written against the code (four slices, test per requirement, rollback). The build followed it with no departures.

**Slices built**
1. **The record.** When `agent --task decided` creates a round's report, it now writes `build/round-<N>.answered.md`: the answer's id plus a hash of the report. The record is vouched in the records ledger before it is written. A second answer adds its id to the record only if the record is vouched and still matches the report as it was. An answer added to a rework's report, or to a report a gate fix changed, gets no record. `RECORD_GLOBS` now includes the new file, so the landing refuses one the script didn't write. `cmd_agent` returns `answered: true|false`.
2. **The reading.** `answer_round()` sits beside `depth()` and checks the rules in the spec's R4 order:
   - **Full list:**
     - the record is missing, unvouched or doesn't match the report;
     - a snapshot is missing;
     - round N-1 isn't settled in this run, or kept a change;
     - the delta touches a sensitive path;
     - the delta is more than 5 paths;
     - no reviewer would be left.
   - **Narrowed list, otherwise:** code, test and behaviour always; docs and UI only when the delta calls them in.
   - **Where it plugs in:** `_rounds_at_depth()` judges each round's `complete` against that reading, in round order. `loop_state()` uses it for `missing` in its two `review` branches only, and adds `out["answered"]`.
   - **Moved:** `reworked()` moved from `run_state.py` to `factory.py`, as the spec says, and left `RUN_STATE_NAMES`. The module-line rule still holds.
3. **The prompt.** A new `## answered` part in `prompts/review.md` replaces the `reworked`/`raise-again` parts for a narrowed round. It tells the reviewer each answer as `D<n>: <answer>`, the delta, and the settled points. It never mentions `checks.md`.
4. **Docs.** Added an "answer's round" bullet and the record's row to the factory README, and named `answered` in the `cmd_verdicts` docstring.

**Tests added**
- `tests/test_factory_agent.py`:
  - R1: `test_a_decided_round_records_its_answer`
  - R2: `test_a_second_answer_adds_to_the_record`, `test_a_decided_append_to_other_work_records_nothing`
  - R10: `test_a_narrowed_review_is_told_the_answer` (narrowed prompt, and today's prompt for a full round), `test_a_narrowed_review_refuses_security`
- `tests/test_factory_loop.py`:
  - R3, R8: `test_an_answer_round_reviews_with_the_narrowed_list`
  - R4: `test_an_answer_round_reviews_in_full_when_in_doubt` (5 cases); `..._touching_a_sensitive_path_brings_security_back`; `..._past_the_size_...`; `..._no_reviewer_is_called_for_...`
  - R5: `test_a_rework_round_an_answer_adds_to_reviews_in_full`
  - R6: `test_a_restart_round_reviews_in_full`
  - R7: `test_a_narrowed_round_completes_on_its_own_list`, `test_a_rule_flipping_asks_the_rest`
  - R8: `test_answered_is_null_without_a_record`
  - R13: `test_the_readme_names_the_answer_round`
- `tests/test_factory_depth.py`, R9: `test_an_answer_record_never_moves_the_runs_depth`, for full and light runs.
- `tests/test_evidence_record.py`, R12: `test_an_answer_record_is_a_vouched_record`.
- `tests/test_prompts.py`, R11: a new golden case, `review-answered`, recorded in `tests/prompts/review-answered.txt`; its text was added to `PROSE`.
- Shared fixture: `_answered_round` in `tests/factory_helpers.py`.

Each slice's tests failed first for the expected reason (no record, then `KeyError: 'answered'`, then the missing prompt part). In R4's sensitive case, round 1 had run at the light depth, so it reads as unsettled once the run goes full. R4 checks that rule first, so the test asserts that first and then gives round 1 its security review.

**Tests run:** the six touched test files gave 461 passed, twice. `ruff check` and `ruff format --check` are clean.

The first full run (on an earlier tree) had one failure, `tests/test_autopilot.py::test_a_seed_the_planner_leaves_is_left_for_the_person`. It passed alone, and the later full run on the final tree passed it too. It looks like a timing flake under load, not this change.

**`notes.md`:** nothing added.

- DECISION: [default] Is a round past 5 changed paths reviewed in full? (`ANSWER_DELTA_PATHS = 5`, a constant, as the spec set it.) Going ahead with 5 unless told otherwise.
  - OPTION: 5 — narrows small answers; any wider answer gets every reviewer
  - OPTION: 10 — narrows more answer rounds and saves more; a broad answer is read by fewer reviewers
  - OPTION: a config key — each host tunes it; adds config surface the intent didn't ask for
  - WHY: the spec's choice, with no data yet; a constant keeps `drift` and setup untouched
- DECISION: [default] Does a gate fix added to an answer's round send it back to the full list? Going ahead with yes, the full list.
  - OPTION: full list — a fix is the builder's own new work, and when in doubt the full list runs
  - OPTION: keep narrowing — saves the cost when an answer goes red at the gate; the report's parts must then be tracked
  - WHY: the spec's choice, matching the intent's rule that doubt means the full list

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_autopilot.py::test_a_seed_the_planner_leaves_is_left_for_the_person
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 257
