# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc1e9d6d-1369-4ee4-a398-011d9d3da77d
Task: review

### Call 1

Command:
    cd .sdlc/work/449-machine-reading-carries-cpu-load && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 432.7
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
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
    cd <path-to-clone>/.claude/worktrees/449-machine-reading-carries-cpu-load && git diff --stat $(git merge-base HEAD main)..HEAD | tail -15; grep -n "_read_cpu\|def _read_memory\|def usable_cores" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    5920:def _read_memory(where: Path, cpu: dict | None = None) -> bool:
    5922:    with `cpu`, the last CPU reading the step took (`_read_cpu()`'s, as it entered or as it last
    6377:        if cores is not None and (seen := _read_cpu()) is None:
    6457:                seen = reading = _read_cpu()
    6550:def _read_cpu() -> dict | None:
    6626:def usable_cores() -> int:

### Call 3

Command:
    git status --short | head; git log --oneline -3; git diff main...HEAD --stat | tail -12; sed -n 5915,5990p plugins/factory/scripts/factory.py
Exit: 0
Output:
        its `runs/` before its first held step."""
        if not (record / MACHINE_WAITS).parent.is_dir():
            return
        with suppress(OSError):
            _record_write(record / MACHINE_WAITS, json.dumps(row) + "\n", append=True)


    def _children_usage() -> tuple[float, int] | None:
        """The CPU seconds (user + system) of this process's children that have ended and been
        waited for, and the largest `ru_maxrss` among them in KiB (360 R2): the operating system's
        own accounting, `getrusage(RUSAGE_CHILDREN)`. `ru_maxrss` is bytes on macOS, KiB on Linux.
        None where there is none (`resource` is POSIX only, imported here alone, R5) or reading it
        fails in any way: measuring never stops a step (R6)."""
        try:
            import resource

            usage = resource.getrusage(resource.RUSAGE_CHILDREN)
            peak = int(usage.ru_maxrss)
            return (
                float(usage.ru_utime) + float(usage.ru_stime),

### Call 4

Command:
    git diff --stat | tail -3; git diff scripts/sdlc.py scripts/factory_records.py scripts/board.html; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_gate_queue.py tests/test_board.py -k "cpu or reading or machine" 2>&1 | tail -8
Exit: 0
Output:
    +        if r.get("load") is not None and r.get("cores") is not None:
    +            cpu = f" · cpu {r['load']:.1f}/{r['cores']}{', stalled' if r.get('stalled') else ''}"
             print(
                 f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
    -            f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}"
    +            f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"
                 if m["used"]
    -            else "\n■ Machine"
    +            else f"\n■ Machine{cpu}"
             )
             if m.get("rules"):
                 print(f"    ⚠  {m['rules']}")
    ........................................................................ [ 16%]
    ........................................................................ [ 33%]
    ........................................................................ [ 49%]
    ........................................................................ [ 66%]
    ........................................................................ [ 82%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    435 passed in 42.16s

