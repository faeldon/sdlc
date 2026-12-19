# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e4948d94-e934-4c1a-a5dc-a1a53d3905c6
Task: land-review

### Call 1

Command:
    ls .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/ .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/build 2>/dev/null; git diff --stat 8ca6e05e4c7249afd78e94f13a8b58eeb6f55822...HEAD
Exit: 0
Output:
     .../runs/session-start.jsonl                       |   9 +
     .../runs/spec-draft.md                             | 203 ++++++
     .../runs/spec-questions.md                         |  12 +
     .../runs/spec-writer.sessions                      |   1 +
     .../runs/step.md                                   |   6 +
     .../spec.md                                        | 203 ++++++
     docs/REFERENCE.md                                  |  35 +-
     plugins/factory/MACHINE.md                         |  59 +-
     plugins/factory/README.md                          |  10 +-
     plugins/factory/scripts/factory.py                 | 126 +++-
     scripts/board.html                                 | 116 ++-
     scripts/factory_records.py                         |  20 +-
     scripts/sdlc.py                                    |  29 +-
     tests/test_board.py                                | 318 ++++++--
     tests/test_factory_gate.py                         | 128 ++++
     tests/test_gate_queue.py                           |  93 ++-
     tests/test_git_reads.py                            |   1 +
     tests/test_machine.py                              |  67 ++
     tests/test_modules.py                              |   6 +-
     53 files changed, 2911 insertions(+), 166 deletions(-)

### Call 2

Command:
    cat .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/checks.md; head -30 .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/build/land-1.gate.md; grep -n "^R[0-9]\|^- \*\*R\|^[0-9]*\. " .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/spec.md | head -40
Exit: 0
Output:
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
    18:1. R1. `factory.py` has a pure `figures_of(system, *texts)`. From each platform's raw text it gives memory **wanted** and **has**, in whole bytes, and the **parts** of wanted, or None.
    34:2. R2. `factory.py`'s `memory_figures()` reads this machine through `figures_of()`.
    40:3. R3. `_read_memory()` keeps four more keys in `MACHINE_READING`, beside `pressure`, `at` and the CPU figures: `mem_wanted`, `mem_has`, `mem_parts` and, where the platform names one, `mem_critical`. When `memory_figures()` gives None or
    51:4. R4. `factory_records.read_reading()` reads the new keys. Each is None unless well formed:
    58:5. R5. The heading line shows `Machine` on the left. On the right, in one span right-aligned to the meter's right edge, it shows:
    73:6. R6. While the reading is no older than `MACHINE_STALE_SECONDS`, no age is shown. Past it:
    79:7. R7. Each figure's hover gives its units and parts, then when it was read. Formats:
    89:8. R8. Under the meter there is one thin bar, class `machine-bar`. It shows only while the reading is fresh and holds at least one ratio.
    96:9. R9. The meter and the bar are always exactly as wide as each other, at any slot count. This fixes bug 2026-12-19-21.
    107:10. R10. `status`'s `Machine` line ends with the same figures, each only when read, then the age after them:
    118:11. R11. `plugins/factory/MACHINE.md` (*Reading what you see*) and `docs/REFERENCE.md` (the hand gate's paragraph, and *The machine's share*, which gains one sentence saying the reading records memory wanted and has, which nothing waits
    184:- **Returning figures, or the level, from `memory_pressure()`.** It is pinned source-for-source to the hand gate's copy, and it is the wait rule's input. Widening it would touch the wait path the constraints fix. A separate `memory_figu
    188:- **Removing the bar** (the subtraction). The bar is where the factory's booking and the machine's load are seen to disagree (6 of 10 slots at 4.3×), which the intent names as the useful signal. Removing the fixed width, not the bar, is
    189:- **Recording GB.** Rounding at write time loses what a later reader might want. Bytes are exact, and display is the reader's.

### Call 3

Command:
    grep -n 'mem ok\|cpu 11.7/10' plugins/factory/MACHINE.md docs/REFERENCE.md; echo; uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -i machine
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/464-machine-strip-reads-cpu-and-memory-alike/.sdlc/work — 1 open, 3 total   today: 2026-12-19
        464  machine-strip-reads-cpu-and-memory-alike → /sdlc:close 464
    ■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · cpu 1.5× (15.3 on 10 cores) · 0m ago
        ⚠  shim gate-jobs: remove in 1.16.0 (plugins/factory/scripts/factory.py _gate_jobs, _machine; scripts/sdlc.py _machine_at)
        411  machine-words-say-what-they-count patch
        417  machine-sharing-explained    none
        444  scratch-repos-survive-a-busy-machine none
        449  machine-reading-carries-cpu-load patch
        459  machine-reading-says-its-age patch
          bug low  [board] The Machine strip's CPU bar stops short of the slot meter on a machine with more than ten slots  (0d)  → /sdlc-factory:build 2026-12-19-21
          idea  [board] Read memory as CPU is read: what is wanted over what the machine has, with a unit and a ratio  (0d)  → /sdlc-factory:build 2026-12-19-22

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_board.py tests/test_gate_queue.py tests/test_modules.py -k "machine or strip or bar or memory or reading" 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 89%]
    ...................................................                      [100%]
    483 passed in 52.70s

## Run 2

Session: 68654d08-d0d5-44f4-a1ab-787f22848748
Task: land-mend
Replaced: 099eaaa9aa96c971

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py status
Exit: 75
Output:
    464-machine-strip-reads-cpu-and-memory-alike: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py status
Exit: 0
Output:
          priority low · idea  [factory] Autopilot levels 2–4: releases, retrospectives, direction  (28d)  → /sdlc-factory:build 2026-11-21-33
        Themes:
          board  4 (1 bug, 2 ideas, 1 nit), oldest 0d
          tests  2 (2 ideas), oldest 0d
          landing  1 (1 idea), oldest 56d
          factory  2 (1 bug, 1 idea), oldest 28d
        1 waiting on earlier seeds
        1 being built
        M24 has nothing left in its groups: /sdlc:retro decides whether it's done
        M25 has nothing left in its groups: /sdlc:retro decides whether it's done
        M31 has nothing left in its groups: /sdlc:retro decides whether it's done
        M32 has nothing left in its groups: /sdlc:retro decides whether it's done

    ■ Release due: major change 428; 15 changes of minor impact or higher  /sdlc:release

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_board.py tests/test_gate_queue.py tests/test_modules.py -k "machine or strip or bar or memory or reading"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 89%]
    ...................................................                      [100%]
    483 passed in 49.05s

