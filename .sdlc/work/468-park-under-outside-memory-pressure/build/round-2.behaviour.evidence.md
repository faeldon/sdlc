# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a139156d-e7b4-4610-bfb4-dcae7d00d340
Task: review

### Call 1

Command:
    ls .sdlc/work/468-park-under-outside-memory-pressure .sdlc/work/468-park-under-outside-memory-pressure/build; cat .sdlc/work/468-park-under-outside-memory-pressure/checks.md; git status --short | head -20
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_git_reads.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_sdlc.py

### Call 2

Command:
    sed -n 1,80p .sdlc/work/468-park-under-outside-memory-pressure/intent.md
Exit: 0
Output:
    - A reviewer reply that came back UNRUN because of outside pressure isn't counted against the
      role's one mend.
    - `/sdlc:status`'s Machine line and the board's Machine strip name the largest process outside the
      factory while pressure holds (`memory held by fseventsd, 8.1 GB`), so the person sees the cause.
    - Process names stay local: they appear in the reading, `status` and the board, and never in a
      commit, trailer, metric, issue or retrospective figure.
    - Tests prove each case on every platform's reading, with stand-in readings, never this machine's.

    ## Adds or removes

    Adds the factory's own share and the outside culprit to the machine reading, one more cause of a
    park, and a line in `status` and on the board. Nothing underneath does it instead: the gate's
    `MEMORY_BUSY` park already covers gates, and this extends the same park to agent sessions rather
    than adding a mechanism; removing the per-command wait would lose the case where the pressure is
    the factory's own and clears by itself.

    ## Affected

    - **Area:** the factory's machine admission and parking, `status`'s Machine line, the board's
      Machine strip.

### Call 3

Command:
    grep -n "culprit" scripts/board.html | head -30; grep -n "def culprit_line" -A30 scripts/sdlc.py; grep -n "outside the factory" docs/REFERENCE.md; cat .sdlc/work/468-park-under-outside-memory-pressure/build/round-2.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: fa8d77fa6984107b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 370.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent

### Call 4

Command:
    sed -n 1355,1430p scripts/board.html; grep -n "culprit_line" scripts/sdlc.py; sed -n 1285,1296p docs/REFERENCE.md
Exit: 0
Output:
    }

    // A change's number from its folder name (455 R6): its leading digits, for display alone, never
    // to match a change by.
    function changeNumber(name) {
      const m = /^\d+/.exec(String(name));
    13867:def culprit_line(reading: dict) -> str | None:
    13926:    culprit = culprit_line(reading)
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`, ending with the last reading's figures, each only when read, then its age:
    `· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`, with `, stalled`,
    `, pressure` or `, critical` inside the brackets while the reading says so. While the last reading
    says pressure and names the largest process outside the factory, `status` prints `Machine`, its
    age included, even with no slot held, and under it `memory held by <name>, <x> GB; the factory's
    own steps hold <y> GB`; the board's strip says the same on a line of its own under the meter and
    bar, muted once the reading is stale (`plugins/factory/README.md`, *Parked under memory held
    outside the factory*). The board's Machine
    strip, one row under its header, shows three parts. Machine is one heading line, `Machine cpu
    1.2× · mem 1.1×`, each figure wanted over has: the load average over the cores, and memory wanted
    (on macOS wired, anonymous and compressed pages plus swap used; on Linux what's not available

### Call 5

Command:
    sed -n 13900,13945p scripts/sdlc.py
Exit: 0
Output:
        culprit = culprit_line(reading)
        if m and (m["used"] or m.get("rules") or culprit):
            kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
            by = m["by_admission"]
            r = m.get("reading") or {}
            cpu = ""
            if r.get("load") is not None and r.get("cores") is not None:
                load, cores, stalled = r["load"], r["cores"], ", stalled" if r.get("stalled") else ""
                cpu = f" · cpu {load / cores:.1f}× ({load:.1f} on {cores} cores{stalled})"
            if r.get("mem_wanted") is not None and r.get("mem_has") is not None:
                wanted, has = r["mem_wanted"], r["mem_has"]
                note = ", pressure" if r.get("pressure") else ""
                note = ", critical" if r.get("mem_critical") else note
                cpu += f" · mem {wanted / has:.1f}× ({_gb(wanted)} GB of {_gb(has, True)}{note})"
            # The culprit's line too is dated by it, so an old one never reads as current (468).
            if (cpu or culprit) and (taken := factory_records._run_time(r.get("at"))):
                cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
            print(
                f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" -k "culprit or outside" tests/test_board.py tests/test_sdlc.py tests/test_factory_park.py tests/test_machine.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 39.92s

### Call 7

Command:
    grep -c "reg-problem" scripts/board.html; grep -c "deploy-failed" scripts/board.html; grep -n "flag" scripts/board.html | head -5; grep -c "under pressure with whose memory it is" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2
    2
    767:  flag: [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5" }]],
    768:  "flag-check": [["path", { d: "M3.5 14.5V2M3.5 2.5h8.5l-2 3 2 3H3.5M8.5 12.5l1.5 1.5 3-3.5" }]],
    1004:const YOURS_ICONS = { stop: "landing stopped", flag: "escalated", wrench: "answers not built",
    1005:  "flag-check": "escalation answered", check: "approved" };
    1

