GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed
Scope: bisect
Bisects: 573-evidence-record-keeps-the-tail/build/land-1.gate.md attempt 1
Build: 210acd20e4cc0599
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 5.1
Waited: 5.0
Tree: unchanged

Last 80 lines of its output:

    bringing up nodes...
    bringing up nodes...
    
    FF                                                                       [100%]
    =================================== FAILURES ===================================
    ___________________ test_agents_md_architecture_stays_a_map ____________________
    [gw12] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.venv/bin/python
    
        def test_agents_md_architecture_stays_a_map() -> None:
            """507 R1: under `## Architecture`, up to `## Invariants the tests enforce`, no block between
            blank lines runs past 30 lines, and the section runs to at most 400: a rule's detail goes where
            its pointer leads, so the map never regrows into the rules themselves."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
            start = lines.index("## Architecture")
            section = lines[start : lines.index("## Invariants the tests enforce")]
            blocks, block = [], []
            for line in (*section, ""):
                if line.strip():
                    block.append(line)
                elif block:
                    blocks.append(block)
                    block = []
            longest = max(blocks, key=len)
            assert len(longest) <= MAP_BLOCK_LINES, (
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
                " where its pointer leads"
            )
    >       assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    E       AssertionError: Architecture runs to 402 lines, past 400
    E       assert 402 <= 400
    E        +  where 402 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when it stops being true.', ...])
    
    tests/test_feature_map.py:393: AssertionError
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.venv/bin/python
    
        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [325, 327] == []
    E         
    E         Left contains 2 more items, first extra item: 325
    E         Use -v to get more diff
    
    tests/test_feature_map.py:366: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    2 failed in 4.72s
    check.sh --failed: running pytest alone, on the 2 test ids attempt 1 of the red gate names
