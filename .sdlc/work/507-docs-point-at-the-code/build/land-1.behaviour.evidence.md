# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c8a91b52-eef8-432e-9c4a-80bfd5b4747f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/507-docs-point-at-the-code .sdlc/work/507-docs-point-at-the-code/build; git diff --stat 483aa447088e486d0d31bdc94e4f6a23a51424ca...HEAD | tail -20
Exit: 0
Output:
     .../runs/spec-questions.md                         |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/507-docs-point-at-the-code/runs/step.md |    6 +
     .sdlc/work/507-docs-point-at-the-code/spec.md      |  146 ++
     AGENTS.md                                          |  234 +--
     docs/CONTRIBUTING.md                               |    6 +
     docs/REFERENCE.md                                  |   10 +-
     plugins/factory/README.md                          |   95 ++
     tests/test_board.py                                |   13 +-
     tests/test_factory_decisions.py                    |    4 +-
     tests/test_factory_docs.py                         |   27 +
     tests/test_factory_gate.py                         |    2 +-
     tests/test_feature_map.py                          |   64 +
     tests/test_land.py                                 |    5 +-
     tests/test_machine.py                              |    2 +-
     tests/test_metrics.py                              |   45 +
     tests/test_modules.py                              |   61 +-
     tests/test_records_ledger.py                       |    8 +-
     tests/test_skills.py                               |    8 +-
     52 files changed, 3333 insertions(+), 226 deletions(-)

### Call 2

Command:
    cat .sdlc/work/507-docs-point-at-the-code/checks.md; sed -n 1,146p .sdlc/work/507-docs-point-at-the-code/spec.md; cat .sdlc/work/507-docs-point-at-the-code/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 65faa2f83ea9c646a7e6cc367202840f7a8f21c0
    Changed: 96c5589422c56d9193f3c474880e7be2554d4a60ffbf286b5f3887d9e878b43d
    Build: 915566e6b763471e
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 282.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_metrics.py tests/test_factory_docs.py -k "agents_md or every_factory_module or reference or run_record or constant or reads_of" 2>&1 | tail -8; uv run --group dev pytest -q tests/test_modules.py -k every_factory_module 2>&1 | tail -3; awk '/^## Architecture/{a=NR} /^## Invariants the tests/{print NR-a}' AGENTS.md
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 2.94s
    .                                                                        [100%]
    1 passed, 182 deselected in 32.34s
    354

### Call 4

Command:
    git diff 483aa447088e486d0d31bdc94e4f6a23a51424ca...HEAD --name-only -- '*.py' ':!tests' ; git diff 483aa447088e486d0d31bdc94e4f6a23a51424ca...HEAD --name-only -- .claude/CLAUDE.md; ls plugins/factory/scripts
Exit: 0
Output:
    __pycache__
    autopilot.py
    evidence.py
    factory.py
    holding.py
    landing.py
    machine_pool.py
    parking.py
    patch_round.py
    run_state.py
    train.py

### Call 5

Command:
    git diff 483aa447088e486d0d31bdc94e4f6a23a51424ca...HEAD -U0 -- AGENTS.md | grep '^@@' | tail -3; grep -rn "core's cop\|board's cop\|board's pinned" tests/*.py | head -3; git diff 483aa447088e486d0d31bdc94e4f6a23a51424ca...HEAD -- tests | grep -E '^-\s*def test_' | head
Exit: 0
Output:
    @@ -355,190 +355,44 @@ settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for int
    tests/test_board.py:356:    board's copy and the factory's alike, and the card still reads."""
    tests/test_board.py:3458:    the factory words it: the board's copies, pinned."""
    -def test_agents_md_names_every_state_write_and_factory_read() -> None:

### Call 6

Command:
    sed -n 350,358p tests/test_board.py; sed -n 3452,3462p tests/test_board.py
Exit: 0
Output:
        assert mine["usd"] == 0.85 and mine["duration_ms"] == 91500


    @pytest.mark.portable
    def test_a_cost_file_with_a_byte_that_wont_decode_reads(repo) -> None:
        """401 (2026-12-08-32): a line holding a byte that won't decode is an unknown line, in the
        board's copy and the factory's alike, and the card still reads."""
        folder = repo / ".sdlc" / "work" / "003-draft-export"
        good = json.dumps({"session": "s-1", "role": "builder", "cost_usd": 0.5}).encode()
        ]  # fmt: skip


    @pytest.mark.portable
    def test_the_boards_problem_words_are_the_factorys(tmp_path) -> None:
        """145 R27: a reply or a decision with no answer the script reads is worded on the card as
        the factory words it: the board's copies, pinned."""
        assert sdlc.run_records.no_verdict(2, "code") == factory._no_verdict(2, "code")
        assert sdlc.run_records.no_verdict(1, "test", "land") == factory._no_verdict(1, "test", "land")
        assert "holds no VERDICT: PASS or VERDICT: CHANGES the script reads" in factory._no_verdict(
            1, "code"

## Run 2

Session: 7f3de7e7-1f09-4c0a-9282-722ea3c91d32
Task: land-mend
Replaced: ca79200c7bdb51b8

### Call 1

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_metrics.py tests/test_factory_docs.py -k "agents_md or every_factory_module or reference or run_record or constant or reads_of"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 27.16s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_modules.py -k every_factory_module
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 182 deselected in 0.04s

