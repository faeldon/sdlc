# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1921a967-fea1-4219-b6b1-ba05e94a2ad8
Task: review

### Call 1

Command:
    cd .sdlc/work/495-one-record-reader && ls; cat intent.md | head -80; ls build; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 425.2
    Waited: 30.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cat .sdlc/work/495-one-record-reader/checks.md; ls scripts; git status --short | head -20; grep -n "^## \|^R[0-9]\|^[0-9]*\." .sdlc/work/495-one-record-reader/spec.md | head -50
Exit: 0
Output:
     M tests/factory_helpers.py
     M tests/round_gate.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_board.py
    16:## Requirements
    27:1. R1. `scripts/factory_records.py` becomes `scripts/run_records.py` by a git rename, so `git log --follow` keeps its history. The name `factory_records` is gone from the code, the tests and the docs a person reads now. History keeps it:
    28:2. R2. `run_records.py` stays pure, as the module is today:
    36:3. R3. Exactly two scripts load the module, each once, by path, and each binds it as `run_records`:
    41:4. R4. When `sdlc_path()` refuses, `factory.py` runs no command. It exits 1 before it parses its arguments, and prints one line on stderr that holds `sdlc_path()`'s reason. Check: `test_the_factory_refuses_without_its_own_sdlc`, marked `
    42:5. R5. No top-level name is defined both in `run_records.py` and in any of `factory.py`, `landing.py`, `run_state.py`, `autopilot.py`, `evidence.py`, `parking.py` or `holding.py`.
    52:6. R6. Every name read through a binding exists where it is read:
    57:7. R7. The tests that pinned a copy to its original are gone, because R5 does their job now: `test_every_shared_name_is_the_factorys`, `test_the_park_records_names_stay_pinned`, `test_the_hold_records_names_stay_pinned`, `test_the_stall_
    58:8. R8. Every reader reads the same fields as today: `status`, the board, the hand gate, close's measure step, the retrospective's `autonomy` and `spec`, and every `factory.py` command. That includes run folders written before this change
    59:9. R9. The docstrings say where the one reader lives:
    68:10. R10. The docs map say the same:
    76:## Design
    142:## Contracts touched
    156:## Alternatives rejected
    170:## Verification

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_modules.py -k "refuses_without or run_records or shared or define or binding" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 2.24s

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config 2>&1 | head -5; echo "exit $?"
Exit: 0
Output:
    {
      "config_file": ".sdlc/factory.toml",
      "reviewers": [
        "code",
        "security",
    exit 0

### Call 5

Command:
    git grep -n -c factory_records -- scripts plugins tests docs AGENTS.md README.md | head; grep -c sdlc_path AGENTS.md; grep -l run_records.py AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l
Exit: 0
Output:
    tests/fixtures/evidence-327-behaviour.evidence.md:1
    3
           3

