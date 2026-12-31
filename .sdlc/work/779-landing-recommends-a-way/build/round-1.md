I've built change 779, and the full gate passed. Where both ways are offered, the landing question now recommends one. `yes, land directly` comes first for two or more changes on a base that names a `[commands] check`. The plain `yes` comes first for one change, or for any number when the base names no check. Everything is uncommitted.

## Slices built

1. **Answer order (R1, R2)**:
   - `land_question()` gains `checked: bool = True` and puts `yes, land directly` first only when `_recommends(n, checked)` gives `direct`.
   - `_recommends()` is a new pure helper that returns `direct`, `pr` or `unchecked`.
   - Its local list of changes with acceptance checks was also named `checked`, so I renamed it `with_checks`.
   - `details` still stops before the answers, so it is byte for byte as before (R6).
2. **The recommendation sentence (R3–R5)**:
   - `land_short()` gains the same keyword. In its existing direct-offered branch, right after `DIRECT_SHORT`, it adds the sentence `_recommended()` builds.
   - The wording lives in seven constants: `DIRECT_RECOMMENDED`, `PR_RECOMMENDED`, `UNCHECKED_RECOMMENDED`, `DIRECT_CHECKS_AFTER`, `PR_CHECKS_NAMED`, `EACH_CHECKS_NAMED` and `PR_RULES`.
   - A question that doesn't offer the direct answer never reaches this code (R7).
3. **Wiring**: `cmd_land_check()` now keeps the base-check reading as `local`, separate from `gated = local or bool(pr_gate)`, and passes `checked=local` to both builders. The count is `len(batch)`, as before (R8).
4. **Docs (R10)**:
   - `pr.md`'s `yes, land directly` paragraph gives both dialog orders and says the opening carries the script's `Recommended:` sentence, which approves nothing.
   - `docs/REFERENCE.md`'s *A direct train* paragraph and `plugins/factory/README.md`'s direct-landing sentence say which answer is recommended in each case.
   - None of them gives a host's timings.
   - R10 is proved by a check in `checks.md`, not a test in the suite.

## Tests (`tests/test_land_direct_train.py`)

- `_host()` gains `check=` and `land=`, and `_land_check()` gains `names=`.
- **R1**: `test_a_qualifying_account_is_offered_the_direct_answer` now expects the dialog `yes, land directly / yes / yes, with a change / show the details`.
- **R2**: new `test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base`, three cases. Each asserts today's dialog, which recommendation sentence the opening carries, and that `details` holds no recommendation.
- **R3–R5**: new `test_the_opening_recommends_one_answer_and_says_why`, 8 cases: one or two changes, base check or not, named checks or none. Each asserts the exact sentence right after `DIRECT_SHORT`, that the other five sentences are absent, and that the opening still begins `Yes proposes <n> change…`. All six expected sentences are written out word for word in the test.
- **R6**: `test_the_direct_terms_name_the_push_and_no_pull_request` adds `"Recommended:" not in details`.
- **R7**: `test_the_question_is_today_s_unless_direct_is_offered` is unchanged, `TODAY` fixtures included.
- **R8**: new `test_the_count_is_the_batch_the_question_names` (`001 002`, then `001`) and `test_the_count_is_after_the_batch_limit` (`[land] batch = 1`).
- **R9**: new `test_a_one_change_question_records_the_offer_too`, with and without a base check. `test_way_direct_refuses_at_begin` and the marshal test are untouched and still pass.

## Proof each test can fail

Each break was made with Edit, run by test name, seen failing on an assertion, then reverted and seen green:

- **R1**: put the direct-first answer string back to today's order. The qualifying-account test and the count test went red.
- **R2**: removed the `if not checked: return "unchecked"` branch. The unchecked R2 case and the four unchecked R3 cases went red.
- **R2 / R8**: changed `n >= 2` to `n >= 1`. The one-change R2 case, both one-change R3 cases and both count tests went red.
- **R3 / R4**: set `names = None` in `_recommended()`. The four named-checks cases went red on the sentence assertion.
- **R5**: dropped the `DIRECT_SHORT` line from the opening. The opening test went red.
- **R6**: added the sentence to the `details`. The opening test (its `land_question` check) and the R2 test went red.
- **R7**: moved the sentence outside the offered branch. Four `TODAY` cases went red; the local one passed, since it isn't `pr`.
- **R9**: recorded the offer only for two or more changes. Both cases first failed on a `KeyError`, so I changed the test to read `record.get("direct")`, and both then failed on the assertion.
- **Wiring**: passed `checked=True` to `land_short()`. At first the R2 test still passed, so I added the assertion on the opening's sentence, and its two unchecked cases then went red.
- **R10** is proved by the `checks.md` check, so it needed no break.

## Left as is

- `plan.md` is still the unfilled scaffold, which a factory build may leave; I wrote no plan.
- My hand run of `factory.py accept 779` wrote `build/land-accept.md` into the change folder.
- `notes.md`: nothing.
- `SKILL.md` needed no edit, as the spec said.
- No skip-review lines: `landing.py` is a sensitive path.
- No decisions raised.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly`, before the code: 11 failed for the expected reasons (the R1 order, then `land_short()` taking no `checked` keyword); 40 passed.
- After the code: `pytest tests/test_land_direct_train.py -n 4`, 51 passed. With `tests/test_land_pr.py` added, 123 passed.
- Each break above was run with `pytest tests/test_land_direct_train.py -k <test>`, red then green.
- `factory.py accept 779`: the first attempt failed, because the timings line matched the docs' existing "30 minutes" timeouts and a warning flagged a line-by-line grep. I narrowed it to the intent's figures, read whole-file, and the second attempt passed with no warnings.
- `ruff format` and `ruff check` on both files: clean, after replacing a `zip()` that rule B905 flagged.
- `factory.py check 779`: green, ending `✔ Validation passed`. A rerun said the code had already passed and ran nothing.
- Docs search: `git grep -n "land directly"` over `docs/`, `README.md`, `plugins/factory/README.md` and the land skill, plus `git grep -n "after the other yes"`. The only places that restate the dialog order are the three files I edited and `land_question()`'s docstring, also updated.
