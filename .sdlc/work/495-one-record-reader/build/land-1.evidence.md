# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d034900e-9115-4424-b4fd-910a03ad335f
Task: train-resolve

### Call 1

Command:
    git status --short | head -50; git diff --name-only --diff-filter=U; grep -c '^<<<<<<<' docs/REFERENCE.md plugins/factory/scripts/factory.py scripts/run_records.py scripts/sdlc.py tests/test_factory_ui.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py tests/test_modules.py
Exit: 0
Output:
    M  plugins/factory/scripts/parking.py
    M  plugins/factory/scripts/run_state.py
    docs/REFERENCE.md
    plugins/factory/scripts/factory.py
    scripts/run_records.py
    scripts/sdlc.py
    tests/test_factory_ui.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_machine.py
    tests/test_modules.py
    docs/REFERENCE.md:1
    plugins/factory/scripts/factory.py:16
    scripts/run_records.py:4
    scripts/sdlc.py:3
    tests/test_factory_ui.py:1
    tests/test_gate_queue.py:8
    tests/test_hand_gate.py:5
    tests/test_machine.py:19
    tests/test_modules.py:1

### Call 2

Command:
    git diff 6a4a07452527 HEAD -- scripts/factory_records.py
Exit: 0
Output:
         def effective(t: dict) -> str:
             if t["level"] == "land":
    @@ -2867,7 +2903,7 @@ def read_hold(text: str) -> dict | None:
         strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
         of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
         `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
    -    or more as written, else None, which an older writer's hold is. `factory.py` and
    +    or more as written, else None, which an older writer's hold is. `machine_pool.py` and
         `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
         try:
             data = json.loads(text)
    @@ -2955,8 +2991,8 @@ def _outside_of(value: object) -> dict | None:
         return {"name": name, "bytes": size}


    -# The parts of memory wanted a reading may name (464 R4), as `factory.py`'s `figures_of()` names
    -# them: in use, compressed, the compressor's own pages, and swapped.
    +# The parts of memory wanted a reading may name (464 R4), as `machine_pool.py`'s `figures_of()`
    +# names them: in use, compressed, the compressor's own pages, and swapped.
     MEMORY_PARTS = ("in_use", "compressed", "compressor", "swapped")

### Call 3

Command:
    cd scripts; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' run_records.py sdlc.py; wc -l run_records.py; git log --oneline -3 HEAD; git diff 6a4a07452527 HEAD --stat | tail -30
Exit: 0
Output:
     tests/test_evidence_record.py                      |  224 +++
     tests/test_factory_agent.py                        |  184 +++
     tests/test_factory_gate.py                         |   61 +-
     tests/test_factory_loop.py                         |    2 +-
     tests/test_factory_park.py                         |   40 +-
     tests/test_factory_ui.py                           |    5 +-
     tests/test_gate_queue.py                           |  187 ++-
     tests/test_git_reads.py                            |    6 +-
     tests/test_hand_gate.py                            |   83 +-
     tests/test_machine.py                              |  599 ++++----
     tests/test_metrics.py                              |    8 +-
     tests/test_modules.py                              |  158 +-
     tests/test_retro.py                                |  206 +++
     tests/test_status.py                               |   29 +
     tests/test_suite_shape.py                          |    2 +-
     tests/test_supervisor.py                           |   63 +-
     tests/test_train.py                                |    8 +-
     tests/test_unrun.py                                |   14 +-
     tests/test_windows.py                              |    9 +
     80 files changed, 6233 insertions(+), 2086 deletions(-)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 515,530p scripts/run_records.py; sed -n 568,585p scripts/run_records.py; sed -n 2955,2970p scripts/run_records.py; sed -n 3024,3036p scripts/run_records.py; grep -n 'NEVER_RAN\|"name"' scripts/run_records.py | head -30
Exit: 0
Output:
    =======
        or more as written, else None, which an older writer's hold is."""
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies):scripts/run_records.py
        try:
            data = json.loads(text)
        except ValueError:
    85:# `shape` one of `NEVER_RAN_SHAPES`.
    86:NEVER_RAN = Path("runs") / "never-ran.jsonl"
    87:NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
    545:        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
    547:            and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
    588:            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
    594:        given = {k: row.get(k) for k in ("rank", "check", "name")}
    1879:    in `runs/never-ran.jsonl` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line
    1997:    for line in (show(NEVER_RAN.as_posix()) or "").splitlines():
    2005:        shapes[shape if shape in NEVER_RAN_SHAPES else "other"] += 1
    3111:    if not isinstance(value, dict) or not isinstance(value.get("name"), str):
    3113:    name = CONTROL_RE.sub("", value["name"])[:PROCESS_NAME_CUT]
    3117:    return {"name": name, "bytes": size}
    3358:        and all(isinstance(m.get(k), str) for k in ("name", "worktree", "place"))

### Call 5

Command:
    cat > /tmp/res_rr.py <<'EOF'
    import re
    p="scripts/run_records.py"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD[^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    outs=[]
    def f(m):
        n=len(outs); outs.append(1)
        if n==0: return "    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494).\"\"\"\n"
        if n==1: return "    `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).\n    The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485\n    R8). The caller reads the closed and open changes.\"\"\"\n"
        if n==2: return m.group(2)
        return m.group(2)
    s=pat.sub(f,s)
    open(p,"w",newline="\n").write(s)
    EOF
    python3 /tmp/res_rr.py; grep -c '^<<<<<<<' scripts/run_records.py; grep -n 'factory_records\|machine_pool.py. read_ticket\|`factory.py`.s' scripts/run_records.py | head
Exit: 0
Output:
    0
    91:# returns, which waits there for the person's yes (`factory.py`'s `agent --task spec`).
    184:# A reply or a decision with no answer `opening()` reads, worded as `factory.py`'s `_no_verdict()`
    266:# The step a landing is at, written by each landing command as it starts (`factory.py`'s
    269:# board's track places (its `LAND_AT`), which are `factory.py`'s.
    290:# each factory command writes as it ends (`factory.py`'s `_record_owed()`), never read by the loop;
    311:# (`costs.jsonl`'s `role`, `runs/<role>.sessions`), a build step or a landing step. `factory.py`'s.
    334:# ejection or stop: `factory.py`'s, read by `spend_rows()`.
    345:# A fix the person asked for at landing, round <n>, as `factory.py`'s `land_ask_path()` places it,
    351:# The tasks that are the build in the run's first round and rework after it: `factory.py`'s.
    737:    """The train state's `order` from its `text`, exactly when `factory.py`'s `read_train()` would

### Call 6

Command:
    for r in 4398 4467 4649; do sed -n "$((r-3)),$((r+12))p" scripts/sdlc.py; echo -----; done
Exit: 0
Output:
            return [], []
        try:
    -----
    def _take_place(
        fds: list[int], queue: list[dict], mine: str, machine: dict
    ) -> tuple[list[int] | None, list[int]]:
    <<<<<<< HEAD
        """`machine_pool.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket
        `mine` now, held, and every slot found free; the rest let go."""
    =======
        """`factory.py`'s `_take_place()`: the slots `run_records.take_plan()` gives ticket `mine`
        now, held, and every slot found free; the rest let go."""
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
        free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
        plan = run_records.take_plan(queue, mine, set(free), machine["slots"])
        for k in free:
            if k not in (plan or []):
                _slot_unlock(fds[k])
        return plan, free
    -----

### Call 7

Command:
    cat > /tmp/res_sd.py <<'EOF'
    import re
    p="scripts/sdlc.py"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    outs=[]
    def f(m):
        n=len(outs); outs.append(1)
        if n==0: return '''    """`machine_pool.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go
        and its file removed; `fd` None for a dead ticket's."""
        records = run_records
    '''
        if n==1: return '''    `open_names` nor closed on `trunk`), `rank` and `check` (485) and `name` (494), ranked lines
        first, read through `run_records.py`; and the problems of reading it. Read-only: no lock is
        opened and nothing is written. Empty outside git or with no ledger."""
    '''
        return '''    """`machine_pool.py`'s `_take_place()`: the slots `run_records.take_plan()` gives ticket `mine`
        now, held, and every slot found free; the rest let go."""
    '''
    s=pat.sub(f,s)
    open(p,"w",newline="\n").write(s)
    EOF
    python3 /tmp/res_sd.py; grep -n 'factory_records' scripts/*.py plugins/factory/scripts/*.py | head; sed -n 4395,4400p scripts/sdlc.py; git diff 6a4a07452527 HEAD -- scripts/sdlc.py | head -150
Exit: 0
Output:
         fds: list[int], queue: list[dict], mine: str, machine: dict
     ) -> tuple[list[int] | None, list[int]]:
    -    """`factory.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket `mine`
    -    now, held, and every slot found free; the rest let go."""
    +    """`machine_pool.py`'s `_take_place()`: the slots `factory_records.take_plan()` gives ticket
    +    `mine` now, held, and every slot found free; the rest let go."""
         free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
         plan = factory_records.take_plan(queue, mine, set(free), machine["slots"])
         for k in free:
    @@ -4647,8 +4649,8 @@ def _hand_slot(
         home: Path, machine: dict, change: str, wait: float
     ) -> Iterator[tuple[int | None, float]]:
         """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
    -    block, as `factory.py`'s `machine_slots()` does for a gate, and yield the first slot held (`k`)
    -    and the seconds waited (0.0 for none). It waits its turn in the gate queue (309 R14): a
    +    block, as `machine_pool.py`'s `machine_slots()` does for a gate, and yield the first slot held
    +    (`k`) and the seconds waited (0.0 for none). It waits its turn in the gate queue (309 R14): a
         `normal` gate ticket of its weight with its dependents (`_hand_dependents()`), its slots taken
         only when `factory_records.take_plan()` gives them, its ticket gone once it holds them and on
         every other way out, and a dead ticket ahead removed. Slots found free while the machine

### Call 8

Command:
    grep -n 'line\["name"\]\|"check", "name")' scripts/sdlc.py | head; grep -n 'factory_records' scripts/sdlc.py scripts/retro.py scripts/board.py | head; for f in docs/REFERENCE.md plugins/factory/scripts/factory.py; do grep -n '^<<<<<<<\|^=======\|^>>>>>>>' $f; done
Exit: 0
Output:
    8126:=======
    8128:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    9194:<<<<<<< HEAD
    9219:=======
    9220:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    9679:<<<<<<< HEAD
    9682:=======
    9685:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    10183:<<<<<<< HEAD
    10185:=======
    10187:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    10279:<<<<<<< HEAD
    10281:=======
    10283:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    11618:<<<<<<< HEAD
    11624:=======
    11626:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    12285:<<<<<<< HEAD
    12288:=======
    12291:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)

### Call 9

Command:
    f=plugins/factory/scripts/factory.py; sed -n 1220,1236p $f; echo ====; sed -n 6046,6200p $f
Exit: 0
Output:
    def _record_write(path: Path, text: str, append: bool = False) -> None:
        """Write one of the machine's records: replaced atomically, or with `append` added to the end
        of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
        An append never follows a symlink (409): a record in a change's tree is the builder's to
        replace, so a link there raises `OSError` rather than writing where it points, and where `os`
        has `O_NOFOLLOW` (not on Windows) the open refuses one swapped in after the check too."""
        if not append:
            _write_atomic(path, text)
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink():
            raise OSError(f"{path} is a symlink")
        flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT
        flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
        with open(os.open(path, flags, 0o666), "a", encoding="utf-8", newline="\n") as f:
            f.write(text)


    <<<<<<< HEAD
    =======

### Call 10

Command:
    git show eb130deea4e5 --stat --format=%s | grep -v '.sdlc/work' ; git log --oneline -8 HEAD -- plugins/factory/scripts/machine_pool.py; git status --short | grep -v '^A  .sdlc' | grep -v '^M  '
Exit: 0
Output:
     tests/test_unrun.py                                |   46 +-
     tests/test_windows.py                              |    2 +-
     tests/train_driver.py                              |    6 +-
     98 files changed, 7960 insertions(+), 3510 deletions(-)
    f9218371 Move the factory's machine slot and admission code into its own module
    AM .sdlc/work/495-one-record-reader/runs/land-step.md
    AM .sdlc/work/495-one-record-reader/runs/land-times.jsonl
    AM .sdlc/work/495-one-record-reader/runs/machine-use.jsonl
    AM .sdlc/work/495-one-record-reader/runs/session-start.jsonl
    UU docs/REFERENCE.md
    UU plugins/factory/scripts/factory.py
    D  scripts/factory_records.py
    UU scripts/run_records.py
    UU scripts/sdlc.py
    UU tests/test_factory_ui.py
    UU tests/test_gate_queue.py
    UU tests/test_hand_gate.py
    UU tests/test_machine.py
    UU tests/test_modules.py
    ?? .sdlc/work/495-one-record-reader/runs/resolver.sessions

### Call 11

Command:
    cd plugins/factory/scripts; grep -n 'factory_records\|run_records' machine_pool.py | head -30; grep -n 'factory_records' *.py | grep -v '^factory.py' | head; grep -n '^import\|^from\|records = \|^    records' machine_pool.py | head -20
Exit: 0
Output:
    215:    `factory_records.py` keeps a copy, pinned."""
    243:    (370 D1). Pure; `factory_records.py` keeps a copy, pinned."""
    336:    `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    machine_pool.py:39:every constant, regex and path this code reads (`factory_records.py`'s copies are pinned against
    machine_pool.py:107:    history or CPU reading (366). Pure; `factory_records.py` keeps a copy, pinned."""
    machine_pool.py:193:    fit takes no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy,
    machine_pool.py:201:    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    machine_pool.py:215:    `factory_records.py` keeps a copy, pinned."""
    machine_pool.py:243:    (370 D1). Pure; `factory_records.py` keeps a copy, pinned."""
    machine_pool.py:336:    `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    54:from __future__ import annotations
    56:import json
    57:import os
    58:import re
    59:import subprocess
    60:import sys
    61:import time
    62:from collections.abc import Iterator
    63:from contextlib import contextmanager, suppress
    64:from pathlib import Path

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 1,53p plugins/factory/scripts/machine_pool.py; sed -n 64,100p plugins/factory/scripts/machine_pool.py; grep -n 'factory\.[A-Za-z_]*' -o plugins/factory/scripts/machine_pool.py | sort -u -t: -k2 | head -80
Exit: 0
Output:
    1260:factory.PROCESS_LIST
    1203:factory.PROCESS_NAME_CUT
    1:factory.py
    185:factory.QUEUE_LEVELS
    766:factory.SLOT_GRACE
    767:factory.SLOT_GRACE_POLL
    757:factory.SLOT_NAME
    858:factory.SLOT_POLL
    698:factory.SLOT_WAIT
    838:factory.SlotWaitExpired
    116:factory.STEP_KINDS
    153:factory.TICKET_CAUSES
    577:factory.TICKET_GLOB
    144:factory.TICKET_KINDS
    288:factory.TICKET_LOCK
    294:factory.TICKET_NAME
    178:factory.URGENT_AFTER
    594:factory.URGENT_FILE
    268:factory.work_rel
    265:factory.worktrees

### Call 13

Command:
    git show eb130deea4e5:.sdlc/work/495-one-record-reader/spec.md | head -150
Exit: 0
Output:
    - Always:
      - move code, never change a record's text or a reader's fields;
      - rename by `git mv`;
      - keep each kept pair visible in `KEPT_APART`.
    - Asks first: merging any kept pair, or a differently named copy (`unbuilt()` and its factory twin, `reading()` beside `card_reading()`); changing any writer.
    - Never:
      - edit the register, `.sdlc/retros/`, `.sdlc/DIRECTION.md` or a recorded fixture;
      - touch the other pinned copies (`risk_paths()`, `[machine] slots`, `key_line()`, the command registry, `FRESH_RE`, `CASES_RE`, `_utf8_streams`);
      - add a fallback that loads a module of another version.

    ## Contracts touched

    - **`factory.py` never imports `sdlc.py`.** It still doesn't. It loads `run_records.py`, a pure module that names no `sdlc`, loads nothing and has nothing bound into it. `test_the_factory_never_loads_sdlc_py` keeps passing; only its docstri
    - **Modules loaded by path, never imported; `metrics.py`, `indicators.py` and the records module pure.** Kept: `run_records.py` is loaded by path in both scripts, and R2 pins it pure. AGENTS.md's list renames it, and its claim that "core's
    - **`sdlc`'s cached copy carries `plugins/factory/` and never loads it** (`test_sdlc_loads_nothing_from_plugins`). Untouched. The new load goes the other way, from the factory into `sdlc`'s `scripts/`, the direction `sdlc_path()` already ta
    - **The factory runs `sdlc` of its own version (`sdlc_path()`). This contract changes, and the change needs your decision.**
      - Today only `fresh`, `upgrade` and the landing need it. After this change, every `factory.py` command needs the `sdlc` of its own version beside it, and refuses without it (R4).
      - The intent's constraint that "the factory's commands that don't land a change must still run wherever they run today" holds wherever the two plugins are installed at one version. That is the only way they are released (`[release] versio
      - It stops holding where the cache lacks the factory's own `sdlc` version. The design chooses refusing, naming why, over reading a run's records with another version's rules.

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n 'machine_pool\|class _Live\|_bind\|def _load_' plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    10280:    weight = machine_pool.step_weight("agent", machine["slots"])
    10297:                    env={**child_env(machine_pool.machine_share(weight, machine["slots"])),
    10306:            what = ROOM_WHAT[2] if machine_pool.outside_pressure(e.reading) else ROOM_WHAT[1]
    11427:    if task in TASK_STEP and machine_pool.outside_pressure(_agent_reading(root)):
    11461:                    machine_pool.machine_slots(
    12261:        with machine_pool.machine_slots(
    12286:    weight = machine_pool.step_weight("accept", machine["slots"])
    12287:    return machine_pool.machine_share(weight, machine["slots"])
    14086:def _binds(host: str, port: int) -> bool:
    14131:    trying: only when the port won't bind (`_binds()`) and something besides a TIME_WAIT holds it
    14134:    return not _binds(host, port) and not _only_time_wait(port)
    14458:def _load_landing():
    14475:def _load_run_state():
    14492:def _load_parking():
    14510:def _load_holding():
    14528:def _load_machine_pool():
    14529:    """`machine_pool.py`, beside this file: the machine's slots and admission (355 to 475): the
    14535:        "factory_machine_pool", Path(__file__).resolve().parent / "machine_pool.py"
    14544:machine_pool = _load_machine_pool()
    14547:def _load_autopilot():

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 135,205p plugins/factory/scripts/factory.py; sed -n 14440,14560p plugins/factory/scripts/factory.py
Exit: 0
Output:
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    machine_pool = _load_machine_pool()


    def _load_autopilot():
        """`autopilot.py`, beside this file: the run from seed to landing (216), kept apart so
        `[review] sensitive` can name it. Loaded by path, never imported, and bound to a live view of
        this module's globals as `factory`."""
        spec = importlib.util.spec_from_file_location(
            "factory_autopilot", Path(__file__).resolve().parent / "autopilot.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod

### Call 16

Command:
    cat > /tmp/names.py <<'EOF'
    import ast,subprocess,re,sys
    def defs(src):
        t=ast.parse(src); out=set()
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): out.add(n.name)
            elif isinstance(n,(ast.Assign,ast.AnnAssign)):
                for tg in (n.targets if isinstance(n,ast.Assign) else [n.target]):
                    for x in ast.walk(tg):
                        if isinstance(x,ast.Name): out.add(x.id)
        return out
    rr=defs(open("scripts/run_records.py").read())
    fac=defs(subprocess.check_output(["git","show","HEAD:plugins/factory/scripts/factory.py"],text=True))
    mp_src=open("plugins/factory/scripts/machine_pool.py").read()
    mp=defs(mp_src)
    used=set(re.findall(r"factory\.([A-Za-z_]\w*)",mp_src))
    print("machine_pool reads factory.X where X in run_records and in HEAD factory:",sorted(used&rr&fac))
    print("not in HEAD factory but in rr:",sorted((used&rr)-fac))
    print("machine_pool defines also in rr:",sorted(mp&rr))
    EOF
    python3 /tmp/names.py
Exit: 0
Output:
    machine_pool reads factory.X where X in run_records and in HEAD factory: ['ADMISSIONS', 'BUSY_GLOB', 'CONTROL_RE', 'GATE_SHARE', 'HOLD_GLOB', 'HOLD_LOCK', 'HOLD_NAME', 'MACHINE_READING', 'MACHINE_USE', 'MACHINE_WAITS', 'PROCESS_NAME_CUT', '
    not in HEAD factory but in rr: []
    machine_pool defines also in rr: ['_whole', 'gate_turns', 'queue_order', 'read_hold', 'read_ticket', 'read_urgent', 'slot_pick', 'slot_range', 'step_weight', 'take_plan']

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=plugins/factory/scripts/factory.py; grep -n 'machine_of\|gate_dependents\|_take_ticket\|_drop_ticket\|_drop_pair' $f | head -30; sed -n 6199,6240p $f
Exit: 0
Output:
            pass


    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    # The raw reading `_short_of_memory()` made last (True, False or None), for `MACHINE_READING`; a
    # stand-in for it sets none, and its answer is kept instead.
    _READING: dict[str, bool | None] = {}
    # The last reading `_read_memory()` kept, as it wrote it (468), for `outside_pressure()` alone:
    # `agent`'s start and `command-run`'s give-up line read it, admission never.
    _LAST_READING: dict[str, dict] = {}


    <<<<<<< HEAD
    =======
    def _read_memory(where: Path, cpu: dict | None = None) -> bool:
        """`_short_of_memory()`, with its reading kept in `MACHINE_READING` (359 R5), and beside it,
        with `cpu`, the last CPU reading the step took (`_read_cpu()`'s, as it entered or as it last
        polled), its 1-minute `load`, the usable `cores` and whether PSI said `stalled` (449): a
        record of a reading already taken, never a new one, nor an input to admission; with none, the
        memory reading alone. And memory wanted and has (464 R3), `memory_figures()`'s, as

### Call 18

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=plugins/factory/scripts/factory.py; sed -n 6428,6478p $f; echo =====; sed -n 8000,8024p $f
Exit: 0
Output:
    # the words where room is short (a line with none shows its words). It still carries the keys an
    # older reader needs: `until` (null now; a row from before 485 holds `lands:<NNN>` or `said`, and
    # an old `lands:` line still closes on landing) and `points` (empty now). A `set` row gives a line
    # a new rank, check or name, the latest winning per field; a `close` row ends one when the person
    # says so. A line's state is read, never stored (`instruction_state()`), and nothing is rewritten.
    # It records and reminds, and never acts: `start`, the hold and the landing decide the same
    # whatever it holds. `factory_records.py`'s copies of `SUPERVISOR_LEDGER`, `read_instructions()`
    # and `instruction_state()` are pinned.
    SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
    =======
    # unread). It still carries the keys an older reader needs: `until` (null now; a row from before
    # 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
    # `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
    # field; a `close` row ends one when the person says so. A line's state is read, never stored
    # (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    # `start`, the hold and the landing decide the same whatever it holds. Its name and its readers
    # are `run_records`' (`SUPERVISOR_LEDGER`, `read_instructions()`, `instruction_state()`).
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"
    SUPERVISOR_LOCK_WAIT = 30.0

### Call 19

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n '^BUSY_NAME\|^BUSY_GLOB\|^SUPERVISOR_LEDGER\|^HOLD_NAME' scripts/run_records.py plugins/factory/scripts/*.py; grep -n 'def _live_tickets\|def gate_queue_at\|def _note_cause\|def _read_memory\|def gate_dependents\|def _take_ticket' plugins/factory/scripts/machine_pool.py; sed -n 9190,9225p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # own `runs/mended` line; `reply`, the reply's path in the folder; `cited`, the citation, and
    # `named`, the calls its refusal names, each as the evidence record writes it; and `shape`, one
    # of `NEVER_RAN_SHAPES` (`evidence.never_ran_findings()`). Appended by `agent` alone, beside its
    # `runs/mend-causes` line, never vouched or rewritten, and read only by the retrospective
    # (`factory_records.py`'s copy): no step of the run reads it.
    NEVER_RAN = Path("runs") / "never-ran.jsonl"
    NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
    # The names a record from before the verifier became the arbiter holds, each read as the name it
    # has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
    # (`STEP:`) or a landing step. It reads history, so it stays for good, and only readers apply it;
    # never to `verified.md`, a reviewer's role or `[models]`. `sdlc`'s `factory_records.py` keeps a
    # copy, pinned by a test.
    RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    =======
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    # Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
    # never a host's: a `# ` title, a `>` note, then one `## <part>` section per piece of text, its
    # placeholders `string.Template`'s (`${name}`, `$$` a literal `$`), so a filled value is never read
    # as one. The script picks the parts a prompt needs, as its `if`s always did, and joins them. This
    # table is what each file must hold: its parts, and exactly the placeholders the script fills in

### Call 20

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=plugins/factory/scripts/factory.py; sed -n 8026,8135p $f
Exit: 0
Output:
                and not _names_closed(lands, open_names)
            )  # fmt: skip
            out.append({**line, "open": why is None, "why": why,
                        "closed_at": close["at"] if close else None, "stale": bool(stale)})  # fmt: skip
        return sorted(out, key=_instruction_order)


    def _instruction_order(line: dict) -> tuple[int, int, int]:
        """A line's place: the ranked first, by rank, then by the number of its `S<n>`."""
        n = int(INSTRUCTION_ID_RE.match(line["id"]).group(1))
        return (0, line["rank"], n) if line["rank"] is not None else (1, 0, n)
    =======
    INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)


    def _open_names(root: Path) -> list[str]:
        """Every open change with a worktree, by folder name: not dropped."""
        trees = holding._change_trees(root)
        return [n for n, t in trees.items() if t["stage"] != "dropped"]

### Call 21

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=plugins/factory/scripts/factory.py; for r in 9679 10183 10279 11618 12285; do sed -n "$((r-3)),$((r+14))p" $f; echo ------; done
Exit: 0
Output:
    ------

    def accept_share(machine: dict) -> int:
        """An accept's share of the machine, for its acceptance checks' `SDLC_CPUS` (355 R11)."""
    <<<<<<< HEAD
        weight = machine_pool.step_weight("accept", machine["slots"])
        return machine_pool.machine_share(weight, machine["slots"])
    =======
        weight = run_records.step_weight("accept", machine["slots"])
        return machine_share(weight, machine["slots"])
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)


    def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
        `cmd_accept()` and `cmd_precheck()` both run, each holding its weight in the machine's pool.
    ------

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n 'INSTRUCTION_RANK_RE\|INSTRUCTION_NAME_FILE\|def _instruction_order\|def _rank_ok' scripts/run_records.py plugins/factory/scripts/*.py | head -20; git show 40a334d3:plugins/factory/scripts/factory.py | grep -n 'INSTRUCTION_RANK_RE'
Exit: 0
Output:
    scripts/run_records.py:550:def _rank_ok(rank: object) -> bool:
    scripts/run_records.py:599:def _instruction_order(line: dict) -> tuple[int, int, int]:
    plugins/factory/scripts/factory.py:8004:# unread), and an optional short `name` (from `INSTRUCTION_NAME_FILE`, 494), shown in place of
    plugins/factory/scripts/factory.py:8032:INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    plugins/factory/scripts/factory.py:8034:INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    plugins/factory/scripts/factory.py:8073:def _rank_ok(rank: object) -> bool:
    plugins/factory/scripts/factory.py:8122:def _instruction_order(line: dict) -> tuple[int, int, int]:
    plugins/factory/scripts/factory.py:8127:INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    plugins/factory/scripts/factory.py:8232:    if INSTRUCTION_RANK_RE.match(rank):
    plugins/factory/scripts/factory.py:8265:    (485 R4), and the short name from `INSTRUCTION_NAME_FILE` the same way (494). Then remove the
    plugins/factory/scripts/factory.py:8286:    name, why = (None, why) if why else _instruction_text(root, INSTRUCTION_NAME_FILE)
    plugins/factory/scripts/factory.py:8295:    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE)
    plugins/factory/scripts/factory.py:8304:    from `INSTRUCTION_NAME_FILE` (494), or any of them, then remove the files it read; the latest
    plugins/factory/scripts/factory.py:8314:    name, why = (None, why) if why else _instruction_text(root, INSTRUCTION_NAME_FILE)
    plugins/factory/scripts/factory.py:8320:        files = f"{INSTRUCTION_CHECK_FILE.as_posix()} or {INSTRUCTION_NAME_FILE.as_posix()}"
    plugins/factory/scripts/factory.py:8336:    read = {"check": INSTRUCTION_CHECK_FILE, "name": INSTRUCTION_NAME_FILE}
    8235:INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    8339:    if INSTRUCTION_RANK_RE.match(rank):

### Call 23

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cat > /tmp/res_f.py <<'EOF'
    import re
    p="plugins/factory/scripts/factory.py"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    outs=[]
    def f(m):
        n=len(outs)+1; outs.append(1)
        h,t=m.group(1),m.group(2)
        if n in (1,2,3,4,5,6,7,8,11): return ""
        if n==9:
            return ('''# unread), and an optional short `name` (from `INSTRUCTION_NAME_FILE`, 494), shown in place of
    # the words where room is short (a line with none shows its words). It still carries the keys an
    # older reader needs: `until` (null now; a row from before 485 holds `lands:<NNN>` or `said`, and
    # an old `lands:` line still closes on landing) and `points` (empty now). A `set` row gives a line
    # a new rank, check or name, the latest winning per field; a `close` row ends one when the person
    # says so. A line's state is read, never stored (`instruction_state()`), and nothing is rewritten.
    # It records and reminds, and never acts: `start`, the hold and the landing decide the same
    # whatever it holds. Its name and its readers are `run_records`' (`SUPERVISOR_LEDGER`,
    # `read_instructions()`, `instruction_state()`).
    ''')
        if n==10:
            return ('''# And the short name the supervisor drafted and showed the person, one line, beside them (494).
    INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
    ''')
        if n==12: return h.replace("timeout=AGENT_TIMEOUT","timeout=run_records.AGENT_TIMEOUT")
        if n in (13,14,16): return h
        if n==15:
            return h.replace("folder / NEVER_RAN","folder / run_records.NEVER_RAN").replace("folder / MENDED","folder / run_records.MENDED")
        raise SystemExit(n)
    s=pat.sub(f,s)
    open(p,"w",newline="\n").write(s)
    print(len(outs))
    EOF
    python3 /tmp/res_f.py; uv run --quiet --group dev ruff check plugins/factory/scripts/factory.py 2>&1 | head -60
Exit: 0
Output:
    16
    All checks passed!

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cat > /tmp/chk.py <<'EOF'
    import ast,re,glob
    def defs(src):
        t=ast.parse(src); out=set()
        for n in ast.walk(t):
            pass
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): out.add(n.name)
            elif isinstance(n,(ast.Assign,ast.AnnAssign,ast.AugAssign)):
                for tg in (n.targets if isinstance(n,ast.Assign) else [n.target]):
                    for x in ast.walk(tg):
                        if isinstance(x,ast.Name): out.add(x.id)
            elif isinstance(n,(ast.Import,ast.ImportFrom)):
                for a in n.names: out.add((a.asname or a.name).split('.')[0])
        return out
    d="plugins/factory/scripts/"
    fac=defs(open(d+"factory.py").read())
    rr=defs(open("scripts/run_records.py").read())
    for f in glob.glob(d+"*.py"):
        if f.endswith("factory.py"): continue
        src=open(f).read()
        miss=sorted({x for x in re.findall(r"(?<![\w.])factory\.([A-Za-z_]\w*)",src) if x not in fac})
        print(f.split('/')[-1],miss)
        miss2=sorted({x for x in re.findall(r"run_records\.([A-Za-z_]\w*)",src) if x not in rr})
        if miss2: print("  rr missing",miss2)
    src=open(d+"factory.py").read()
    print("factory rr missing",sorted({x for x in re.findall(r"run_records\.([A-Za-z_]\w*)",src) if x not in rr}))
    EOF
    python3 /tmp/chk.py
Exit: 0
Output:
    machine_pool.py ['ADMISSIONS', 'BUSY_GLOB', 'CONTROL_RE', 'GATE_SHARE', 'HOLD_GLOB', 'HOLD_LOCK', 'HOLD_NAME', 'MACHINE_READING', 'MACHINE_USE', 'MACHINE_WAITS', 'PROCESS_NAME_CUT', 'QUEUE_LEVELS', 'STEP_KINDS', 'TICKET_CAUSES', 'TICKET_GLO
    run_state.py ['py']
      rr missing ['py']
    autopilot.py ['py', 'toml']
    landing.py ['py']
    holding.py ['py']
      rr missing ['py']
    parking.py ['py']
      rr missing ['py']
    evidence.py ['py', 'toml']
    factory rr missing ['py']

### Call 25

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 - <<'EOF'
    p="plugins/factory/scripts/factory.py"
    s=open(p).read()
    old='''    spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    machine_pool = _load_machine_pool()'''
    new='''    spec.loader.exec_module(mod)

        class _PoolNames(_Names):
            """This module's own names, then `run_records`' for the records' names the pool reads
            as `factory.<name>` (its tickets, holds, readings and queue levels), which only the one
            reader defines (495)."""

            def __getattr__(self, name: str):
                return getattr(run_records, name)

        mod.factory = _PoolNames(globals())
        _memo_commands(mod)
        return mod


    machine_pool = _load_machine_pool()'''
    assert s.count(old)==1
    open(p,"w",newline="\n").write(s.replace(old,new))
    EOF
    grep -n 'factory_records' plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 2516,2532p docs/REFERENCE.md; for f in tests/test_factory_ui.py tests/test_modules.py; do grep -n '^<<<<<<<\|^=======\|^>>>>>>>' $f; done
Exit: 0
Output:
      rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status` lists them under
    <<<<<<< HEAD
      *Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
      `name`), the board in a *Focus priorities* panel above the Machine strip, a `details` row a
      line, each read through core's copies in `scripts/factory_records.py` and never
      written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
    =======
      *Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
      board in a band, each read through `scripts/run_records.py`, the one reader of a run's
      records, which both scripts load, the factory through `sdlc_path()`, and never written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints the path of `prompts/orienting.md` and the open lines into the
    336:<<<<<<< HEAD
    339:=======
    342:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    2108:<<<<<<< HEAD
    2402:=======
    2403:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)

### Call 27

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 - <<'EOF'
    import re
    p="docs/REFERENCE.md"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    new='''  *Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
      `name`), the board in a *Focus priorities* panel above the Machine strip, a `details` row a
      line, each read through `scripts/run_records.py`, the one reader of a run's records, which both
      scripts load, the factory through `sdlc_path()`, and never written; an old `lands:` line whose
      change was dropped is `stale`. The ledger records and never
    '''
    s=pat.sub(lambda m:new,s)
    open(p,"w",newline="\n").write(s)
    EOF
    sed -n 330,346p tests/test_factory_ui.py; git diff 6a4a07452527 HEAD -- tests/test_factory_ui.py
Exit: 0
Output:
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 1)
        _touch(root, "web/page.html")
    diff --git a/tests/test_factory_ui.py b/tests/test_factory_ui.py
    index f8352b04..192e2fbd 100644
    --- a/tests/test_factory_ui.py
    +++ b/tests/test_factory_ui.py
    @@ -333,10 +333,11 @@ def test_the_ui_and_ux_reviews_of_a_round_run_at_once(
         slots = next(
             n
             for n in range(1, 65)
    -        if len(factory.slot_range("agent", n)) >= 2 * factory.step_weight("ui-agent", n)
    +        if len(factory.machine_pool.slot_range("agent", n))
    +        >= 2 * factory.machine_pool.step_weight("ui-agent", n)
         )
         _on_main(root, toml + f"\n[machine]\nslots = {slots}\n")
    -    monkeypatch.setattr(factory, "usable_cores", lambda: 1)
    +    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 1)
         _touch(root, "web/page.html")
         _build_report(root, 1)
         # Both copy their fixture before either serves, as two reviewers started together may.

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 - <<'EOF'
    import re
    p="tests/test_factory_ui.py"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    s=pat.sub(lambda m:m.group(1),s)
    open(p,"w",newline="\n").write(s)
    EOF
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 29

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -c '^<<<<<<<' tests/test_factory_ui.py; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_gate_queue.py:709:=======
    tests/test_gate_queue.py:713:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_gate_queue.py:801:<<<<<<< HEAD
    tests/test_gate_queue.py:804:=======
    tests/test_gate_queue.py:806:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_hand_gate.py:727:<<<<<<< HEAD
    tests/test_hand_gate.py:730:=======
    tests/test_hand_gate.py:733:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_hand_gate.py:1547:<<<<<<< HEAD
    tests/test_hand_gate.py:1550:=======
    tests/test_hand_gate.py:1553:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_hand_gate.py:1620:<<<<<<< HEAD
    tests/test_hand_gate.py:1625:=======
    tests/test_hand_gate.py:1628:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_hand_gate.py:1636:<<<<<<< HEAD
    tests/test_hand_gate.py:1644:=======
    tests/test_hand_gate.py:1654:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    tests/test_hand_gate.py:1666:<<<<<<< HEAD
    tests/test_hand_gate.py:1669:=======
    tests/test_hand_gate.py:1674:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)

### Call 30

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 - <<'EOF'
    import re
    p="tests/test_factory_ui.py"
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    s=pat.sub(lambda m:m.group(1),s)
    open(p,"w",newline="\n").write(s)
    EOF
    grep -c '^<<<<<<<' tests/test_factory_ui.py; sed -n 70,180p tests/test_gate_queue.py
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 31

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=tests/test_gate_queue.py; for r in 284 447 688 704 801; do sed -n "$((r-2)),$((r+14))p" $f; echo -------; done
Exit: 0
Output:
            factory.machine_pool._drop_ticket(where, token, fd)
    -------

    @pytest.mark.portable
    <<<<<<< HEAD
    @pytest.mark.parametrize("mod", [factory.machine_pool, records], ids=["factory", "records"])
    def test_a_ticket_without_a_cause_still_reads(mod) -> None:
    =======
    def test_a_ticket_without_a_cause_still_reads() -> None:
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
        """359 R1: a ticket's `cause` reads as written when it is `slots` or `memory`; without one,
        or with any other value, the ticket still reads, its cause None."""
        for cause in ("slots", "memory"):
            assert records.read_ticket(json.dumps({**TICKET, "cause": cause}))["cause"] == cause
        assert records.read_ticket(json.dumps(TICKET))["cause"] is None
        for odd in ("pool", 1, None, ["slots"]):
            found = records.read_ticket(json.dumps({**TICKET, "cause": odd}))
            assert found is not None and found["cause"] is None, odd

    -------

### Call 32

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cat > /tmp/res_t.py <<'EOF'
    import re,sys
    p=sys.argv[1]; plan=sys.argv[2].split(",")
    s=open(p).read()
    pat=re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n",re.S)
    i=[0]
    def f(m):
        c=plan[i[0]]; i[0]+=1
        h,t=m.group(1),m.group(2)
        if c=="t": return t
        if c=="h": return h
        if c=="H":  # head with TICKET/URGENT names and moved readers via run_records
            h=re.sub(r"factory\.(TICKET_\w+|URGENT_\w+)",r"factory.run_records.\1",h)
            h=h.replace("factory.machine_pool.read_urgent","factory.run_records.read_urgent").replace("factory.machine_pool.read_ticket","factory.run_records.read_ticket")
            return h
        raise SystemExit(c)
    s=pat.sub(f,s)
    open(p,"w",newline="\n").write(s)
    EOF
    python3 /tmp/res_t.py tests/test_gate_queue.py t,t,t,H,H,H,H,t && grep -c '<<<<<<<' tests/test_gate_queue.py; grep -n 'factory\.\(TICKET\|URGENT\|HOLD\|GATE_SHARE\|STEP_KINDS\|QUEUE\|MACHINE_\)' tests/test_gate_queue.py | head
Exit: 0
Output:
    0

### Call 33

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=tests/test_hand_gate.py; for r in 727 1547 1620 1636 1666; do sed -n "$((r-2)),$((r+20))p" $f; echo -------; done
Exit: 0
Output:
                assert factory.machine_pool.read_ticket(text)["cause"] == cause
    =======
                text = (common / factory.run_records.TICKET_NAME.format(ticket)).read_text(
                    encoding="utf-8"
                )
                assert factory.run_records.read_ticket(text)["cause"] == cause
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
                assert json.loads(text) == {**before, "cause": cause}
        finally:
            sdlc._drop_ticket(common, ticket, ticket_fd)
        assert not list(common.glob(".sdlc-factory-tmp-*")), "a temp file stayed"


    def test_a_hold_that_cant_be_kept_never_fails_the_gate(repo, monkeypatch) -> None:
        """374 R14: a hold whose write fails leaves neither its lock nor its content, and the hand
        gate still takes its slots and runs its block."""
        real = sdlc._replace_json

        def refuse(common, path, data):
    -------

### Call 34

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -i.bak 's/TICKET_\\w+|URGENT_\\w+/TICKET_\\w+|URGENT_\\w+|HOLD_\\w+|GATE_SHARE|STEP_KINDS|QUEUE_LEVELS|MACHINE_\\w+/; s/    if c=="H":.*/&\n        h=h.replace("factory_records","run_records").replace("factory.machine_pool.read_hold","factory.run_records.read_hold")/' /tmp/res_t.py; rm /tmp/res_t.py.bak; python3 /tmp/res_t.py tests/test_hand_gate.py H,H,H,H,H; grep -c '<<<<<<<' tests/test_hand_gate.py; grep -n 'factory_records' tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_ui.py; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_machine.py | head -70
Exit: 0
Output:
    1453:=======
    1458:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    2337:<<<<<<< HEAD
    2339:=======
    2341:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    3701:<<<<<<< HEAD
    3707:=======
    3712:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    4099:<<<<<<< HEAD
    4102:=======
    4104:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    4124:<<<<<<< HEAD
    4127:=======
    4129:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    4374:<<<<<<< HEAD
    4378:=======
    4384:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    4488:<<<<<<< HEAD
    4491:=======
    4494:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)

### Call 35

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 1,30p tests/test_machine.py; sed -n 170,470p tests/test_machine.py
Exit: 0
Output:
        assert RECORDS.slot_pick("gate", 1, turns, slots, turn=False) == [min(turns)]


    @pytest.mark.portable
    <<<<<<< HEAD
    @pytest.mark.parametrize("mod", [factory.machine_pool, RECORDS], ids=["factory", "records"])
    def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims(mod) -> None:
    =======
    def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims() -> None:
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
        """370 R7: a fit gate behind a ticket that can take what it needs (a fixed gate with its turn
        free, an accept, an agent) gets none of it; once a turn a fit gate held frees, a fixed gate
        ahead claims it before a fit gate behind."""
        fit = _tt("f", "gate", 2, False)
        # A fixed gate of 7 with its turn free claims 0 to 3 though it can't start; the fit gate
        # behind gets nothing, and with the gate gone it takes 1 and 2, never the turn.
        for ahead in (_tt("g", "gate", 7, True), _t("c", "accept", 7)):
            assert RECORDS.take_plan([ahead, fit], "f", {0, 1, 2, 3}, 10) is None, ahead
        assert RECORDS.take_plan([fit], "f", {0, 1, 2, 3}, 10) == [1, 2]
        # An agent ahead claims the top of its room; the fit gate takes from below it.

### Call 36

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; f=tests/test_machine.py; for r in 1447 2337 3701 4099 4124 4374 4488; do sed -n "$((r-2)),$((r+14))p" $f; echo -------; done
Exit: 0
Output:
    def test_memory_split_counts_a_roots_descendants_as_own() -> None:
    -------
            assert factory.machine_pool._factory_roots(where) == {os.getpid()}
            os.close(fd)
    <<<<<<< HEAD
            (where / factory.HOLD_LOCK.format(token)).unlink()
            assert factory.machine_pool._factory_roots(where) == set()
    =======
            (where / factory.run_records.HOLD_LOCK.format(token)).unlink()
            assert factory._factory_roots(where) == set()
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
            with factory._busy(root, "008"):
                texts = {
                    p.read_text(encoding="utf-8")
                    for p in where.glob(factory.run_records.BUSY_GLOB.format(NAME))
                }
                assert texts == {"4343", str(os.getpid())}, texts
                assert factory.machine_pool._factory_roots(where) == {os.getpid()}
            assert factory.machine_pool._factory_roots(where) == set()
    -------

### Call 37

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 /tmp/res_t.py tests/test_machine.py t,t,t,t,t,t,t,t,t,t,t,t,H,t,t,t,t,t,H && grep -c '<<<<<<<' tests/test_machine.py; grep -n 'factory\.\(machine_of\|machine_slots\|processes_of\|_factory_roots\|gate_queue_at\)\b\|factory\.\(step_weight\|slot_range\|take_plan\)' tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py | head -30
Exit: 0
Output:
    0
    tests/test_machine.py:187:    assert factory.machine_of(12) == {"slots": 12, "gate_weight": 9}
    tests/test_machine.py:4252:    (p,) = factory.processes_of(long)

### Call 38

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -i 's/factory\.machine_of(12)/factory.machine_pool.machine_of(12)/; s/factory\.processes_of(long)/factory.machine_pool.processes_of(long)/; 183,186s/getattr(factory, name)/getattr(factory.machine_pool, name)/' tests/test_machine.py; sed -n 178,192p tests/test_machine.py; rm -f tests/test_machine.py-* ; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_modules.py
Exit: 0
Output:
    ": undefined label 'ests/test_machine.py'
    @pytest.mark.portable
    def test_no_slot_function_takes_gate_jobs() -> None:
        """481: the gates' turn count, one since no config sets it (475), is no parameter of any slot
        function, `run_records`' alone (495), and no key of the `machine` dict, the factory's or
        the hand gate's."""
        for name in SLOT_FUNCTIONS:
            assert "gate_jobs" not in inspect.signature(getattr(RECORDS, name)).parameters, name
        for name in ("_use_text", "_take_place", "machine_of"):
            assert "gate_jobs" not in inspect.signature(getattr(factory, name)).parameters, name
        assert factory.machine_of(12) == {"slots": 12, "gate_weight": 9}
        assert list(factory.run_records.gate_turns(12)) == [0] and list(
            factory.run_records.gate_turns(1)
        ) == [0]


    (eval):1: no matches found: tests/test_machine.py-*
    2108:<<<<<<< HEAD
    2402:=======
    2403:>>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)

### Call 39

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; git diff 6a4a07452527 HEAD -- tests/test_modules.py | head -400
Exit: 0
Output:
         subprocess.run(["git", "init", "-q", str(root)], check=True)
    -    with factory.machine_slots(root, factory.machine_of(4), "008-x", "agent", step="agent"):
    +    pool = factory.machine_pool
    +    with pool.machine_slots(root, pool.machine_of(4), "008-x", "agent", step="agent"):
             common = Path(subprocess.run(
                 ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
                 capture_output=True, encoding="utf-8", check=True,
    @@ -2273,6 +2399,12 @@ def _source_of(path: Path, name: str) -> str:
         raise AssertionError(f"{path.name} has no {name}")


    +def _unbound(source: str) -> str:
    +    """`source` with each `factory.<name>` read as the bare `<name>`, as a function moved into a
    +    module reads the script's names (491): `factory.py` itself, a file's name, is left alone."""
    +    return re.sub(r"(?<![\w.])factory\.(?!py\b)", "", source)
    +
    +
     def test_preview_cut_is_a_pinned_copy() -> None:
         """210 R4: `factory.py` never imports `sdlc.py`, so it holds a copy of the cut every WAIT's
         preview follows, the same text as `sdlc.py`'s."""

### Call 40

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n 'INSTRUCTION_TEXTS\|factory_records\|^def test_\|KEPT_APART' tests/test_modules.py | sed -n 1,400p | grep -n 'INSTRUCTION_TEXTS\|factory_records\|KEPT\|machine\|shared\|pinned' 
Exit: 0
Output:
    65:2189:@pytest.mark.parametrize("text", INSTRUCTION_TEXTS)
    67:2193:    records = _load("factory_records_instructions_pin", RECORDS_PY)
    68:2226:def test_every_shared_name_is_the_factorys() -> None:
    69:2229:    records = _load("factory_records_pins", RECORDS_PY)
    70:2230:    factory = _load("factory_records_theirs", FACTORY_PY)
    71:2246:def test_the_park_records_names_stay_pinned() -> None:
    72:2248:    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    73:2249:    records = _load("factory_records_park_pins", RECORDS_PY)
    74:2261:def test_the_hold_records_names_stay_pinned() -> None:
    75:2263:    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    76:2264:    records = _load("factory_records_hold_pins", RECORDS_PY)
    77:2275:def test_the_stall_records_names_stay_pinned() -> None:
    78:2279:    records = _load("factory_records_stall_pins", RECORDS_PY)
    79:2305:def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
    80:2311:    records = _load("factory_records_machine_pins", RECORDS_PY)
    81:2354:def test_the_ready_wait_records_names_stay_pinned() -> None:
    82:2358:    records = _load("factory_records_wait_pins", RECORDS_PY)
    84:2388:    records = _load("factory_records_sub_lines", RECORDS_PY)
    86:2396:    records = _load("factory_records_reconsider", RECORDS_PY)
    95:2579:def test_preview_cut_is_a_pinned_copy() -> None:

### Call 41

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -n 2100,2112p tests/test_modules.py; awk 'NR>=2108 && NR<=2402 && /^def test_|^[A-Z_]+ = /{print NR": "$0}' tests/test_modules.py; sed -n 2395,2420p tests/test_modules.py; git show 40a334d3:tests/test_modules.py | grep -n 'INSTRUCTION\|def test_.*instruction'
Exit: 0
Output:
    =======
    >>>>>>> 40a334d3 (One reader of a factory run's records, loaded by both scripts, in place of pinned copies)
    # Gate records as `sdlc.py gate` and `factory.py gate` write them, and the fields both readers
    # take from each attempt: a record from before the `Command:` line, a tail, and two attempts.
    GATE_RECORDS = [
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n",
        "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n"
        "Seconds: 3.0\n\nLast 80 lines of its output:\n\n    3 failed, 9 passed\n    \n"
        "    Exit: 7\n",
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: make check\nExit: timeout\n\n"
        "Last 80 lines of its output:\n\n    (no output)\n\n## Attempt 2\n\nVerdict: PASS\n"
        "Command: make check\nExit: 0\n\nLast 80 lines of its output:\n\n    12 passed\n",
        # 321: a round check's attempt, then a full one; a `Scope:` line in the tail is never read.
        "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\n"
        "Exit: 0\n\nLast 80 lines of its output:\n\n    Scope: full\n\n## Attempt 2\n\n"
        "Verdict: PASS\nCommand: ./check.sh\nExit: 0\n\nLast 80 lines of its output:\n\n"
        "    Scope: round\n",
    ]

    1465:    "SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE", "INSTRUCTION_LINE_KEYS", "INSTRUCTION_ID_RE",

### Call 42

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 /tmp/res_t.py tests/test_modules.py t; grep -c '<<<<<<<' tests/test_modules.py; grep -n 'factory_records' tests/test_modules.py; sed -n 1774,1790p tests/test_modules.py; sed -n 1840,1880p tests/test_modules.py
Exit: 0
Output:
        assert not gone, f"KEPT_APART lists a pair one side no longer defines: {gone}"
        ours = _definitions(ast.parse(records))
        same = sorted(
            (script, name)
            for script, name in KEPT_APART
            if _bare(ours[name]) == _bare(_definitions(ast.parse(scripts[script]))[name])
        )
        assert not same, f"these kept pairs are one definition now: move them: {same}"


    def _reads_through(source: str) -> dict[str, set[str]]:
        """The names `source` reads through a binding: `run_records`' (as `run_records.<name>`,
        `sdlc.run_records.<name>` or `factory.run_records.<name>`) and `factory`'s
        (`factory.<name>`)."""
        found: dict[str, set[str]] = {"run_records": set(), "factory": set()}
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.Attribute) or node.attr.startswith("__"):
                continue
            via = ast.unparse(node.value)
            if via in ("run_records", "sdlc.run_records", "factory.run_records"):

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n 'FACTORY_SIDE' tests/test_modules.py | head -3; sed -n 800,808p tests/test_modules.py
Exit: 0
Output:
    1768:FACTORY_SIDE = [
    1856:    scripts = {p.name: p.read_text(encoding="utf-8") for p in FACTORY_SIDE}
    1914:        *FACTORY_SIDE,
        assert not taken, f"machine_pool.py took {sorted(taken)}"


    def test_machine_pool_defines_no_constant() -> None:
        """491 R3: every constant the pool reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)

### Call 44

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -rn 'factory_records' scripts plugins tests docs AGENTS.md README.md --include='*' -I 2>/dev/null | grep -v '^tests/fixtures' | head -30
Exit: 0
Output:
    scripts/retro.py:1306:                "by_shape": _stop_order(never_shapes, sdlc.factory_records.NEVER_RAN_SHAPES),
    plugins/factory/scripts/machine_pool.py:39:every constant, regex and path this code reads (`factory_records.py`'s copies are pinned against
    plugins/factory/scripts/machine_pool.py:107:    history or CPU reading (366). Pure; `factory_records.py` keeps a copy, pinned."""
    plugins/factory/scripts/machine_pool.py:193:    fit takes no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy,
    plugins/factory/scripts/machine_pool.py:201:    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    plugins/factory/scripts/machine_pool.py:215:    `factory_records.py` keeps a copy, pinned."""
    plugins/factory/scripts/machine_pool.py:243:    (370 D1). Pure; `factory_records.py` keeps a copy, pinned."""
    plugins/factory/scripts/machine_pool.py:336:    `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    tests/test_factory_agent.py:2585:        assert "never-ran.jsonl" not in text or path.name == "factory_records.py", path.name
    tests/test_factory_agent.py:2586:        if path.name != "factory_records.py":
    tests/test_factory_agent.py:2588:    records = (scripts / "factory_records.py").read_text(encoding="utf-8")
    tests/test_retro.py:3983:    fr = sdlc.factory_records

### Call 45

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; sed -i.bak 's/sdlc\.factory_records\.NEVER_RAN_SHAPES/sdlc.run_records.NEVER_RAN_SHAPES/' scripts/retro.py && rm scripts/retro.py.bak; sed -n 2570,2595p tests/test_factory_agent.py; sed -n 3978,3990p tests/test_retro.py
Exit: 0
Output:
        reader = records[records.index("def _never_ran(") :]
        assert len(named.findall(records)) == 2, "its copy and the retrospective's reader"
        assert named.search(reader[: reader.index("\ndef ")]), "read by _never_ran alone"
        counts = records[records.index("def autonomy_counts(") :]
        assert "_never_ran(show" in counts[: counts.index("\ndef ")], "for autonomy_counts"


        """490 R12: `never_ran` counts the never-run mends by role from `runs/mend-causes` (`RENAMED`
        applied, a record from before this change's file included), the refused citations of
        `runs/never-ran.jsonl` by shape (a name not in `NEVER_RAN_SHAPES` as `other`, a line that
        isn't JSON skipped), and the never-run mends with no line there; a reask counts in none, as
        in `causes`."""
        fr = sdlc.factory_records
        files = {
            "decision.md": READY,
            "runs/mended": "builder 1\nbehaviour 1\nbehaviour land-1\ncode 2\nbuilder 1 reask\n",
            "runs/mend-causes": "builder 1 never-run,no-exit\nbehaviour 1 never-run\n"
            "behaviour land-1 never-run\ncode 2 red-run\nbuilder 1 reask never-run\n",
            "runs/never-ran.jsonl": _never_ran_rows(
                ("builder 1", "chain"), ("builder 1", "pipe"), ("behaviour 1", "cd"),

### Call 46

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; python3 - <<'EOF'
    p="tests/test_factory_agent.py"
    s=open(p).read()
    s=s.replace('path = folder / factory.NEVER_RAN\n','path = folder / factory.run_records.NEVER_RAN\n')
    s=s.replace('assert len(named.findall(source)) == 2, "its definition and agent\'s writer"','assert len(named.findall(source)) == 1, "agent\'s writer alone, the name being run_records\'"')
    s=s.replace('"factory_records.py"','"run_records.py"')
    s=s.replace('"its copy and the retrospective\'s reader"','"its definition and the retrospective\'s reader"')
    open(p,"w",newline="\n").write(s)
    p="tests/test_retro.py"
    s=open(p).read()
    s=s.replace("fr = sdlc.factory_records","fr = sdlc.run_records")
    open(p,"w",newline="\n").write(s)
    EOF
    grep -n 'factory\.NEVER_RAN\|factory\.MENDED\b' tests/*.py | head; grep -rn 'factory_records' scripts plugins tests docs AGENTS.md README.md -I | grep -v 'tests/fixtures\|machine_pool.py'
Exit: 0
Output:
    tests/test_evidence_record.py:2558:    assert named == factory.NEVER_RAN_SHAPES
    tests/test_evidence_record.py:2559:    assert factory.NEVER_RAN_SHAPES == ("inside", "pipe", "chain", "cd", "alike", "unseen")
    tests/test_factory_agent.py:2454:    assert (folder / factory.MENDED).read_text(encoding="utf-8") == "behaviour 1\n"
    tests/test_factory_agent.py:2481:    assert not (folder / factory.NEVER_RAN).exists(), "a red run is no never-ran refusal"
    tests/test_factory_agent.py:2520:    text = (folder / factory.NEVER_RAN).read_text(encoding="utf-8")
    tests/test_factory_agent.py:2546:    (folder / factory.MENDED).write_text("code 1\n", encoding="utf-8")

### Call 47

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cat > /tmp/sweep.py <<'EOF'
    import ast,re,glob,sys
    def defs(src):
        t=ast.parse(src); out=set()
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): out.add(n.name)
            elif isinstance(n,(ast.Assign,ast.AnnAssign,ast.AugAssign)):
                for tg in (n.targets if isinstance(n,ast.Assign) else [n.target]):
                    for x in ast.walk(tg):
                        if isinstance(x,ast.Name): out.add(x.id)
        return out
    d="plugins/factory/scripts/"
    fac=defs(open(d+"factory.py").read())
    rr=defs(open("scripts/run_records.py").read())
    sdl=defs(open("scripts/sdlc.py").read())
    mp=defs(open(d+"machine_pool.py").read())
    apply=len(sys.argv)>1
    for f in sorted(glob.glob("tests/*.py")):
        s=open(f).read(); o=s
        def r(m):
            n=m.group(2)
            if n in rr and n not in fac and not n.startswith("__") and n!="run_records":
                return f"{m.group(1)}.run_records.{n}"
            return m.group(0)
        s2=re.sub(r"\b(factory)\.([A-Za-z_]\w*)\b",r,s)
        # factory.machine_pool.NAME where machine_pool lacks it but rr has it
        def r2(m):
            n=m.group(1)
            if n not in mp and n in rr: return f"factory.run_records.{n}"
            return m.group(0)
        s2=re.sub(r"\bfactory\.machine_pool\.([A-Za-z_]\w*)\b",r2,s2)
        if s2!=o:
            print(f,sum(1 for a,b in zip(o.splitlines(),s2.splitlines()) if a!=b))
            if apply: open(f,"w",newline="\n").write(s2)
    EOF
    python3 /tmp/sweep.py
Exit: 0
Output:
    tests/test_evidence_record.py 2
    tests/test_factory_agent.py 6
    tests/test_land.py 1
    tests/test_supervisor.py 3
    tests/test_train.py 1

### Call 48

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; cp tests/test_land.py /tmp/a1; python3 /tmp/sweep.py apply >/dev/null; diff /tmp/a1 tests/test_land.py; git diff -U0 -- tests/test_evidence_record.py tests/test_supervisor.py tests/test_train.py tests/test_factory_agent.py | grep '^[+-]' | grep -v '^+++\|^---' | grep 'run_records' | head -30
Exit: 0
Output:
    ---
    >     reads as the bare one (`factory.run_records.unwrapped()`)."""
    +    assert named == factory.run_records.NEVER_RAN_SHAPES
    +    assert factory.run_records.NEVER_RAN_SHAPES == ("inside", "pipe", "chain", "cd", "alike", "unseen")
    +    path = folder / factory.run_records.NEVER_RAN
    +    assert (folder / factory.run_records.MEND_CAUSES).read_text(encoding="utf-8") == "behaviour 1 never-run\n"
    +    assert (folder / factory.run_records.MENDED).read_text(encoding="utf-8") == "behaviour 1\n"
    +    assert (folder / factory.run_records.MEND_CAUSES).read_text(encoding="utf-8") == "builder 1 red-run\n"
    +    assert not (folder / factory.run_records.NEVER_RAN).exists(), "a red run is no never-ran refusal"
    +    text = (folder / factory.run_records.NEVER_RAN).read_text(encoding="utf-8")
    +    (folder / factory.run_records.MENDED).write_text("code 1\n", encoding="utf-8")
    +    path = folder / factory.run_records.NEVER_RAN
    +    assert len(named.findall(source)) == 1, "agent's writer alone, the name being run_records'"
    +        assert "never-ran.jsonl" not in text or path.name == "run_records.py", path.name
    +        if path.name != "run_records.py":
    +    records = (scripts / "run_records.py").read_text(encoding="utf-8")
    +    rows, problems = factory.run_records.read_instructions(json.dumps(GOOD_ROW) + "\n")
    +    assert problems == [] and factory.run_records.instruction_state(rows, [])[0]["name"] is None
    +        rows, problems = factory.run_records.read_instructions(json.dumps(bad) + "\n")
    +    red prefix of two and a green tip, and the record's path is `factory.run_records.LAND_TRAIN`."""

### Call 49

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; git diff --name-only; uv run --group dev ruff format tests/test_evidence_record.py tests/test_factory_agent.py tests/test_supervisor.py tests/test_train.py tests/test_land.py tests/test_retro.py tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_modules.py tests/test_factory_ui.py scripts/run_records.py scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py 2>&1 | tail -3; uv run --group dev ruff check . 2>&1 | tail -15
Exit: 0
Output:
    scripts/sdlc.py
    scripts/sdlc.py
    tests/test_evidence_record.py
    tests/test_factory_agent.py
    tests/test_factory_ui.py
    tests/test_gate_queue.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_machine.py
    tests/test_machine.py
    tests/test_modules.py
    tests/test_modules.py
    tests/test_retro.py
    tests/test_supervisor.py
    tests/test_train.py
    5 files reformatted, 10 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_gate_queue.py. Call Read before editing.]

### Call 50

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_modules.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_factory_ui.py tests/test_supervisor.py tests/test_evidence_record.py 2>&1 | tail -30
Exit: 0
Output:
      AttributeError: module 'factory_holding' has no attribute 'held'

      Enable tracemalloc to get traceback where the object was allocated.
      See https://docs.pytest.org/en/stable/how-to/capture-warnings.html#resource-warnings for more info.
        warnings.warn(pytest.PytestUnhandledThreadExceptionWarning(msg))

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_machine_pool_docstring_holds_the_rules
    FAILED tests/test_gate_queue.py::test_dependents_count_open_changes_that_wait
    FAILED tests/test_gate_queue.py::test_an_unreadable_intent_elsewhere_never_stops_the_count
    FAILED tests/test_gate_queue.py::test_the_board_counts_a_commands_hold - Asse...
    FAILED tests/test_hand_gate.py::test_a_hand_gate_waits_for_a_factory_gates_slot
    FAILED tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing
    FAILED tests/test_hand_gate.py::test_without_the_factory_the_hand_gate_takes_no_slot
    FAILED tests/test_hand_gate.py::test_new_claims_a_number_while_a_hand_gate_waits
    FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
    FAILED tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out
    FAILED tests/test_hand_gate.py::test_the_hold_copies_are_the_factorys - Attri...
    11 failed, 493 passed, 1 warning in 136.11s (0:02:16)

### Call 51

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; uv run --group dev pytest -q -n 2 tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | grep -E '^E  |^FAILED|Error' | sort | uniq -c | sort -rn | head -20
Exit: 0
Output:
       6 tests/test_hand_gate.py:673: AssertionError
       6 E       AssertionError: assert '' == 'held 0'
       6 E         - held 0
       6 E
       6 AttributeError: module 'factory_holding' has no attribute 'held'
       3 plugins/factory/scripts/machine_pool.py:275: AttributeError
       3 E           AttributeError: module 'factory_holding' has no attribute 'held'
       3             except (OSError, UnicodeDecodeError):
       1 tests/test_gate_queue.py:175: AssertionError
       1 FAILED tests/test_hand_gate.py::test_without_the_factory_the_hand_gate_takes_no_slot
       1 FAILED tests/test_hand_gate.py::test_the_hold_copies_are_the_factorys - Attri...
       1 FAILED tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn - Assertion...
       1 FAILED tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out
       1 FAILED tests/test_hand_gate.py::test_new_claims_a_number_while_a_hand_gate_waits
       1 FAILED tests/test_hand_gate.py::test_a_hand_gate_waits_for_a_factory_gates_slot
       1 FAILED tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing
       1 FAILED tests/test_gate_queue.py::test_the_board_counts_a_commands_hold - Asse...
       1 FAILED tests/test_gate_queue.py::test_dependents_count_open_changes_that_wait
       1 FAILED tests/test_gate_queue.py::test_an_unreadable_intent_elsewhere_never_stops_the_count
       1 E           AssertionError: timed out waiting

### Call 52

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_retro.py tests/test_factory_agent.py tests/test_train.py tests/test_land.py tests/test_board.py 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_train.py::test_train_run_stops_on_a_hand_written_record[build]
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_train.py::test_train_run_records_each_step - AssertionError...
    FAILED tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    FAILED tests/test_train.py::test_a_refusal_whose_cause_is_removed_resumes_at_its_step
    FAILED tests/test_train.py::test_a_gate_or_review_fault_is_never_retried[gate]
    FAILED tests/test_train.py::test_a_gate_or_review_fault_is_never_retried[review]
    FAILED tests/test_train.py::test_train_run_stops_at_a_refused_push - Attribut...
    FAILED tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    FAILED tests/test_train.py::test_train_run_cancels_between_steps - AssertionE...
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    FAILED tests/test_train.py::test_a_killed_train_run_resumes - AssertionError:...
    FAILED tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes - Ass...
    FAILED tests/test_train.py::test_an_ejection_that_cant_be_recorded_still_ejects
    70 failed, 2087 passed, 69 skipped in 707.77s (0:11:47)

### Call 53

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land.py tests/test_machine.py tests/test_retro.py tests/test_factory_agent.py tests/test_board.py 2>&1 | grep -E '^E  +[A-Za-z]*Error|^FAILED' | sed 's/ - .*//' | awk '{print $1,$2,$3}' | sort | uniq -c | sort -rn | head -30
Exit: 0
Output:
       1 FAILED tests/test_train.py::test_the_step_memos_change_no_step
       1 FAILED tests/test_train.py::test_the_memo_changes_no_reading
       1 FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
       1 FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
       1 FAILED tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
       1 FAILED tests/test_train.py::test_checks_failing_as_stacked_pause_as_a_review_ejection
       1 FAILED tests/test_train.py::test_changed_read_only_checks_go_to_the_approver
       1 FAILED tests/test_train.py::test_an_ejection_that_cant_be_recorded_still_ejects
       1 FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
       1 FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
       1 FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
       1 FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
       1 FAILED tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build
       1 FAILED tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
       1 FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
       1 FAILED tests/test_train.py::test_a_train_of_two_never_reuses_the_tips_round_gate
       1 FAILED tests/test_train.py::test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping
       1 FAILED tests/test_train.py::test_a_train_conflict_goes_to_the_resolver_with_every_change
       1 FAILED tests/test_train.py::test_a_staged_modify_delete_resolution_lands[staged-UD]
       1 FAILED tests/test_train.py::test_a_review_ejection_drops_its_resolution

### Call 54

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; uv run --group dev pytest -q -x tests/test_train.py -k test_the_memo_changes_no_reading 2>&1 | grep -B15 'AttributeError' | head -40
Exit: 0
Output:
            under a close) is skipped: an ordering hint never stops a gate. Its own reading, never
            `_change_trees()`'s, so `dep_states()` keeps its own."""
            count = 0
            for path, name in factory.worktrees(root):
                if name == change or not factory.DIR_RE.match(name):
                    continue
                folder = path / factory.work_rel(path) / name
                try:
                    text = (folder / "intent.md").read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError):
                    continue
                if factory.frontmatter(text).get("stage") == "dropped":
                    continue
    >           ids = [*factory.depends_ids(text), *(factory.holding.held(folder) or [])]
                                                     ^^^^^^^^^^^^^^^^^^^^
    E           AttributeError: module 'factory_holding' has no attribute 'held'

    plugins/factory/scripts/machine_pool.py:275: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_memo_changes_no_reading - AttributeError...

### Call 55

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; grep -n 'factory\.holding\|factory\.[a-z_]*\.[a-zA-Z_]*(' plugins/factory/scripts/machine_pool.py | head
Exit: 0
Output:
    275:        ids = [*factory.depends_ids(text), *(factory.holding.held(folder) or [])]

### Call 56

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader; uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py; uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    >       assert not missing, f"machine_pool.py's docstring lacks {missing}"
    E       AssertionError: machine_pool.py's docstring lacks ['run_records.py']
    E       assert not ['run_records.py']

    tests/test_modules.py:831: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_machine_pool_docstring_holds_the_rules
    1 failed, 929 passed, 1 skipped in 603.79s (0:10:03)

