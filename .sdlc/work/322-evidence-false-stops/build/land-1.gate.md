GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: afa0706714d5c9e9
Exit: 1
Seconds: 467.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 60%]
    ........................................................................ [ 61%]
    ........................................................................ [ 62%]
    ........................................................................ [ 64%]
    ........................................................................ [ 65%]
    ........................................................................ [ 66%]
    ........................................................................ [ 68%]
    ........................................................................ [ 69%]
    ........................................................................ [ 70%]
    ........................................................................ [ 72%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 88%]
    .........................................s.............................. [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 93%]
    ........................................................................ [ 94%]
    ...............................................F........................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ........................................................                 [100%]
    =================================== FAILURES ===================================
    _________ test_factory_records_reads_file_or_empty_through_one_helper __________
    [gw4] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/322-evidence-false-stops/.venv/bin/python
    
        def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
            """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
            so the file-or-empty reads are UTF-8 with `errors="replace"` in one place; only the strict
            readers named here keep their own read, each saying why beside it."""
            kept_apart = {"open_ledger", "_terms"}
            tree = _tree(RECORDS_PY)
            found = [
                (fn.name, n.lineno)
                for fn in tree.body
                if isinstance(fn, ast.FunctionDef) and fn.name not in kept_apart | {"_text_or_empty"}
                for n in ast.walk(fn)
                if isinstance(n, ast.IfExp)
                and "read_text" in ast.unparse(n.body)
                and "is_file" in ast.unparse(n.test)
            ]
    >       assert not found, f"a file-or-empty read outside `_text_or_empty()`: {found}"
    E       AssertionError: a file-or-empty read outside `_text_or_empty()`: [('spec_running', 506)]
    E       assert not [('spec_running', 506)]
    
    tests/test_modules.py:1724: AssertionError
    _____ test_every_portable_test_s_helpers_name_their_encoding[test_land.py] _____
    [gw13] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/322-evidence-false-stops/.venv/bin/python
    
    test_file = PosixPath('<path-to-clone>/.claude/worktrees/322-evidence-false-stops/tests/test_land.py')
    
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_land.py: a portable test's helper names no encoding at ['_land_round:5165', '_land_round:5166', '_land_round:5169', '_land_round:5172']
    E       assert ['_land_round...d_round:5172'] == []
    E         
    E         Left contains 4 more items, first extra item: '_land_round:5165'
    E         Use -v to get more diff
    
    tests/test_windows.py:444: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]
    2 failed, 5327 passed, 55 skipped in 467.03s (0:07:47)
