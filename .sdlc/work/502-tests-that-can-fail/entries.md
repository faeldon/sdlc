# 502-tests-that-can-fail — entries

## [2026-12-20-43] [idea] A seed's preview names the docs-only round its question names

Left undone by 502-tests-that-can-fail, carried forward when it landed: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names (210's question and preview agree). A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-44] [nit] drive_train's reask branch is never exercised and writes unrecorded

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/train_driver.py`: `drive_train`'s `reask=` parameter is never passed, and its default reask branch, reachable only with no `mend`, writes a reply without `_recorded()`.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/train_driver.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-45] [nit] pin the driver's steps to branches, not a hand list

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_train.py`'s `TRAIN_STEPS <= DRIVER_STEPS` compares two lists kept by hand: a step added to both with no branch in the driver passes.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py, tests/train_driver.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-46] [idea] Test that the docs reviewer's session prompt gets docs_prompt's text

Left undone by 502-tests-that-can-fail, carried forward when it landed: `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`).
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-47] [nit] test_start_routes_a_seed_to_its_form checks only the seed branch

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form` checks only the seed branch of `cli_start`.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_factory_seed.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-48] [nit] the unlisted half of the docs-round omission test can't fail

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_factory_depth.py`: the "unlisted" half of `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` asserts a question that can't name a docs round with no sensitive list.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_factory_depth.py
Cost: S
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-49] [nit] unit tests for repeat_runs, rework_chains, bullet_leads, prompt_keys

Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_indicators.py`: `repeat_runs`, `rework_chains`, `bullet_leads` and `prompt_keys` have no unit test of their own.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.

Theme: tests
Paths: tests/test_indicators.py
Cost: M
Value: low
Raised by: 502-tests-that-can-fail

## [2026-12-20-50] [idea] Rewrite the board's page-text tests that pass when the behaviour breaks

Left undone by 502-tests-that-can-fail, carried forward when it landed: The ~38 board page-text tests the audit named as a softer pattern, left out by the intent.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.
