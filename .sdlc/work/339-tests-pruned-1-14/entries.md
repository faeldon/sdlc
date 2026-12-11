# 339-tests-pruned-1-14 — entries

## [2026-12-12-3] [idea] Faster landing step so the train step-memo test fits under 10 s

Left undone by 339-tests-pruned-1-14, carried forward when it landed: A train test costs ~7 s per change landed, most of it `factory._sdlc()`'s `sdlc.py` calls and each reading's git calls: a faster landing step would bring `test_the_step_memos_change_no_step` under the line (code, so not this change).
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.

## [2026-12-12-4] [idea] Use factory_helpers.EVIDENCE in test_decision_alternatives.py

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `tests/test_decision_alternatives.py` keeps its own copy of `factory_helpers.EVIDENCE`, which `factory_helpers.py`'s docstring says is never copied.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.

## [2026-12-12-5] [idea] Fix the github tracker's refusal text that names a retired `ids` key

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `scripts/trackers/github.py`'s refusal of an issue number a local folder holds says "Keep `ids = "local"`", a key `[archive]` no longer has.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.

## [2026-12-12-6] [idea] Make test_records_ledger `_rows()` handle `closes` ledger rows

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `tests/test_records_ledger.py`'s `_rows()` reads `row["record"]`, which a `closes` ledger row has none of; no test writes one yet.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.

## [2026-12-12-7] [idea] Add the docs pass to test_the_note_says_whether_each_pass_ran

Left undone by 339-tests-pruned-1-14, carried forward when it landed: `test_findings.py::test_the_note_says_whether_each_pass_ran` leaves out `docs`, which `PASS_LINES` has.
See .sdlc/work/339-tests-pruned-1-14/notes.md in its commit.
Raised 2026-12-12.
