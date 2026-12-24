The temp-path fix is built as one slice: a path that directly follows a mark is no longer marked again. 544's test now passes with `TMPDIR=/tmp` as well as without it. I ran the affected test files, not the whole suite.

**The change**
- `_marked()` in `scripts/run_records.py` now has a negative lookbehind for each mark's closing text. A redirect's `>` still lets the path after it be marked.
- **Beyond the Approach:** it names three marks, and I also cover `<user>`. Otherwise `<tmp>/pytest-of-<user>/tmp.a1` would still be marked twice, which the Outcome rules out.
- There is no `plan.md`, since this is Tier 1 with one source file and two test files. Nothing is left for `notes.md`.

**Tests, and how each was seen to fail**
- **Marked twice** (`test_a_path_right_after_a_mark_is_not_marked_again`): with the temp folder at `/tmp`, text marked twice reads the same both times. It went red without the lookbehinds (`<tmp><tmp>.a1/host`), and again with only `<user>` left out.
- **Two spellings** (`test_a_temp_folder_with_two_spellings_is_marked_once`): this covers `/private/tmp` and `/tmp`. It went red without the lookbehinds.
- **Still marked** (`test_a_redirect_s_path_is_still_marked`): this covers a line's start, a space, a quote, `=` and `>`, with `/var/tmp` and `/tmpfoo` left alone. It passed before the fix, so I broke the code to refuse any `>` and it went red.
- **544's test** now runs with both the machine's own temp folder and `/tmp`. The `/tmp` case went red without the lookbehinds.

The first three tests patch the temp folder and what it resolves to, so they don't depend on the machine. All the breaks were put back before the final runs: 249 passed with `TMPDIR=/tmp`, 257 without it (that run adds `test_nothing_local.py`), and ruff is clean.

**Not shown yet:** CI's Linux job can only go green once this is pushed. The `TMPDIR=/tmp` run is the local stand-in for it.

The diff changes no count or list that the docs restate.

## Evidence

```
$ TMPDIR=/tmp uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py
$ uv run --quiet --group dev pytest -q tests/test_evidence_record.py tests/test_factory_gate.py tests/test_nothing_local.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
```
