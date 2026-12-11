DECISION: READY

**Why.** Five of the six slow tests now run under 10 s alone, at 8.0, 5.6, 5.6, 2.8 and 2.8 s. The sixth, `test_the_step_memos_change_no_step`, runs 11.6 s, down from 22.5 s. R1 allows that exception, and `notes.md` lists it under `## Over the line` with its time and reason. Each of the six keeps its citation and assertions. Nine drifted files each got a real edit, and `tests/test_factory.py` is untouched, following your R1 direction and your D1 answer. All four reviewers returned PASS, the round gate is green, and the only NITs are docstring and assertion polish.

The person's two steps are timing runs, not stand-ins for a test the repo could run. They are `retro.test_times`'s command on the base and on the branch, with both suite totals recorded in `notes.md`.

**Open items**
- None. Each reviewer's open item is a NIT:
  - code: `tests/test_train.py:2038`, the register-move test's docstring needs a note on which close each idea precedes.
  - test: `tests/test_work_folder.py:66`, an assertion on a linked worktree's `work_dir(tree)` was dropped.
  - test: `tests/test_train.py:2038`, the same docstring point as the code NIT.

**Decisions to confirm**
- R1 and D1 are both ticked, and there is no open default.

**For the person at ship**
- Run `retro.test_times`'s command on the base and on the branch, and record both totals in `notes.md`. The healthy result is a lower total and none of the six in the `slow` list.
- Run `tests/test_board_browser.py` with Chromium. The builder reports 7 passed and none skipped.
- Look first at the diffs to `tests/test_train.py` (the `n=` cuts) and `tests/test_work_folder.py` (the rewritten `test_the_old_folder_is_never_the_change_folder` and `test_the_factory_finds_the_folder_sdlc_finds`).
- The change touches no published interface.
- Nine files are touched, so spec R3's check is the nine D1 leaves.

- IMPACT: none — only tests and the change's own folder changed. Nothing anyone receives is different.

**Each undone item's disposition**
- UNDONE: A train test costs ~7 s per change landed, most of it `factory._sdlc()`'s `sdlc.py` calls and each reading's git calls: a faster landing step would bring `test_the_step_memos_change_no_step` under the line (code, so not this change). → seed: Faster landing step so the train step-memo test fits under 10 s
- UNDONE: `tests/test_decision_alternatives.py` keeps its own copy of `factory_helpers.EVIDENCE`, which `factory_helpers.py`'s docstring says is never copied. → seed: Use factory_helpers.EVIDENCE in test_decision_alternatives.py
- UNDONE: `scripts/trackers/github.py`'s refusal of an issue number a local folder holds says "Keep `ids = "local"`", a key `[archive]` no longer has. → seed: Fix the github tracker's refusal text that names a retired `ids` key
- UNDONE: `tests/test_records_ledger.py`'s `_rows()` reads `row["record"]`, which a `closes` ledger row has none of; no test writes one yet. → seed: Make test_records_ledger `_rows()` handle `closes` ledger rows
- UNDONE: `test_findings.py::test_the_note_says_whether_each_pass_ran` leaves out `docs`, which `PASS_LINES` has. → seed: Add the docs pass to test_the_note_says_whether_each_pass_ran
