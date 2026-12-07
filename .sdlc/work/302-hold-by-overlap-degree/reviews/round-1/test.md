VERDICT: CHANGES

- CHANGE: tests/test_factory.py: R4's "diff against the open change's fork" has no test that would fail without it. Every open-change edit in the 302 tests is uncommitted, so `overlap_of()` diffing against `HEAD` would still pass. Add one that commits the edit to `named_fn` on 288's branch and asserts `touched == ["named_fn"]` and `hold` true.
- CHANGE: tests/test_factory.py: R4's "the span is read from the file at the fork" has no test. Every edit keeps the line numbers, so reading spans from the worktree's text would still pass. Add one where 288 inserts several lines above `named_fn` and also edits its body, and one where the same shift comes with an edit to `other_fn` only. Assert `touched` for each.
- CHANGE: tests/test_factory.py: R4's insertion rule (`-a,0` lies at old line `a`) has no test, since every hunk in the tests is a one-line replacement. Add a pure `_hunks()` case for `-a,0`, `-a` and `-a,n`, or a pure insertion inside `named_fn` that asserts it is touched.
- CHANGE: tests/test_factory.py: R4's "a deleted path touches every span it had", also a spec edge case, has no test. Removing the `else: out["touched"] = named` branch would fail nothing. Add one where 288 unlinks `src/run_state.py` and assert `touched == ["named_fn"]` and `hold` true.
- CHANGE: tests/test_factory.py: the spec's error-path edge case (git can't read a path, so it is `unread` and the wait holds) is tested only as wording, from a hand-built dict. Nothing fails if `overlap_of()` never sets `unread` or `waits_on()` drops `o["unread"]` from `hold`. Add one with a named file that isn't UTF-8 at the fork and assert `unread` and `hold` true. Also cover `overlap_of(tree, None, …)`: from reading the code, the `numstat` call at `factory.py` passes `None` to git without the `if fork` guard its neighbours have, so it would raise `TypeError` instead of returning `unread`.
- CHANGE: tests/test_factory.py: R3's heading match (ignoring case, `` ` `` and `*` removed, or the symbol as a whole word) and its `function` lines have no test. The only heading match tested is exact, and it is on a rewrap. Add cases for a heading differing in case and carrying backticks, for a symbol inside a longer heading but not as part of a word, and for a JS `function` or `export function` span. Include one non-layout edit to a named `.md` section that asserts `hold` true.

## Notes

- NIT: tests/test_factory.py: `test_each_wait_is_shown_with_its_measure` builds a sensitive, non-holding wait but never asserts `wait["hold"] is False`, so R6's "`sensitive` never decides" is unpinned {tests S med}
- NIT: tests/test_factory.py: nothing shows `sensitive` is read from the base branch's config rather than a worktree's, since every tree inherits the same file {tests S low}

**Well covered:**
- R1's full entry shape.
- R2, including the path exclusion.
- R3's end lines for a nested `def`, a multi-line literal and a `##` followed by `###`.
- R5.
- R6's five cases.
- R7's four wordings.
- R8.
- R9, in both the change and seed forms.
- R11.

R10's narrowed 291 comparisons still pin `change` and `why`.

**Checks:** the change has no `checks.md`.

**Run:** the gate record (`build/round-1.gate.md`) says `GATE: PASS`, `./check.sh`, exit 0. Its last 80 lines show only plugin validation, so I have no pytest count from it. I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py -k "overlap or touched or layout_only or same_code or measure or symbol or small_overlap or mixed_wait or hold_rule"`: 10 passed, 18 deselected.
