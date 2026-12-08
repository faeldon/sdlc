VERDICT: PASS

## Notes

No nits. The rework makes nothing in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` false, and it adds nothing a reader needs from them.

- **`factory.py`:** the only new behaviour in the rework is that `show`, `rev-parse` and `cat-file` of an index path (`:<path>`) now bypass the memo. This is internal, and `_git_class()`'s docstring says so.
- **`tests/test_train.py`:** the four docs name none of the reworked or added tests.
- **The three changes kept last round are all made**, judged by reading the tests:
  - `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now makes the first change the faulty one and asserts the second lands.
  - `test_train_run_stops_at_a_kept_change_and_resumes` keeps a change in the first one and asserts the resumed run lands the second.
  - `test_the_memo_never_keeps_a_working_tree_or_index_read` is added and marked `portable`.

**Done well:** the docstrings of the two reworked loop tests say which change is at fault and which one lands, matching their assertions.

**Read:**
- The round 1 docs review, `build/round-2.md` and `decisions.md`.
- `git status`, and the diff of the scripts, `.sdlc/evidence.py` and `tests/factory_helpers.py`.
- The reworked and added tests in `tests/test_train.py`.
- The four named docs and `plugins/factory/README.md`, searched by grep for the memo and the reworked test names, not read end to end. `AGENTS.md` was also in my context in full.

I ran no tests or gate.
