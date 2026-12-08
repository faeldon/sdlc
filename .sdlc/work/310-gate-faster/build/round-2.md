All three kept changes and both nits are done, and every test I ran passes. I didn't run the full gate; the script runs it next. In this reply I re-ran the ruff check on its own (clean); nothing else changed since my last report.

**Kept changes**
- **C1 (`test_train_run_ejects_a_gate_fault_and_lands_the_rest`):** done as asked. The check is now `test ! -f aa.txt`, so the first change is the one at fault; the test asserts it is ejected and that the second change lands, and the docstring says so. It also asserts the base's newest commit is `Close` of the second change.
  - One addition: on the first run the undo assertion failed, because the first change never moved and so its ejection had nothing to undo. Moving the base once (`_move(root, 1)`) after the test reads `base` fixes that. The `HEAD^ == base` check still holds for the change's pre-train commit.
- **C2 (`test_train_run_stops_at_a_kept_change_and_resumes`):** done as asked. The first change's landing reviewer now keeps a change. The loop stops at its `eject` with cause `review`, the person ejects it, and the resumed `train --run` re-stacks the second change past it and lands it. The base moves once first, since an unmoved first change gets no landing round to review.
- **C3:** added `test_the_memo_never_keeps_a_working_tree_or_index_read`, marked `portable`. Inside one open memo it reads `status --porcelain`, `ls-files`, `diff --name-only HEAD` and `show :.gitignore`. It then changes the tree and the index with the test's own `_git` and asserts each read gives a new answer.

**Nits**
- **`rev-parse` and `cat-file` index reads:** I added `rev-parse :.gitignore` and `cat-file blob :.gitignore` to the C3 test, and it failed first: `rev-parse` was answered from the memo. `_git_class()` now passes an argument starting with `:` through to git for `show`, `rev-parse` and `cat-file`; the test passes and the docstring says so.
- **`_sdlc()` emptying the memo:** added `test_a_run_of_sdlc_empties_the_memo`. It passed at once because the code already empties the memo, so I took that call out for one run: the test failed, reading the old tip. With the call back in, it passes.

**Named runs**
- The memo tests plus the two reworked loop tests: 10 passed.
- `-m portable -k memo`: 11 passed, which now includes the C3 test.
- Ruff check and format: clean.
- The five fast acceptance checks pass and leave the tree unchanged.

`plan.md`'s work order and tests sections, and `notes.md`'s "The slow train tests" section, now describe the reworked tests. Nothing new was added to `notes.md` for later.

No new decisions this round. The four defaults from round 1 still stand, as do these two lines:
- PERSON: R8: run `checks.md`'s `Slow train tests` on a quiet machine before the yes and confirm no call phase reaches 15 s, the maintainer.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_train.py -k "memo or git_each or within_its_bound or run_of_sdlc_empties or test_train_run_stops_at_a_kept_change_and_resumes or test_train_run_ejects_a_gate_fault_and_lands_the_rest"
$ uv run --group dev pytest -q -m portable -k memo
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ sh /tmp/310/check-2.sh && sh /tmp/310/check-3.sh && sh /tmp/310/check-4.sh && sh /tmp/310/check-5.sh && sh /tmp/310/check-6.sh
