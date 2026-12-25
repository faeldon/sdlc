GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 30ade3f254c2e071
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 366.1
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

      SHARD: 1
      CHANGED:
      CHANGED_SET: false
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    bringing up nodes...
    bringing up nodes...
    
    ........................................................................ [  2%]
    ........................................................................ [  5%]
    ........................................................................ [  8%]
    ........................................................................ [ 11%]
    ........................................................................ [ 14%]
    ........................................................................ [ 17%]
    ........................................................................ [ 20%]
    ........................................................................ [ 23%]
    ........................................................................ [ 26%]
    ........................................................................ [ 29%]
    ........................................................................ [ 32%]
    ........................................................................ [ 35%]
    .........s.............................................................. [ 38%]
    ....................................................F................... [ 41%]
    ........................................................................ [ 44%]
    ........................................................................ [ 47%]
    ........................................................................ [ 50%]
    ........................................................................ [ 53%]
    ........................................................................ [ 56%]
    ........................................................................ [ 59%]
    ........................................................................ [ 62%]
    ........................................................................ [ 65%]
    ........................................................................ [ 68%]
    ........................................................................ [ 71%]
    ........................................................................ [ 74%]
    ........................................................................ [ 77%]
    ........................................................................ [ 80%]
    ........................................................................ [ 83%]
    ...................................sssssssssssssssssssssssssssssss...... [ 86%]
    ..s..................................................................... [ 89%]
    ........................................................................ [ 92%]
    ........................................................................ [ 95%]
    ........................................................................ [ 98%]
    ...........................                                              [100%]
    =================================== FAILURES ===================================
    ___________________ test_agents_md_architecture_stays_a_map ____________________
    [gw0] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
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
    E       AssertionError: Architecture runs to 401 lines, past 400
    E       assert 401 <= 400
    E        +  where 401 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when it stops being true.', ...])
    
    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - AssertionError: Architecture runs to 401 lines, past 400
    assert 401 <= 400
     +  where 401 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when it stops being true.', ...])
    1 failed, 2369 passed, 33 skipped in 329.52s (0:05:29)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - AssertionError: Architecture runs to 401 lines, past 400
    Remote gate red (red at gate (1): pytest): run 51859554405
