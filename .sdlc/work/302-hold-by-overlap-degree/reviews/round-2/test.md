VERDICT: PASS

## Notes

**Kept changes: all made.**
- **User's diff config:** both diffs pass `--no-ext-diff --no-textconv --no-color`. `test_a_users_diff_config_changes_no_hunk` sets `diff.external` and `color.ui=always`, and expects `named_fn` touched with `hold` true.
- **Italics:** `test_named_symbols_reads_spans_and_never_a_path` now covers a wrapped italic, italics holding a code span, a `*` inside code, and a blank line ending an italic.
- **Diff against the fork:** a committed edit on 288's branch is asserted.
- **Spans read at the fork:** shifted-line cases cover an edit to `named_fn` and one to `other_fn` only.
- **Insertion rule:** covered by the pure `_hunks()` case and by an insertion inside `named_fn`.
- **Deleted and unread paths:** a deletion, a file that isn't UTF-8 at the fork and `fork=None` are each asserted. The first two check `hold` through `_wait()`.
- **Heading match and `function` lines:** covered for case, backticks, `*`, whole word against part of a word, JS `function` and `export function`, and a non-layout `.md` section edit that holds.

**Nit handed to the builder:** done. The sensitive, non-holding wait now asserts `hold is False`.

**Nit from round 1, still true:**
- NIT: tests/test_factory.py: nothing shows `sensitive` is read from the base branch's config rather than a worktree's, since every tree inherits the same file {tests S low}

**Checks:** the change has no `checks.md`.

**Runs:**
- **Gate:** `build/round-2.gate.md` records PASS for `./check.sh`, exit 0, tree unchanged. The kept last 80 lines show only plugin validation, so I have no suite test count from it.
- **Named tests:** I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py -k "named_symbols or symbol_spans or heading_matches or hunk_is_read or same_code or against_the_fork or diff_config or deleted_or_unread or shown_with_its_measure"`, which gave 10 passed and 23 deselected.
