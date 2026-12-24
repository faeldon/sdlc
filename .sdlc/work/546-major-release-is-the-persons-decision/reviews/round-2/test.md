Checking the two round-1 nits against the current tests before I write the verdict.

VERDICT: PASS

## Notes

**The two kept changes are done.**
- `test_release_one_unit` has its own `@pytest.mark.portable` again, and so does the new test above it.
- The R18 test is marked `portable`.
- The real-spec case from my round-1 line wasn't made. `reviews/round-1/verified.md` explicitly leaves it out ("Only the mark is needed, not the added real-spec case"), so I don't raise it again. The prompt's "kept last round" text still quoted the full original line, including that case.

**The rework** changed only decorators in `tests/test_release_units.py` and `tests/test_metrics.py`, going by the builder's report and the current diff. No assertion changed, and no requirement lost its test.

**The run.** `build/round-2.gate.md` records `Verdict: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. The part of its output I saw shows only plugin validation, so I have no suite test count from it.

I ran one command, which gave `5 passed`:

`uv run --group dev pytest -q -m portable tests/test_release_units.py::test_release_one_unit tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text`

**`checks.md`.** The rework didn't change it, so my round-1 reading stands. I expect both *The docs name breaking* and *No skill offers major* to fail without the change and pass with it. Neither was run.

Both round-1 nits are still true:

- NIT: tests/test_metrics.py:2379: no case has a marked or unindented `R<n>` item after a numbered one, so dropping the `REQ_WRAPPED_RE` half of the new condition would likely go unnoticed {tests S low}
- NIT: tests/test_release_pull_request.py:839: the first `shown = _check(root, capsys)` is overwritten before it is read {tests S low}
