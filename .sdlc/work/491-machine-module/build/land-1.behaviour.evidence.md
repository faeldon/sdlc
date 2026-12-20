# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a5227ce5-23a0-4779-bf12-6d69d675878c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/491-machine-module .sdlc/work/491-machine-module/build; git diff --stat d9eb8a63678ee8f42134bf76a3b5b04a038deb6f...HEAD | tail -20
Exit: 0
Output:
     scripts/sdlc.py                                    |   32 +-
     tests/conftest.py                                  |    5 +-
     tests/round_gate.py                                |    1 +
     tests/test_board.py                                |   46 +-
     tests/test_board_browser.py                        |    8 +-
     tests/test_factory_gate.py                         |   61 +-
     tests/test_factory_loop.py                         |    2 +-
     tests/test_factory_park.py                         |   40 +-
     tests/test_factory_ui.py                           |    5 +-
     tests/test_gate_queue.py                           |  187 +-
     tests/test_git_reads.py                            |    6 +-
     tests/test_hand_gate.py                            |   83 +-
     tests/test_machine.py                              |  599 ++---
     tests/test_metrics.py                              |    8 +-
     tests/test_modules.py                              |  138 +-
     tests/test_suite_shape.py                          |    2 +-
     tests/test_train.py                                |    8 +-
     tests/test_unrun.py                                |   14 +-
     tests/test_windows.py                              |    9 +
     67 files changed, 6083 insertions(+), 1768 deletions(-)

### Call 2

Command:
    sed -n 1,80p .sdlc/work/491-machine-module/spec.md
Exit: 0
Output:
    - **The budget and weights.** `_machine`, `machine_of`, `step_weight`.
    - **The queue and slots.** `read_ticket`, `read_urgent`, `queue_order`, `gate_turns`, `slot_range`, `slot_pick`, `take_plan`, `gate_dependents`, `_take_ticket`, `_drop_ticket`, `_drop_pair`, `_live_tickets`, `gate_queue_at`, `_take_place`,
    - **The holds and records.** `_whole`, `read_hold`, `_note_cause`, `_note_ticket`, `_take_hold`, `_clear_dead_holds`, `_append_wait`, `_children_usage`, `_use_start`, `_use_end`, `_append_history`, `_history_rows`.
    - **The fit.** `usable_cores`, `machine_share`, `held_weight`, `_row_cores`, `measured_cores`, `fit_weight`, `_read_cpu`, `_cpu_busy`, `_waiting_cores`.
    - **The readings.** `_read_memory`, `_short_of_memory`, `pressure_of`, `memory_pressure`, `figures_of`, `memory_figures`, `processes_of`, `memory_split`, `outside_pressure`, `process_list`, `_factory_roots`, `cpu_of`, `cpu_reading`.

    ### How the module is shaped

    The module follows `holding.py`'s pattern:

    - It starts with `from __future__ import annotations`, its own standard-library imports and `factory = None`.
    - Every name it shares with the script is read as `factory.<name>` when it runs. That covers the constants, `_READING`, `_LAST_READING`, `_COMMON_DIRS`, the two exception classes, `_utc_now`, `_git_forget`, `depends_ids`, `factory.holding.h
    - Its own functions call each other by bare name, so a stand-in set on `factory.machine_pool` reaches them.
    - Platform modules (`resource`, `ctypes`) stay imported inside the functions that use them.

    In `factory.py`:

    - **The loader.** `_load_machine_pool()` sits beside `_load_parking()` and `_load_holding()` and is built the same way, `_memo_commands` included.
    - **Call sites.** Each call from code that stays reads `machine_pool.<name>`. For example, `_load_config`'s `machine_pool._machine(root)`, and `agent_hold`'s `machine_pool.step_weight` and `machine_pool.machine_slots`.

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py tests/test_gate_queue.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 35%]
    ........................................................................ [ 47%]
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    ........................................................................ [ 83%]
    ........................................................................ [ 94%]
    ...............................                                          [100%]
    607 passed in 71.59s (0:01:11)

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py machine 2>&1 | head -5; grep -c . plugins/factory/scripts/machine_pool.py; grep -n "^factory = None" plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    usage: factory.py [-h]
                      {config,start,seed,open-seed,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,a
                      ...
    factory.py: error: argument cmd: invalid choice: 'machine' (choose from config, start, seed, open-seed, fresh, verdicts, decisions, ask, carry, defuse, snapshot, gate, check, park, shots, write-spec, stage, hold, urgent, restart, upgrade, m
    1196
    66:factory = None

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config 2>&1 | head -15
Exit: 0
Output:
    {
      "config_file": ".sdlc/factory.toml",
      "reviewers": [
        "code",
        "security",
        "test",
        "behaviour"
      ],
      "rounds": 3,
      "light": {
        "reviewers": [
          "code"
        ],
        "rounds": 2,
        "chosen": false

### Call 6

Command:
    cat .sdlc/work/491-machine-module/move_check.py | head -30; grep -c 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md; grep -c 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md
Exit: 0
Output:
    import ast
    import subprocess
    import sys
    from pathlib import Path

    SCRIPTS = "plugins/factory/scripts"
    FACTORY, MODULE = f"{SCRIPTS}/factory.py", f"{SCRIPTS}/machine_pool.py"
    LANDING, AUTOPILOT = f"{SCRIPTS}/landing.py", f"{SCRIPTS}/autopilot.py"
    LOADER = "_load_machine_pool"
    DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *args], capture_output=True, check=False)


    def base() -> str:
    1
    0

### Call 7

Command:
    cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -cE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'
Exit: 0
Output:
    0

