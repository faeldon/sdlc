I've built 650 test first, and the full gate passed on the finished tree: `factory.py check 650` ran ruff, the format check, the whole pytest suite and both `claude plugin validate --strict` runs. Nothing changed after that run. The work is uncommitted and I raised no decisions.

## Slices built

1. **The question (R1, R2, R3).** When no wait holds, `held_question()` now recommends `yes` for every overlap, including one in the same code. `yes` is offered first and the hold second. `_recommended()` gives the spec's one sentence, naming every overlapping change: `Recommended: yes, since the landing train absorbs the overlap with <changes>: a resolve takes minutes, a hold hours.` Waits that hold, a `depends_on:` or an unread path, behave as before. On overlaps alone, the hold now waits only on the changes in the same code when there are any, and on all of them otherwise. The question and `_recommended()` still name every overlap.
2. **The record (R4, R5, R7).** `cmd_hold()` now reads `waits_on()` for every hold, not only an approving one. It writes `KINDS: <id> dependency|overlap` after `SINCE:`, following R5's rule, so an id the old record called `overlap` keeps that kind. The line sits inside the body the records ledger vouches for. A record with no `KINDS:` line is never rewritten just to add one.
3. **The reader (R6).** `run_records.py` gains `KINDS_RE`, `HELD_KINDS` and `held_kinds()`. `held()`, `held_since()` and `held_approves()` are untouched. `holding.held_record()` now carries `kinds`.
4. **The prompts (R8).** In `intent-writer.md` and `/sdlc:intent`'s *Affected*, `depends_on:` now means only an open change whose new code, interface or file this change uses. `/sdlc:intent` still lets the human name an order they want.
5. **The docs (R9).** Updated: the `holding.py` module docstring, and those of `held_question()`, `_recommended()`, `cmd_hold()` and `held_record()`; the factory README's hold paragraph and its `runs/held.md` row (`KINDS:`); the build skill, which drops the old (`hold` or `yes`) wording; and `hold.md`. The build skill is 31,680 bytes against its 31,700 ceiling, and no ceiling was raised.

## Tests

- **`tests/test_holding.py`:**
  - `test_a_same_code_overlap_recommends_yes_and_still_names_the_same_code` replaces the old hold-first test and covers both a change and a seed (R1).
  - New: `test_an_overlap_hold_waits_only_on_the_same_code` (R3), `test_a_narrowed_hold_sees_the_rest_and_releases_without_them` (R4) and `test_the_hold_record_says_each_id_s_kind` (R5, R7).
  - Updated for the new sentence and the `KINDS:` line: `test_a_small_overlap_offers_yes_first_and_the_hold_second` and `test_an_approving_hold_records_its_run_and_is_vouched`.
- **`tests/test_modules.py`:** new `test_held_kinds_reads_new_records_and_old_ones_read_as_before` (R6). It runs a real `release_state()` on an old approving record and on the same record with `KINDS:`, both vouched, and checks they decide the same.
- **`tests/test_short_questions.py`:** the `held, overlaps only` short-form fact had pinned the old behaviour, a hold on 289 and 290. Under R3 it is now `yes, build once 289 land`, and the fact list adds `Recommended: yes`.
- **R4 was green from the start.** The existing `SEEN:` logic already did what R4 asks, so its test pins that behaviour; the spec expected this ("needs nothing new").

## Broken runs (prove it can fail)

Each break was made with Edit, its test run by name, then restored and run green:

- **R1:** restored the old line `recommended = "hold" if first or any(same_code(w) …)`. The same-code test went red on `assert 'hold' == 'yes'`.
- **R2:** forced `recommended = "yes"`. `test_a_mixed_wait_holds_only_on_depends_on` went red on its answer-order assertion.
- **R3:** reverted to `held_on = holding or waits`. The R3 test went red on `['288', '290'] == ['288']`.
- **R4:** dropped the `SEEN:` line from the body. The R4 test went red on `'SEEN: 290' in lines`.
- **R5:**
  - Dropped the overlap reading from `waits_on()`: red on `KINDS: 288 dependency` against `overlap`.
  - Dropped the old record's kind, separately: red at the approving hold after a plain one.
- **R6:**
  - Returned `{id: None}` for a record with no `KINDS:` line: red on the `plain` shape.
  - Returned the parsed items without the unnamed ids, separately: red on `KINDS: 290 overlap`.
- **R7:** removed the `now["kinds"] is not None` guard. Red on "a rerun over an old record changes no byte".
- **R8 and R9** are proved by the two `checks.md` sections, not suite tests. Both pass with `sdlc.py accept 650`, which reports no warnings. Run in a scratch copy against the base branch's files, both exit 1.

`plan.md` is still the unfilled scaffold, which is allowed for a factory build. `notes.md` has nothing in it.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py -k "hold or held"`: red first (5 failed in `test_holding.py`; `held_kinds` missing in `test_modules.py`), then 153 passed.
- Hold-related tests across `test_board`, `test_factory_agent`, `test_factory_depth`, `test_factory_seed`, `test_gate_queue`, `test_hand_gate`, `test_land`, `test_land_pr`, `test_short_questions`, `test_stage_lifecycle` and `test_supervisor`, run with `-k "hold or held or overlap or recommend or wait or seed"`: 338 passed, 16 skipped, and 1 failure, the stale short-form fact above. After that fix, `tests/test_short_questions.py` alone: 93 passed.
- Final slice run, `test_holding.py`, `test_short_questions.py` and `test_modules.py` with `-k "hold or held or short or overlap or docstring or modules or record"`: 391 passed. `ruff check` and `ruff format` on the five touched Python files: clean.
- Each broken run above was a named single test, red on its assertion, then green once restored.
- `uv run --quiet --script scripts/sdlc.py accept 650`: `"passed": true`, `"warnings": []`. Both checks exit 1 against `HEAD`'s files in a temp dir.
- Searched the docs for every place that restates the record's lines or the recommendation, using `git grep` for `SEEN:\|APPROVES:`, `hold.recommended\|recommends the hold\|hold, first`, `held.md` and `depends_on:` across README.md, docs/, AGENTS.md, plugins/, skills/ and scripts/. Only the factory README, the build skill and `hold.md` restate them, and all three are updated. The `depends_on:` mentions in `docs/REFERENCE.md` are about `After:` seeds and batches, which the spec leaves unchanged.
- `factory.py check 650`: green. `check.sh` stops at the first failure, and both `claude plugin validate --strict` runs, which come after pytest, printed `✔ Validation passed`. The run also warned that the gate mirror's Actions budget is spent, so gates run on this machine until 2027-01-01.
