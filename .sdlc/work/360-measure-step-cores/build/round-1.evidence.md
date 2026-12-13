# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46fc17aa-f0a7-4ae1-9fcf-edd0c79674bb
Task: build

### Call 1

Command:
    ls .sdlc/work/360-measure-step-cores && cat .sdlc/work/360-measure-step-cores/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The named suites pass, including each requirement's test listed above.
    - The `portable` run passes R5's test.

    The person's check, after landing: run a real factory build and landing on a machine that has the accounting (macOS or Linux). Then confirm:
    1. The change's `runs/machine-use.jsonl` holds one row for each gate, each `check` and each agent session, with plausible `cpu`/`wall` (for example, a gate using several cores and an agent session under one).
    2. Its `Close` commit carries `Sdlc-Use` lines.
    3. `/sdlc:retro` shows `pipeline.use` by step.

    This check is a paid run, so it is the person's and not a requirement's.

    ## Boundaries

    - **Always:** record a use row for every heavy step that has a change folder and ran on a platform with the accounting. Keep the kinds apart. State that `cpu` is a lower bound and `peak` is the largest single process's.
    - **Ask first:** any change to a weight, the share, the queue's order or admission, which is 2026-12-13-21's. Any per-command split of an agent session, which is 2026-12-13-20's. Measuring the hand gate.
    - **Never:** add a wait, a lock or a dependency to a step. Refuse or fail a step because measuring failed. Read a use row as a verdict. Write from the board, `status` or the retrospective. Change an existing `Sdlc-*` line.

    ?? .sdlc/work/360-measure-step-cores/
    f99ccc67 File 2026-12-13-21
    a7fdbba8 Retire 2026-12-13-14
    b95d83f5 File 2026-12-13-20

### Call 2

Command:
    grep -n "def machine_slots\|MACHINE_WAITS\|def _append_wait\|def machine_share\|def step_weight\|RESOLVE_RECORDS\|def _gate_step\|def agent_hold\|AGENT_HOLD\|def _record_write\|def _utc_now\|SlotWaitExpired\|MemoryWaitExpired\|step=\"" plugins/factory/scripts/factory.py | head -80; wc -l plugins/factory/scripts/factory.py
Exit: 0
Output:
    5803:            root, machine, folder.name, "gate", level, step="gate", record=folder
    5823:    except SlotWaitExpired as e:
    5826:        busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
    6823:    weight = AGENT_HOLD["weight"] or 1
    6846:AGENT_HOLD = {"weight": 0}
    6850:def agent_hold(
    6855:    reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block; its
    6857:    with machine_slots(root, machine, change, kind, level, step="agent", record=record) as got:
    6858:        AGENT_HOLD["weight"] = step_weight(kind, machine["slots"], machine["gate_jobs"])
    6862:            AGENT_HOLD["weight"] = 0
    6865:def _agent_wait_problem(e: SlotWaitExpired) -> str:
    6867:    what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
    7798:    except SlotWaitExpired as e:
    8028:    except SlotWaitExpired as e:
    8463:            root, machine, folder.name, "accept", "land", step="accept", record=folder
    8468:    except SlotWaitExpired as e:
    8774:RESOLVE_RECORDS = (
    8776:    Path("runs") / "resolver.sessions", MACHINE_WAITS,
    9405:    except SlotWaitExpired as e:
       10578 plugins/factory/scripts/factory.py

### Call 3

Command:
    sed -n 1025,1070p plugins/factory/scripts/factory.py; sed -n 5070,5170p plugins/factory/scripts/factory.py; sed -n 5265,5520p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return max(1, usable_cores() * weight // max(1, slots))


    def held_weight() -> int:
        """The weight this process's agent session holds, from `MACHINE_HELD`: 0 when unset or not a
        whole number of 1 or more."""
        said = os.environ.get(MACHINE_HELD, "")
        return int(said) if said.isdigit() and int(said) > 0 else 0


    # Memory pressure, which a gate waits out before it takes a free slot (237 R6, R8): read every
    # `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    # kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
    # PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
    # more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    MEMORY_POLL = 5.0
    MEMORY_PSI = 10.0
    MEMORY_FREE = 0.10
    MEMORY_LOAD = 90

### Call 4

Command:
    sed -n 5680,5850p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
        if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)
        verdict = "PASS" if code == 0 and not changed else "FAIL"
        # Checked again after the slot wait and the run, before the earlier record is read: one
        # rewritten by hand meanwhile would be vouched along with this attempt.
        if why := _unvouched_refusal(root, folder, path):
            why = why.replace("nothing was run", "this attempt was not recorded")
            return emit({"change": folder.name, "refusals": [why]}, 1)
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        output = _placeholders(output, root)
        # The `python` the check's `PATH` finds first, so an interpreter not the host's shows (332).
        python = _placeholders(python_found(child_env()), root)
        tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
        tail = tail or "    (no output)\n"
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        # Only a round check's attempt says its scope, so a full one reads as it always has (R3).
        said = "Scope: round\n" if scope == "round" else ""
        section = (
            f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n{said}"

### Call 5

Command:
    sed -n 6800,6870p plugins/factory/scripts/factory.py; sed -n 8440,8480p plugins/factory/scripts/factory.py; sed -n 8770,8780p plugins/factory/scripts/factory.py; grep -n "machine_slots\|accept_share" plugins/factory/scripts/*.py
Exit: 0
Output:
        COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
        Path("runs") / "resolver.sessions", MACHINE_WAITS,
    )  # fmt: skip


    COUNTER = ".sdlc/last-id"
    plugins/factory/scripts/landing.py:1486:        with factory.machine_slots(
    plugins/factory/scripts/landing.py:1490:            cpus = factory.accept_share(machine)
    plugins/factory/scripts/factory.py:424:# How long it waited for its slots first (`machine_slots()`'s `waited`, 0.0 for none), for the
    plugins/factory/scripts/factory.py:5073:# is (R4); only `machine_slots()` removes a dead one (`_clear_dead_holds()`). Each memory reading
    plugins/factory/scripts/factory.py:5273:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    plugins/factory/scripts/factory.py:5282:    """`machine_slots()` found its weight free but the machine still short of memory at
    plugins/factory/scripts/factory.py:5343:def machine_slots(
    plugins/factory/scripts/factory.py:5710:        with machine_slots(
    plugins/factory/scripts/factory.py:5802:        with machine_slots(
    plugins/factory/scripts/factory.py:6854:    """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
    plugins/factory/scripts/factory.py:6857:    with machine_slots(root, machine, change, kind, level, step="agent", record=record) as got:
    plugins/factory/scripts/factory.py:8462:        with machine_slots(
    plugins/factory/scripts/factory.py:8466:            cpus = accept_share(machine)
    plugins/factory/scripts/factory.py:8484:def accept_share(machine: dict) -> int:

### Call 6

Command:
    sed -n 8484,8495p plugins/factory/scripts/factory.py; grep -n "gate_weight" plugins/factory/scripts/factory.py | head; sed -n 1470,1510p plugins/factory/scripts/landing.py
Exit: 0
Output:
                found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY, cpus)
        except factory.SlotWaitExpired as e:
            why = f"{e}, so no check ran and no attempt was recorded"
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        row = {"cause": "checks", "since": since, "until": factory._utc_now()}
        (folder / factory.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
        with (folder / factory.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
        return factory.emit({**found, **out, "ran": True, "held": None})


    def _note_says(folder: Path, line_re: re.Pattern) -> bool:
        """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
        path = folder / "findings.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            if line.startswith("## "):
                break
            if line_re.match(line.strip()):
                return True

### Call 7

Command:
    grep -n "MACHINE_WAITS\|def machine_waits\|def _json_rows\|def _run_time\|def _seconds_of\|def pipeline_counts\|machine_waits\|WAIT_STEPS\|def wait_by\|^def \|^[A-Z_]* = " scripts/factory_records.py | head -80
Exit: 0
Output:
    166:HOLDER_RE = re.compile(r"^HOLDER: (.+?)\s*$")
    167:RETRY_RE = re.compile(r"^RETRY: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    168:DEADLINE_RE = re.compile(r"^DEADLINE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    169:ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
    170:NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
    172:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    175:HELD = Path("runs") / "held.md"
    176:HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    178:APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
    179:RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
    181:PAUSES = ("decide", "move", "upgrade", "spec")
    184:UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
    189:LAND_STEP = Path("runs") / "land-step.md"
    190:LAND_STOPS = ("stop", "eject")
    191:LAND_STEPS = (
    197:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    198:MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
    199:TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
    200:WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
    201:LAND_TIMES = Path("runs") / "land-times.jsonl"

### Call 8

Command:
    grep -n "MACHINE_WAITS\|machine_waits\|def _json_rows\|def _run_time\|def _seconds_of\|def pipeline_counts\|WAIT_STEPS\|STEP_KINDS\|def step_weight" scripts/*.py plugins/factory/scripts/*.py tests/*.py | grep -v "^plugins/factory/scripts/factory.py:5" 
Exit: 0
Output:
    tests/test_archive.py:2660:             **ROUND_GATES, "runs/machine-waits.jsonl": MACHINE_WAITS}  # fmt: skip
    tests/test_gate_queue.py:837:    [row] = [json.loads(ln) for ln in (folder / factory.MACHINE_WAITS).read_text().splitlines()]
    tests/test_modules.py:1747:    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
    tests/test_metrics.py:2400:def test_machine_waits_split_ready_wait_and_idle() -> None:
    tests/test_metrics.py:2427:def test_the_causes_still_add_up_with_machine_waits() -> None:
    tests/test_machine.py:332:    for name in ("TICKET_KINDS", "GATE_SHARE", "STEP_KINDS"):
    tests/test_machine.py:334:    for kind in factory.STEP_KINDS:
    tests/test_machine.py:1089:    path = folder / factory.MACHINE_WAITS
    tests/test_machine.py:1109:WAIT_STEPS = {"gate": "gate", "check": "check", "accept": "accept", "precheck": "precheck",
    tests/test_machine.py:1113:@pytest.mark.parametrize("kind", list(WAIT_STEPS))
    tests/test_machine.py:1124:    assert row["step"] == WAIT_STEPS[kind] and row["took"] is True, row
    tests/test_machine.py:1138:    assert not (folder / factory.MACHINE_WAITS).exists()
    tests/test_machine.py:1160:    """359 R11: `machine_waits()` reads each row; one with neither `pool` nor `memory` is its
    tests/test_machine.py:1175:    found = RECORDS.machine_waits(rows)
    tests/test_machine.py:1187:        assert RECORDS.machine_waits(text) == []
    tests/test_machine.py:1195:    assert factory.MACHINE_WAITS in factory.RESOLVE_RECORDS
    tests/test_machine.py:1205:    first = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
    tests/test_machine.py:1208:    text = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
    tests/test_retro.py:6867:def test_the_retro_counts_machine_waits_by_step_and_cause(tmp_path: Path) -> None:
    tests/test_retro.py:6916:    machine = sdlc.retro._machine_waits([{"machine_waits": [row]}])

### Call 9

Command:
    sed -n 1935,2060p scripts/factory_records.py; sed -n 1173,1300p scripts/factory_records.py
Exit: 0
Output:
        try:
            return datetime.strptime(value, RUN_TIME_FORMAT).replace(tzinfo=UTC)
        except (TypeError, ValueError):
            return None


    def _json_rows(text: str) -> list[dict]:
        rows = []
        for line in text.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                rows.append(row)
        return rows


    def timed_rows(text: str) -> list[tuple[datetime, datetime, str]]:
        """`runs/costs.jsonl`'s rows that say when they ran, as `(started, ended, role)`, in order:

### Call 10

Command:
    sed -n 1,140p scripts/metrics.py; grep -n "^def \|_pairs\|_word\|def parse_trailers" scripts/metrics.py
Exit: 0
Output:
    1920:    return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"
    1927:def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
    1931:    and None when none is. Every value is `_model_word()`: a `,` would split it, a `:` make it a
    1936:        found = {_model_word(v.strip())[:RUNTIME_CAP] for v in values if str(v).strip()}
    1947:    return f"Sdlc-Runtime: {_pairs(fields)}" if fields else None
    1958:def requirements(text: str) -> dict[str, str]:
    1990:def _drift(draft: str, spec: str) -> int:
    1996:def spec_line(spec: str | None, counts: dict | None, tier: int) -> str | None:
    2006:    models = sorted({_model_word(m) for m in (counts or {}).get("models") or () if str(m).strip()})
    2012:        return f"Sdlc-Spec: {_pairs(fields)}"
    2036:    return f"Sdlc-Spec: {_pairs(fields)}"
    2039:def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    2051:def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
    2055:    lines = [f"Sdlc-Rework: {_pairs(fields)}"] if fields else []
    2057:        lines.append(f"Sdlc-Review: {_word(role)} {_pairs(r)}")
    2058:    lines.append(f"Sdlc-Happy: {_pairs(first_time)}")
    2060:        lines.append(f"Sdlc-Spike: {_pairs(spiked)}")
    2064:def _word_text(value: str) -> str:
    2069:def _value(raw: str) -> object:
    2079:def parse_trailers(body: str | None) -> dict | None:

### Call 11

Command:
    sed -n 140,305p scripts/metrics.py; sed -n 1660,1682p scripts/metrics.py; sed -n 2060,2200p scripts/metrics.py
Exit: 0
Output:
                out.setdefault("prompts", {})[name] = fields
            elif key == "tool" and name:
                out.setdefault("tools", {})[name] = fields
            elif key == "calls" and name:
                out.setdefault("calls", {})[name] = fields
            elif key == "extra" and name:
                out.setdefault("extra", {})[name] = fields
            elif key == "skill" and name:
                out.setdefault("skills", {})[name] = fields
            elif key == "aftergate" and name:
                out.setdefault("after_gate", {})[name] = fields
            elif key == "blocked" and name:
                out["blocked"][name] = fields.get("minutes", 0)
            elif key == "review" and name:
                out.setdefault("reviews", {})[name] = fields
            elif key in ("fixes", "retired", "triaged") and name:
                out.setdefault(key, {})[name] = fields
            else:
                out[key] = fields
        return out if found else None

### Call 12

Command:
    grep -n "def measure_change\|def finish\|Sdlc-Coverage\|coverage\|tail\b\|tail\.\|tail =\|def _ready_split\|spec=failed\|runtime=failed\|way ==\|dropped" scripts/closing.py | head -60
Exit: 0
Output:
    961:    `push_failed`, never a failed close, and last `cleanup`. A dropped change's `record`
    968:    shipped or a dropped change, and `_run_close_steps()` runs them under the lock.
    973:    dropped change's folder never reaches main's tree; its `Drop` merge makes its commits
    1073:    or dropped with its reason, a worktree or main checkout not clean, a base branch close
    1079:    if kind not in ("shipped", "dropped"):
    1084:    elif kind == "dropped" and not sdlc.dropped_reason((folder / "intent.md").read_text("utf-8")):
    1086:            f"{branch} is dropped with no `## {sdlc.DROPPED}` section saying why: run /sdlc:drop"
    1100:    if kind == "dropped":
    1101:        # A dropped change is recorded whatever the base has done since: nothing of it lands.
    1147:    if kind == "dropped" or (
    1165:    # base branch already holds that the remote doesn't. A dropped branch may be behind the base
    1169:        if kind == "dropped":
    1174:        coming = [] if written else [f"(new) {'Drop' if kind == 'dropped' else 'Close'} {branch}"]
    1182:    if c.kind == "dropped":
    1257:    if c.kind == "dropped":
    1258:        if not sdlc.dropped_reason(text):
    1260:        c.kept["reached"] = (sdlc.frontmatter_list(text, "dropped_at") or [""])[0] or "unknown"
    1270:        summary, lines = {"coverage": f"none: capture failed: {type(e).__name__}"}, []
    1271:        lines = [f"Sdlc-Coverage: {summary['coverage']}"]
    1273:    c.report["measure"] = {"coverage": summary["coverage"], "trailers": lines}

### Call 13

Command:
    sed -n 382,445p scripts/closing.py; sed -n 500,640p scripts/closing.py
Exit: 0
Output:
        except Exception as e:
            return from_history(f"capture failed: {type(e).__name__}")


    def fix_trailers(main: Path, branch: str) -> list[str]:
        """An `Sdlc-Fixes:` line for each bug the change's intent names on `fixes:`, with its
        severity, reported date and introducing change as the register held them in the newest commit
        on the branch that still had the entry; `unknown` where none did. Never raises on a git or
        read failure: a fix that can't be described is still recorded. A coding error raises."""
        try:
            rel = sdlc.work_rel(main)
            intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md") or ""
            fixes = sdlc.frontmatter_list(intent, "fixes") or []
            found: dict[str, dict] = {}
            paths = [f"{rel}/{sdlc.INBOX}", f"{rel}/{sdlc.OLD_INBOX}"]
            shas = (sdlc._git(main, "log", "--format=%H", branch, "--", *paths) or "").split()
            for sha in shas:
                if all(f in found for f in fixes):
                    break
                for rel in paths:

### Call 14

Command:
    sed -n 1380,1600p scripts/retro.py
Exit: 0
Output:
        for k in ("important", "nit", "preexisting"):
            total[k] += found.get(k) if isinstance(found.get(k), int) else 0
        for p in sdlc.FINDING_PASSES:
            total["passes"][p] += found.get(p) if isinstance(found.get(p), int) else 0
        # The fresh reviewer's count, only from trailers that carry it, as `fresh_counted` says.
        if isinstance(found.get("fresh"), int):
            total["fresh_counted"] += 1
            total["fresh"] += found["fresh"]
            total["fresh_wrong"] += found.get("fresh_wrong") or 0
        if not all(d in found for d in sdlc.COUNTED):
            return
        total["answered"] += 1
        for d in sdlc.COUNTED:
            # `fixed=correctness:2` reads as a dict, `fixed=0` as 0, and a lone `pass:n` as a dict.
            by = found[d] if isinstance(found[d], dict) else {}
            for p in sdlc.FINDING_PASSES:
                total["dispositions"][d][p] += by.get(p) or 0


    def _in_change_summary(ms: list[dict], median) -> dict:

### Call 15

Command:
    grep -rn "dominant\|per_change.*machine\|\[\"machine\"\]\|machine_wait\b" scripts/ skills/ plugins/ docs/ --include=*.py --include=*.md | grep -v "^scripts/retro.py:14" | head -20; grep -n "machine_waits\|machine-waits" docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    scripts/board.py:181:                card["machine_wait"] = {
    scripts/retro.py:1556:                "machine_wait": round(
    scripts/retro.py:2538:        f"{said[machine['dominant']]}."
    plugins/factory/scripts/landing.py:1484:    machine = factory.load_config(root)[0]["machine"]
    plugins/factory/scripts/factory.py:815:    cfg["machine"], machine_warnings = _machine(root, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:967:    warnings += [f"unknown key machine.{key}" for key in table if key not in DEFAULTS["machine"]]
    plugins/factory/scripts/factory.py:5707:    machine = cfg["machine"]
    plugins/factory/scripts/factory.py:5799:    machine = cfg["machine"]
    plugins/factory/scripts/factory.py:6822:    slots = load_config(cwd)[0]["machine"]["slots"]
    plugins/factory/scripts/factory.py:7791:                cfg["machine"],
    plugins/factory/scripts/factory.py:8017:        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    plugins/factory/scripts/factory.py:8460:    machine = load_config(root)[0]["machine"]
    plugins/factory/scripts/factory.py:9404:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
    plugins/factory/README.md:347:  `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    docs/REFERENCE.md:1769:`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    docs/REFERENCE.md:1778:waits for the machine, by step and by cause, from `runs/machine-waits.jsonl` (*Metrics*). `round_check`, over the landed
    docs/REFERENCE.md:2132:machine's slots, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    docs/REFERENCE.md:2148:`runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    docs/REFERENCE.md:2150:`Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    docs/REFERENCE.md:2159:the ready wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each

### Call 16

Command:
    sed -n 2500,2560p scripts/retro.py; sed -n 340,355p plugins/factory/README.md; sed -n 1764,1782p docs/REFERENCE.md; sed -n 2155,2165p docs/REFERENCE.md
Exit: 0
Output:
    `wait` (the slot wait and any memory wait before it, each attempt's `Waited:` line) as `n`, `median`
    and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    `commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    `seconds` alone, and the hand gate's `build/gate.md` is in neither. `machine` is those changes'
    waits for the machine, by step and by cause, from `runs/machine-waits.jsonl` (*Metrics*). `round_check`, over the landed
    changes whose round gate ran a round check (`changes`, `n`): those a landing's gate then ejected
    (`missed`), their gate ejections (`ejections`) and `rate`. It is an upper bound on the round
    check's misses: a train's prefix can fail on two changes meeting as well as on a test it skipped.
    `red_gate`: the round gate files (`builds`), those with any
    of 0. When reading the records for it fails, the line is still written without them, and
    `Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries the five every idle split has had (`process.lead.idle_causes`),
    `idle_pool`'s and `idle_memory`'s over the lines that carry them, and the report names them after
    the ready wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each
    cause, not when: close lays its span out as the slots' wait first, then memory's, in proportion.
    The retrospective's pipeline also reads those rows as recorded (`pipeline.machine`): each step's
    waits and the spread of their seconds, the seconds by cause, whether the slots or memory dominate,
    and the seconds per factory change, the evidence for sizing `[machine] slots`.

    What the change ran on goes on the line after it, on every `Close` and `Drop` commit:

### Call 17

Command:
    sed -n 1,120p tests/test_machine.py; sed -n 1040,1220p tests/test_machine.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_wait_row_written_mid_rebase_is_staged() -> None:
        """359 R10: a resolver's or builder's session during a landing's rebase may add a wait row; it
        is one of the records `resolve --continue` stages, as `LAND_TIMES` is, so the rebase never
        refuses on it."""
        assert factory.MACHINE_WAITS in factory.RESOLVE_RECORDS


    def test_a_second_wait_adds_a_row_and_keeps_the_first(tmp_path, monkeypatch) -> None:
        """359 R10: each wait of a change's steps adds its own row; a later one never rewrites an
        earlier one."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        first = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        text = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        assert text.startswith(first) and len(_rows(folder)) == 2, text

### Call 18

Command:
    grep -n "^def _step_change\|^STEPS\|^def _repo\|^def _hold_all\|^def _common\|^RECORDS\|^def _holds" tests/test_machine.py; grep -n "def machine_of" -A8 tests/*.py plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    197:RECORDS = _load("factory_records_machine", ROOT / "scripts" / "factory_records.py")
    348:def _repo(tmp_path: Path) -> Path:
    447:def _common(root: Path) -> Path:
    458:def _hold_all(stack: ExitStack, root: Path, slots: int) -> None:
    841:def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list, Path]:
    881:STEPS = {
    1020:RECORDS = _load("factory_records_machine", ROOT / "scripts" / "factory_records.py")
    1023:def _holds(root: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:1020:def machine_of(slots: int, gate_jobs: int = 1) -> dict:
    plugins/factory/scripts/factory.py-1021-    """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool."""
    plugins/factory/scripts/factory.py-1022-    slots = max(1, slots)
    plugins/factory/scripts/factory.py-1023-    return {"slots": slots, "gate_jobs": gate_jobs,
    plugins/factory/scripts/factory.py-1024-            "gate_weight": step_weight("gate", slots, gate_jobs)}  # fmt: skip
    plugins/factory/scripts/factory.py-1025-
    plugins/factory/scripts/factory.py-1026-
    plugins/factory/scripts/factory.py-1027-# What a gate (or an accept) weighs: three quarters of the pool, shared by `gate_jobs` (355 R2).
    plugins/factory/scripts/factory.py-1028-GATE_SHARE = (3, 4)

### Call 19

Command:
    sed -n 340,470p tests/test_machine.py; sed -n 820,1020p tests/test_machine.py
Exit: 0
Output:
        return "Bash" in [t.strip() for t in tools[len("tools:") :].split(",")]


    @pytest.mark.portable
    def test_agents_that_run_commands_are_asked_to_keep_their_share() -> None:
        """R12: every agent with `Bash` is asked in plain words to keep what it runs within
        `SDLC_CPUS` and to run the whole check only through its prompt's `check` command; none is
        handed a test runner's flag for it."""
        runners = [p for p in sorted(AGENTS.glob("*.md")) if _runs_commands(p)]
        assert {p.stem for p in runners} >= {"builder", "resolver", "reviewer-behaviour"}, runners
        for path in runners:
            text = " ".join(path.read_text(encoding="utf-8").split())
            assert SHARE_WORDS in text and CHECK_WORDS in text, path.name
        for path in AGENTS.glob("*.md"):
            assert '-n "${SDLC_CPUS' not in path.read_text(encoding="utf-8"), path.name


    # ---------------------------------------------------------------- 359: what a step publishes

    RECORDS = _load("factory_records_machine", ROOT / "scripts" / "factory_records.py")

### Call 20

Command:
    sed -n 2330,2460p tests/test_metrics.py; sed -n 6860,6930p tests/test_retro.py
Exit: 0
Output:
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", {"decision.md": READY})
        machine = _pipeline(root)["machine"]
        assert machine["dominant"] == "none" and machine["steps"] == {}
        assert machine["seconds"] == {"pool": 0.0, "memory": 0.0, "unknown": 0.0}
        (tmp_path / "hand").mkdir()
        root = _repo(tmp_path / "hand")
        _close(root, "001-by-hand")
        machine = _pipeline(root)["machine"]
        assert (machine["n"], machine["per_change"], machine["dominant"]) == (0, None, "none")


    def test_memory_dominates_when_it_held_the_more() -> None:
        """359 R15: with more seconds waiting for memory than for slots, `memory` dominates, and the
        report says so."""
        row = {"step": "agent", "pool": 10.0, "memory": 50.0, "unknown": 0.0}
        machine = sdlc.retro._machine_waits([{"machine_waits": [row]}])
        assert machine["dominant"] == "memory" and machine["per_change"] == 60.0, machine
        text = "\n".join(sdlc.retro._machine_text(machine))
        assert "slots 10s, memory 50s" in text and "memory dominates" in text, text

### Call 21

Command:
    grep -n "measure_change\|spec=failed\|runtime=failed" tests/test_metrics.py | head -20; grep -n "measure_change" tests/*.py | grep -v test_metrics | head
Exit: 0
Output:
    tests/test_archive.py:849:    _, lines = sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    tests/test_archive.py:2433:    return sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    tests/test_archive.py:2825:    trailer line `measure_change()` returns carries it."""
    tests/test_nits.py:212:    for fn in (sdlc.cmd_release, sdlc.cmd_publish, sdlc.closing.measure_change):
    tests/test_register_lands.py:342:    real = sdlc.closing.measure_change
    tests/test_register_lands.py:349:    monkeypatch.setattr(sdlc.closing, "measure_change", measure)
    tests/test_retro.py:3901:    _, lines = sdlc.closing.measure_change(root, "001-keep-one-draft", sdlc.load_config(root)[0])
    tests/test_train.py:159:    real = sdlc.closing.measure_change
    tests/test_train.py:166:    monkeypatch.setattr(sdlc.closing, "measure_change", pausing)

### Call 22

Command:
    sed -n 2400,2445p tests/test_archive.py; sed -n 2630,2700p tests/test_archive.py; sed -n 1,40p tests/test_archive.py | grep -n "import\|sdlc ="
Exit: 0
Output:
    def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:
        """343 R6: a raising reader drops only the `idle_*` fields: the line is as it would be without
        them, the coverage word is `idle_split=failed`, the error is kept, and close measures on."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    19:from __future__ import annotations
    21:import importlib.util
    22:import json
    23:import os
    24:import re
    25:import shutil
    26:import subprocess
    27:import sys
    28:from datetime import UTC, date, datetime
    29:from pathlib import Path
    31:import pytest
    37:    spec = importlib.util.spec_from_file_location("sdlc_archive", ROOT / "scripts" / "sdlc.py")
    38:    mod = importlib.util.module_from_spec(spec)

### Call 23

Command:
    sed -n 1,60p tests/test_metrics.py | grep -n "import\|^[a-z_]* = \|def \|fixture"; grep -n "closing\.\|sdlc\.closing\|def _repo\|def gh\b" tests/test_metrics.py | head; ls tests/conftest.py && grep -n "def gh\|fixture" tests/conftest.py | head
Exit: 0
Output:
    20:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    21:metrics = importlib.util.module_from_spec(_spec)
    31:def _at(minutes: float) -> str:
    35:def user(t: float, text: object, branch: str = BRANCH, **kw) -> dict:
    40:def cmd(t: float, name: str, args: str = "", branch: str = BRANCH) -> dict:
    45:def turn(t: float, minutes: float, branch: str = BRANCH) -> dict:
    50:def asst(t: float, mid: str, tools: list[dict] = (), branch: str = BRANCH, tokens: int = 10,
    59:def tool(name: str, ident: str = "t1", **inp) -> dict:
    1345:    found = sdlc.closing._factory_files(tmp_path, name)
    1376:    found = sdlc.closing._factory_files(tmp_path, name)
    1408:    found = sdlc.closing._factory_files(tmp_path, name)
    1538:    found = sdlc.closing._factory_files(tmp_path, name)
    tests/conftest.py
    14:@pytest.fixture(scope="session", autouse=True)
    32:@pytest.fixture(autouse=True)
    51:@pytest.fixture(autouse=True)
    245:@pytest.fixture
    246:def gh(tmp_path: Path, monkeypatch):
    269:# (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    314:@pytest.fixture

### Call 24

Command:
    sed -n 1320,1380p tests/test_metrics.py
Exit: 0
Output:
        git("init", "-q", "-b", "main")
        (tmp_path / "README.md").write_text("a repo\n", encoding="utf-8")
        git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
        git("checkout", "-q", "-b", name)
        folder = tmp_path / ".sdlc" / "work" / name
        (folder / "reviews" / "round-1").mkdir(parents=True)
        (folder / "decision.md").write_text("I read every round.\n\nDECISION: READY\n", "utf-8")
        (folder / "reviews" / "round-1" / "code.md").write_text(
            "Status: read.\nVERDICT: CHANGES\n- CHANGE: src/drafts.py:3: saves twice\n", "utf-8"
        )
        (folder / "reviews" / "round-1" / "test.md").write_text(
            "Hmm.\nVERDICT: PASS\nVERDICT: CHANGES\n- CHANGE: tests/x.py: one\n", "utf-8"
        )
        git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "built")
        found = sdlc.closing._factory_files(tmp_path, name)
        assert found["decision"] == "READY"
        assert found["reviews"]["code"] == {"changes": 1, "requests": 1}
        assert found["reviews"]["test"]["changes"] == 0

### Call 25

Command:
    grep -n "def _gate_config" -A25 tests/factory_helpers.py; grep -n "def _agent_change" -A20 tests/test_machine.py; grep -n "GATE_TIMEOUT\b" plugins/factory/scripts/factory.py | head -5; grep -n "def _run_check" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    5630-    git hook it fires, may move a ref (326). Raises what `subprocess.run` raises."""
    5631-    _git_forget()
    5632-    if capture:
    5633-        return subprocess.run(
    5634-            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    5635-            stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    5636-            env={**child_env(cpus), **(extra or {})},
    5637-        )  # fmt: skip
    5638-    return subprocess.run(
    5639-        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    5640-        env={**child_env(cpus), **(extra or {})},
    5641-    )  # fmt: skip
    5642-
    5643-
    5644-# A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
    5645-# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    5646-# removed by the next attempt that isn't busy, by `verdicts --record` once it is stale, and by
    5647-# `park --clear` once past its deadline. Key lines, then `- NOTE:` lines, as `runs/stopped.md`;
    5648-# `sdlc`'s `factory_records.py` keeps copies of these and of `parking.read_park()`, pinned by tests.
    5649-# The park's rules are `parking.py`'s docstring.

### Call 26

Command:
    tail -40 tests/test_machine.py; grep -n "def _but_the_wait\|def _ticking\|^BUILT\|import sys" tests/test_machine.py
Exit: 0
Output:
        is one of the records `resolve --continue` stages, as `LAND_TIMES` is, so the rebase never
        refuses on it."""
        assert factory.MACHINE_WAITS in factory.RESOLVE_RECORDS


    def test_a_second_wait_adds_a_row_and_keeps_the_first(tmp_path, monkeypatch) -> None:
        """359 R10: each wait of a change's steps adds its own row; a later one never rewrites an
        earlier one."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        first = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)
        text = (folder / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        assert text.startswith(first) and len(_rows(folder)) == 2, text
    475:def _but_the_wait(folder: Path, before: dict[str, bytes]) -> list[dict]:
    484:BUILT = "Built it.\n\n## Evidence\n\n$ true\n"
    690:def _ticking(real):

### Call 27

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 360: what a step used

    # A child that burns a little CPU, so a step's `cpu` is never 0.
    BURN = f'"{Path(sys.executable).as_posix()}" -c "sum(i * i for i in range(400000))"'


    def _use_rows(folder: Path) -> list[dict]:
        path = folder / factory.MACHINE_USE
        if not path.is_file():
            return []
        return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


    def _burning_change(tmp_path: Path, monkeypatch, kind: str) -> Path:
        """`_step_change()`, its check and build commands, its agent's session and its `sdlc.py
        accept` each running `BURN` as a child of this process."""
        root, _, _ = _step_change(tmp_path, monkeypatch, kind)
        _gate_config(root, BURN, f"build = {json.dumps(BURN)}\n")
        real_sdlc, real_claude = factory._sdlc, factory._claude

        def sdlc(args, cwd, **k):
            subprocess.run(factory._sh(BURN), check=True)
            return real_sdlc(args, cwd, **k)

        def claude(argv, cwd):
            subprocess.run(factory._sh(BURN), check=True)
            return real_claude(argv, cwd)

        monkeypatch.setattr(factory, "_sdlc", sdlc)
        monkeypatch.setattr(factory, "_claude", claude)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        return root


    # The step each kind's row names, and the kind of weight it took.
    USE_STEPS = {"gate": ("gate", "gate"), "land": ("gate", "gate"), "land-build": ("build", "gate"),
                 "check": ("check", "gate"), "accept": ("accept", "accept"),
                 "precheck": ("precheck", "accept"), "agent": ("agent", "agent")}  # fmt: skip


    @pytest.mark.parametrize("kind", list(STEPS))
    def test_each_step_kind_writes_one_use_row(tmp_path, capfd, monkeypatch, kind) -> None:
        """360 R1: each heavy step with a change folder adds one row to `runs/machine-use.jsonl`:
        its step and kind, level, since and until, the wall and CPU seconds of the block, the peak,
        its share, its weight, the weight its caller held and the pool."""
        root = _burning_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        STEPS[kind](root)
        capfd.readouterr()
        [row] = _use_rows(root / ".sdlc" / "work" / NAME)
        assert (row["step"], row["kind"]) == USE_STEPS[kind], row
        assert row["level"] == ("land" if kind in ("land", "land-build", "accept") else "normal")
        assert row["cpu"] > 0 and row["wall"] > 0, row
        assert row["share"] == int(SHARES[kind]) and row["pool"] == 6 and row["nested"] == 0, row
        assert row["weight"] == (1 if kind == "agent" else 4), row
        assert row["peak_kb"] is None or row["peak_kb"] > 0, row
        since = datetime.strptime(row["since"], "%Y-%m-%dT%H:%M:%SZ")
        assert since <= datetime.strptime(row["until"], "%Y-%m-%dT%H:%M:%SZ")


    def test_a_check_inside_an_agent_names_what_its_caller_held(tmp_path, monkeypatch) -> None:
        """360 R1: a check run inside an agent's session takes the gate's weight less the agent's,
        and its row says both."""
        root = _burning_change(tmp_path, monkeypatch, "check")
        monkeypatch.setenv(factory.MACHINE_HELD, "1")
        assert STEPS["check"](root) == 0
        [row] = _use_rows(root / ".sdlc" / "work" / NAME)
        assert (row["step"], row["weight"], row["nested"]) == ("check", 3, 1), row


    class _Usage:
        def __init__(self, cpu: float, maxrss: int) -> None:
            self.ru_utime, self.ru_stime, self.ru_maxrss = cpu * 0.75, cpu * 0.25, maxrss


    def _fake_resource(monkeypatch, readings: list) -> None:
        """A stand-in `resource` module whose `getrusage` gives `readings` in turn."""
        import types

        mod = types.ModuleType("resource")
        mod.RUSAGE_CHILDREN = -1

        def getrusage(who):
            assert who == -1
            reading = readings.pop(0)
            if isinstance(reading, Exception):
                raise reading
            return reading

        mod.getrusage = getrusage
        monkeypatch.setitem(sys.modules, "resource", mod)


    @pytest.mark.parametrize(("platform", "kb"), [("darwin", 2048), ("linux", 2 * 1024 * 1024)])
    def test_use_row_reads_rusage_across_the_block(tmp_path, monkeypatch, platform, kb) -> None:
        """360 R2: `cpu` is user plus system time's difference across the block; `peak_kb` is
        `ru_maxrss` in KiB, from bytes on macOS, and null when the block didn't raise it."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        monkeypatch.setattr(sys, "platform", platform)
        maxrss = 2 * 1024 * 1024
        _fake_resource(monkeypatch, [_Usage(10.0, 100), _Usage(13.5, maxrss),
                                     _Usage(20.0, maxrss), _Usage(21.0, maxrss)])  # fmt: skip
        machine = factory.machine_of(4)
        with factory.machine_slots(root, machine, "008-x", "gate", record=record):
            pass
        with factory.machine_slots(root, machine, "008-x", "gate", record=record):
            pass
        first, second = _use_rows(record)
        assert first["cpu"] == 3.5 and first["peak_kb"] == kb, first
        assert second["cpu"] == 1.0 and second["peak_kb"] is None, second


    def test_a_failed_or_timed_out_step_is_measured(tmp_path, capfd, monkeypatch) -> None:
        """360 R3: a check that fails, one that runs past the timeout, and `check`'s early return on
        the timeout each still write their row."""
        root = _burning_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        _gate_config(root, f"{BURN}; exit 1")
        assert STEPS["check"](root) == 1
        assert STEPS["gate"](root) == 0  # a FAIL is recorded, and the gate exits 0
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
        _gate_config(root, f"{BURN}; sleep 5")
        assert STEPS["check"](root) == 1
        STEPS["gate"](root)
        capfd.readouterr()
        rows = _use_rows(folder)
        assert [r["step"] for r in rows] == ["check", "gate", "check", "gate"], rows
        assert all(r["cpu"] > 0 for r in rows), rows
        assert all(r["wall"] >= 0.5 for r in rows[2:]), rows


    def test_a_wait_that_runs_out_writes_no_use_row(tmp_path, monkeypatch) -> None:
        """360 R4: a step that never held its slots keeps its wait row and writes no use row."""
        root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
        assert len(_rows(folder)) == 1 and not (folder / factory.MACHINE_USE).exists()


    @pytest.mark.portable
    def test_no_accounting_writes_no_row_and_the_step_runs(tmp_path, monkeypatch) -> None:
        """360 R5: with no `resource` module, as on Windows, measuring is None, no row is written
        and the block runs as it would; `resource` is never imported at the top of the script."""
        monkeypatch.setitem(sys.modules, "resource", None)
        assert factory._children_usage() is None
        record = tmp_path / "change"
        ran = []
        with factory.machine_slots(tmp_path, factory.machine_of(4), "008-x", "agent",
                                   record=record) as got:  # fmt: skip
            ran.append(got)
        assert ran and not (record / factory.MACHINE_USE).exists()
        text = (ROOT / "plugins" / "factory" / "scripts" / "factory.py").read_text(encoding="utf-8")
        assert "\nimport resource" not in text and "\nfrom resource" not in text


    def test_measuring_never_changes_a_step(tmp_path, capfd, monkeypatch) -> None:
        """360 R6: a row that can't be written, and an accounting that raises, change neither the
        step's exit, its gate record nor the slots it took and let go."""
        root = _burning_change(tmp_path, monkeypatch, "gate")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "_record_write", _refusing(factory._record_write))
        assert STEPS["gate"](root) == 0
        assert "Verdict: PASS" in (folder / "build" / "round-1.gate.md").read_text(encoding="utf-8")
        assert not (folder / factory.MACHINE_USE).exists()
        monkeypatch.undo()
        root = _burning_change(tmp_path / "raising", monkeypatch, "check")
        _fake_resource(monkeypatch, [OSError("no accounting"), RuntimeError("odd")])
        assert STEPS["check"](root) == 0
        capfd.readouterr()
        assert not (root / ".sdlc" / "work" / NAME / factory.MACHINE_USE).exists()
        machine = factory.machine_of(6)
        with factory.machine_slots(root, machine, "009-y", "ui-agent") as (slot, _):
            assert slot is not None, "the slots weren't let go"


    def _refusing(real):
        """`_record_write()`, refusing the use record alone."""

        def write(path, text, append=False):
            if path.name == factory.MACHINE_USE.name:
                raise PermissionError(path)
            return real(path, text, append)

        return write


    def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
        """360 R7: `gate --land --build` names its rows `build`, its wait's and its use's; the
        retrospective names `build` right after `gate`."""
        root = _burning_change(tmp_path, monkeypatch, "land-build")
        folder = root / ".sdlc" / "work" / NAME
        with _busy_for(root, 6, 0.6):
            STEPS["land-build"](root)
        capfd.readouterr()
        assert [r["step"] for r in _rows(folder)] == ["build"]
        assert [r["step"] for r in _use_rows(folder)] == ["build"]
        retro = _load("retro_steps", ROOT / "scripts" / "retro.py")
        assert retro.WAIT_STEPS[:2] == ("gate", "build")


    @pytest.mark.portable
    def test_resolve_records_hold_machine_use() -> None:
        """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
        assert factory.MACHINE_USE in factory.RESOLVE_RECORDS
    EOF
    grep -n "^import sys" tests/test_machine.py || sed -n 8,14p tests/test_machine.py
Exit: 0
Output:
    import json
    import os
    import subprocess
    import tomllib
    from contextlib import ExitStack, contextmanager
    from datetime import datetime, timedelta
    from pathlib import Path

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    s=s.replace("import subprocess\nimport tomllib\n","import subprocess\nimport sys\nimport tomllib\n",1)
    s=s.replace('''    retro = _load("retro_steps", ROOT / "scripts" / "retro.py")
        assert retro.WAIT_STEPS[:2] == ("gate", "build")''','''    assert SDLC.retro.WAIT_STEPS[:2] == ("gate", "build")''')
    s=s.replace('''    assert STEPS["gate"](root) == 0  # a FAIL is recorded, and the gate exits 0
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)''','''    STEPS["gate"](root)
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 1.5)''')
    s=s.replace('''    assert all(r["wall"] >= 0.5 for r in rows[2:]), rows''','''    assert all(r["wall"] >= 1.5 for r in rows[2:]), rows''')
    open(p,'w').write(s)
    EOF
    grep -n "SDLC.retro\|^import sys\|GATE_TIMEOUT\", 1.5" tests/test_machine.py; grep -n "^retro\|retro = \|_load_module(\"retro\|\"retro\"" scripts/sdlc.py | head
Exit: 0
Output:
    11:import sys
    1334:    monkeypatch.setattr(factory, "GATE_TIMEOUT", 1.5)
    1413:    assert SDLC.retro.WAIT_STEPS[:2] == ("gate", "build")
    142:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    328:    "retro": {
    732:    if cfg["retro"]["evidence"] and product is None:
    773:        "retro": cfg["retro"],
    8461:retro = _load_retro()
    8545:    "retro",
    9334:    threshold = cfg["retro"]["after_releases"]
    10992:    evidence = cfg["retro"]["evidence"]

### Call 29

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n 2 tests/test_machine.py -k "use_row or use_rows or measured or accounting or measuring or own_step or machine_use or what_its_caller" 2>&1 | tail -20
Exit: 0
Output:
    tests/test_machine.py:1361: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[land-build]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[gate] - ...
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[check]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[land] - ...
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[accept]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[agent]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[precheck]
    FAILED tests/test_machine.py::test_a_check_inside_an_agent_names_what_its_caller_held
    FAILED tests/test_machine.py::test_use_row_reads_rusage_across_the_block[darwin-2048]
    FAILED tests/test_machine.py::test_use_row_reads_rusage_across_the_block[linux-2097152]
    FAILED tests/test_machine.py::test_a_wait_that_runs_out_writes_no_use_row - A...
    FAILED tests/test_machine.py::test_measuring_never_changes_a_step - Attribute...
    FAILED tests/test_machine.py::test_a_landing_build_is_its_own_step - Assertio...
    FAILED tests/test_machine.py::test_resolve_records_hold_machine_use - Attribu...
    FAILED tests/test_machine.py::test_a_failed_or_timed_out_step_is_measured - A...
    FAILED tests/test_machine.py::test_no_accounting_writes_no_row_and_the_step_runs
    16 failed in 33.18s

### Call 30

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''            root, machine, folder.name, "gate", level, step="gate", record=folder
            ) as (slot, waited):'''
    new='''            root, machine, folder.name, "gate", level, step=key if build else "gate",
                record=folder,
            ) as (slot, waited):'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    Path("runs") / "resolver.sessions", MACHINE_WAITS,
    )  # fmt: skip'''
    new='''    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE,
    )  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    s=s.replace("# session's id, its session's wait for the machine, 359): staged","# session's id, its session's wait for the machine, 359, and what it used, 360): staged")
    open(p,'w').write(s)
    p='scripts/retro.py'
    s=open(p).read()
    old='WAIT_STEPS = ("gate", "check", "precheck", "accept", "agent")'
    assert old in s
    s=s.replace(old,'WAIT_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")')
    s=s.replace("# The steps that wait for the machine (359 R10), in the order","# The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order")
    open(p,'w').write(s)
    EOF
    grep -n "and what it used, 360\|a landing's build its own" plugins/factory/scripts/factory.py scripts/retro.py
Exit: 0
Output:
    scripts/retro.py:1388:# The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order the report names them; a step a row
    plugins/factory/scripts/factory.py:8836:# session's id, its session's wait for the machine, 359, and what it used, 360): staged by `--continue`, so they go into

### Call 31

Command:
    sed -n 1387,1390p scripts/retro.py; sed -n 8833,8838p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order the report names them; a step a row
    # names that isn't one of them is told after them.
    WAIT_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")

    # The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
    # cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    # session's id, its session's wait for the machine, 359, and what it used, 360): staged by `--continue`, so they go into
    # the rebased commit and the rebase never refuses on them.
    RESOLVE_RECORDS = (

### Call 32

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    s=s.replace("""# The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order the report names them; a step a row
    # names that isn't one of them is told after them.""","""# The steps that wait for the machine (359 R10), a landing's build its own (360 R7), in the order
    # the report names them; a step a row names that isn't one of them is told after them.""")
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace("""# session's id, its session's wait for the machine, 359, and what it used, 360): staged by `--continue`, so they go into
    # the rebased commit and the rebase never refuses on them.""","""# session's id, its session's wait for the machine, 359, and what it used, 360): staged by
    # `--continue`, so they go into the rebased commit and the rebase never refuses on them.""")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_machine.py -k "use_row or use_rows or measured or accounting or measuring or own_step or machine_use or what_its_caller" 2>&1 | tail -30
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 9.98s

### Call 33

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_gate_queue.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 35%]
    ........................................................................ [ 71%]
    ..........................................................               [100%]
    202 passed in 71.98s (0:01:11)

### Call 34

Command:
    sed -n 1740,1760p tests/test_modules.py; sed -n 18,30p tests/test_metrics.py; tail -5 tests/test_metrics.py
Exit: 0
Output:
            [path] = common.glob(factory.HOLD_GLOB)
            hold = records.read_hold(path.read_text(encoding="utf-8"))

    ROOT = Path(__file__).resolve().parents[1]
    _spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    metrics = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(metrics)

    BRANCH = "012-reopen-drafts"
    OTHER = "013-draft-titles"
    SENTINEL = "words only the person typed"
    T0 = datetime(2026, 10, 1, 9, 0, tzinfo=UTC)
    CFG = {"idle_minutes": 30, "stop_allowance": 1}


        assert new["pool"] == [(at, at + timedelta(seconds=60))]
        assert new["memory"] == [(at + timedelta(seconds=60), at + timedelta(seconds=90))]
        timed = {"pool": new["pool"], "memory": new["memory"]}
        split = metrics.idle_split(at, ready, [], timed, new["gate"], new["slot"])
        assert (split["pool"], split["memory"], split["slot"]) == (60, 30, 0), split

### Call 35

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
                   "TICKET_CAUSES"}  # fmt: skip'''
    assert old in s
    s=s.replace(old,'''    machine = {"HOLD_NAME", "HOLD_LOCK", "HOLD_GLOB", "MACHINE_READING", "MACHINE_WAITS",
                   "MACHINE_USE", "TICKET_CAUSES"}  # fmt: skip''')
    open(p,'w').write(s)
    EOF
    cat >> tests/test_metrics.py <<'EOF'


    # ---------------------------------------------------------------- 360: what each step used

    _records_spec = importlib.util.spec_from_file_location(
        "factory_records_use", ROOT / "scripts" / "factory_records.py"
    )
    records = importlib.util.module_from_spec(_records_spec)
    _records_spec.loader.exec_module(records)


    def _use(step: str, since: str, until: str, **fields) -> str:
        return json.dumps({"step": step, "kind": fields.pop("kind", step), "level": "normal",
                           "since": f"2026-12-13T{since}Z", "until": f"2026-12-13T{until}Z",
                           **fields})  # fmt: skip


    @pytest.mark.portable
    def test_machine_use_reads_every_row_shape() -> None:
        """360 R9: `machine_use()` keeps good rows in order, reads a missing peak, share, weight or
        nested as None, passes over a row without both times, with them out of order, or with a
        negative or no-number `wall` or `cpu`, and never raises."""
        text = "\n".join([
            _use("gate", "10:00:00", "10:01:40", wall=100, cpu=640.5, peak_kb=204800, share=12,
                 weight=4, nested=0, pool=6),
            _use("agent", "11:00:00", "11:10:00", wall=600.0, cpu=90),
            json.dumps({"step": "gate", "since": "2026-12-13T12:00:00Z", "wall": 1, "cpu": 1}),
            _use("gate", "12:00:10", "12:00:00", wall=1, cpu=1),
            _use("gate", "12:00:00", "12:00:10", wall=-1, cpu=1),
            _use("gate", "12:00:00", "12:00:10", wall=10, cpu="lots"),
            _use("gate", "12:00:00", "12:00:10", wall=10, cpu=True),
            _use("gate", "12:00:00", "12:00:10", wall=10),
            json.dumps({"step": 7, "since": "2026-12-13T13:00:00Z", "until": "2026-12-13T13:00:05Z",
                        "wall": 5, "cpu": 2, "peak_kb": "big", "share": -3}),
            "not json", "[1]", "",
        ])  # fmt: skip
        found = records.machine_use(text)
        assert [(r["step"], r["wall"], r["cpu"]) for r in found] == [
            ("gate", 100.0, 640.5), ("agent", 600.0, 90.0), ("unknown", 5.0, 2.0),
        ]
        gate, agent, odd = found
        assert (gate["peak_kb"], gate["share"], gate["weight"], gate["nested"], gate["pool"]) == (
            204800, 12, 4, 0, 6
        )  # fmt: skip
        assert (agent["peak_kb"], agent["share"], agent["weight"], agent["nested"]) == (None,) * 4
        assert (odd["peak_kb"], odd["share"], odd["kind"]) == (None, None, None)
        assert gate["since"] < gate["until"] and gate["kind"] == "gate"
        for bad in ("", "{", "\x00", "null"):
            assert records.machine_use(bad) == []


    @pytest.mark.portable
    def test_use_by_step_sums_each_step_apart() -> None:
        """360 R10: each step's runs, wall and cpu summed, share and slots as seconds held, the
        largest known peak; a check nested inside an agent's session is its own step, never added
        into the agent's, and an unknown peak stays None."""
        rows = records.machine_use("\n".join([
            _use("gate", "10:00:00", "10:01:40", wall=100, cpu=600, peak_kb=1000, share=12, weight=4,
                 nested=0),
            _use("gate", "10:10:00", "10:10:50", wall=50, cpu=300, peak_kb=3000, share=12, weight=4,
                 nested=0),
            _use("agent", "11:00:00", "11:10:00", wall=600, cpu=120, share=3, weight=1, nested=0),
            _use("check", "11:02:00", "11:03:00", wall=60, cpu=500, peak_kb=2000, share=9, weight=3,
                 nested=1, kind="gate"),
        ]))  # fmt: skip
        got = records.use_by_step(rows)
        assert got == {
            "gate": {"runs": 2, "wall": 150.0, "cpu": 900.0, "share_s": 1800.0, "slots_s": 600.0,
                     "peak_kb": 3000},
            "agent": {"runs": 1, "wall": 600.0, "cpu": 120.0, "share_s": 1800.0, "slots_s": 600.0,
                      "peak_kb": None},
            "check": {"runs": 1, "wall": 60.0, "cpu": 500.0, "share_s": 540.0, "slots_s": 180.0,
                      "peak_kb": 2000},
        }  # fmt: skip
        assert records.use_by_step([]) == {}
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "machine_use_reads or use_by_step" tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
            ]))  # fmt: skip
    E       AttributeError: module 'factory_records_use' has no attribute 'machine_use'

    tests/test_metrics.py:2557: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_machine_use_reads_every_row_shape - Attrib...
    FAILED tests/test_metrics.py::test_use_by_step_sums_each_step_apart - Attribu...
    2 failed, 367 deselected in 0.42s

### Call 36

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    old='''# (`MACHINE_READING`), and each wait a change's steps made, in its folder (`MACHINE_WAITS`). A
    # park on the machine is a park on `SLOT_BUSY` or `MEMORY_BUSY`.'''
    assert old in s
    s=s.replace(old,'''# (`MACHINE_READING`), and each wait a change's steps made, in its folder (`MACHINE_WAITS`), with
    # what each step used once it held its slots (`MACHINE_USE`, 360). A park on the machine is a park
    # on `SLOT_BUSY` or `MEMORY_BUSY`.''')
    old='''MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    SLOT_BUSY'''
    s=s.replace(old,'''MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    MACHINE_USE = Path("runs") / "machine-use.jsonl"
    SLOT_BUSY''')
    old='''def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:'''
    new='''def _number(value: object) -> float | None:
        """A number of 0 or more, as a float; None for anything else, a bool included."""
        if isinstance(value, bool) or not isinstance(value, int | float) or value < 0:
            return None
        return float(value)


    def _whole_or_none(value: object) -> int | None:
        return value if _whole(value) and value >= 0 else None


    def machine_use(text: str) -> list[dict]:
        """`MACHINE_USE`'s rows, in order (360 R9): each with its `step` (`unknown` when it names
        none), `kind` and `level` (None when not named), `since` and `until` as datetimes, `wall`
        and `cpu` seconds, and `peak_kb`, `share`, `weight`, `nested` and `pool`, each a whole number
        or None when missing or not one. A row without both times, with them out of order, or whose
        `wall` or `cpu` is missing, negative or no number, is passed over. A measure, never a
        verdict: nothing vouches for it. Never raises."""
        out = []
        for row in _json_rows(text):
            since, until = _run_time(row.get("since")), _run_time(row.get("until"))
            wall, cpu = _number(row.get("wall")), _number(row.get("cpu"))
            if not (since and until and since <= until) or wall is None or cpu is None:
                continue
            out.append({
                "step": row["step"] if isinstance(row.get("step"), str) else "unknown",
                "kind": row["kind"] if isinstance(row.get("kind"), str) else None,
                "level": row["level"] if isinstance(row.get("level"), str) else None,
                "since": since, "until": until, "wall": wall, "cpu": cpu,
                **{k: _whole_or_none(row.get(k)) for k in ("peak_kb", "share", "weight", "nested",
                                                           "pool")},
            })  # fmt: skip
        return out


    def use_by_step(rows: list[dict]) -> dict[str, dict]:
        """`machine_use()`' rows summed by step, in the order each step first appears (360 R10), the
        one sum close's `Sdlc-Use` and the retrospective build on: `runs`; `wall` and `cpu`, summed;
        `share_s`, core-seconds given (`share` times `wall`), and `slots_s`, slot-seconds held
        (`weight` times `wall`), each over the rows that name it; and `peak_kb`, the largest known,
        else None. Never adds one step into another: a check inside an agent's session is in both
        rows, and summing them would count its seconds twice."""
        out: dict[str, dict] = {}
        for row in rows:
            s = out.setdefault(row["step"], {"runs": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0,
                                             "slots_s": 0.0, "peak_kb": None})  # fmt: skip
            s["runs"] += 1
            s["wall"] += row["wall"]
            s["cpu"] += row["cpu"]
            s["share_s"] += (row["share"] or 0) * row["wall"]
            s["slots_s"] += (row["weight"] or 0) * row["wall"]
            if row["peak_kb"] is not None:
                s["peak_kb"] = max(s["peak_kb"] or 0, row["peak_kb"])
        return out


    def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "machine_use_reads or use_by_step" 2>&1 | tail -8
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 223 deselected in 0.18s

### Call 37

Command:
    grep -n "def test.*machine.*pin\|def test_.*hold.*pinned\|^def test" tests/test_modules.py | awk -F: '$1>1700 && $1<1740'
Exit: 0
Output:
    1705:def test_the_park_records_names_stay_pinned() -> None:
    1720:def test_the_hold_records_names_stay_pinned() -> None:
    1734:def test_the_machine_records_names_stay_pinned(tmp_path) -> None:

### Call 38

Command:
    uv run --group dev pytest -q -n 0 tests/test_modules.py::test_the_machine_records_names_stay_pinned
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.71s

### Call 39

Command:
    cat >> tests/test_metrics.py <<'EOF'


    @pytest.mark.portable
    def test_use_trailers_round_trip() -> None:
        """360 R11: one `Sdlc-Use` line per step, in the retrospective's step order then any other
        by name, whole numbers only, `peak_mb` from KiB; read back as `use: {step: {field: int}}`;
        the order is a copy of `retro.WAIT_STEPS`, pinned."""
        by_step = {
            "agent": {"runs": 2, "wall": 1200.4, "cpu": 240.6, "share_s": 3601.2, "slots_s": 1200.4,
                      "peak_kb": 512 * 1024 + 300},
            "odd/step": {"runs": 1, "wall": 1.0, "cpu": 0.2, "share_s": 1.0, "slots_s": 1.0,
                         "peak_kb": 2048},
            "gate": {"runs": 1, "wall": 99.5, "cpu": 640.49, "share_s": 1194.0, "slots_s": 398.0,
                     "peak_kb": 300 * 1024},
        }  # fmt: skip
        lines = metrics.use_trailers(by_step)
        assert lines == [
            "Sdlc-Use: gate runs=1 wall=100 cpu=640 share=1194 slots=398 peak_mb=300",
            "Sdlc-Use: agent runs=2 wall=1200 cpu=241 share=3601 slots=1200 peak_mb=512",
            "Sdlc-Use: odd-step runs=1 wall=1 cpu=0 share=1 slots=1 peak_mb=2",
        ], lines
        back = metrics.parse_trailers("\n".join(lines))["use"]
        assert back["gate"] == {"runs": 1, "wall": 100, "cpu": 640, "share": 1194, "slots": 398,
                                "peak_mb": 300}  # fmt: skip
        assert set(back) == {"gate", "agent", "odd-step"}
        assert metrics.use_trailers({}) == []
        sdlc = _sdlc_module("sdlc_use_order")
        assert metrics.USE_STEPS == sdlc.retro.WAIT_STEPS


    @pytest.mark.portable
    def test_use_trailer_leaves_unknown_peak_out() -> None:
        """360 R11: a step with no known peak has no `peak_mb`, never `peak_mb=0`, and reads back
        without it."""
        [line] = metrics.use_trailers({"check": {"runs": 1, "wall": 60.0, "cpu": 500.0,
                                                 "share_s": 540.0, "slots_s": 180.0,
                                                 "peak_kb": None}})  # fmt: skip
        assert line == "Sdlc-Use: check runs=1 wall=60 cpu=500 share=540 slots=180", line
        assert "peak_mb" not in metrics.parse_trailers(line)["use"]["check"]


    def _sdlc_module(name: str):
        spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / "sdlc.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    USE_ROWS = "\n".join([
        _use("gate", "10:00:00", "10:01:40", wall=100, cpu=600, peak_kb=2048, share=12, weight=4,
             nested=0),
        _use("agent", "11:00:00", "11:10:00", wall=600, cpu=120, share=3, weight=1, nested=0),
    ]) + "\n"  # fmt: skip


    def _factory_branch(root: Path, name: str, files: dict) -> None:
        """A repo whose branch `name` holds a change folder with `files`, committed."""

        def git(*args: str) -> None:
            subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c",
                            "user.email=t@example.com", *args], check=True,
                           capture_output=True)  # fmt: skip

        root.mkdir(parents=True, exist_ok=True)
        git("init", "-q", "-b", "main")
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        git("add", "-A")
        git("commit", "-q", "-m", "init")
        git("checkout", "-q", "-b", name)
        folder = root / ".sdlc" / "work" / name
        for rel, text in files.items():
            (folder / rel).parent.mkdir(parents=True, exist_ok=True)
            (folder / rel).write_text(text, encoding="utf-8", newline="\n")
        git("add", "-A")
        git("commit", "-q", "-m", "built")


    INTENT = "---\nid: 008\nslug: reopen-drafts\ntier: 1\nstage: {stage}\ncreated: 2026-12-13\n---\n"


    def test_close_writes_use_lines_or_says_it_failed(tmp_path: Path, monkeypatch) -> None:
        """360 R12: close writes a factory change's `Sdlc-Use` lines from its branch's
        `runs/machine-use.jsonl`; a change with no rows, one built by hand and a dropped one get
        none; a reader that raises drops only these lines, adds ` use=failed` to `Sdlc-Coverage`
        and leaves every other trailer as it was."""
        sdlc = _sdlc_module("sdlc_use_close")
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        name = "008-reopen-drafts"

        def measured(case: str, files: dict) -> list[str]:
            root = tmp_path / case
            _factory_branch(root, name, files)
            cfg = sdlc.load_config(root)[0]
            cfg["metrics"]["transcripts"] = False
            return sdlc.closing.measure_change(root, name, cfg)[1]

        built = {"intent.md": INTENT.format(stage="test"), "decision.md": "DECISION: READY\n"}
        lines = measured("factory", {**built, "runs/machine-use.jsonl": USE_ROWS})
        use = [ln for ln in lines if ln.startswith("Sdlc-Use:")]
        assert use == [
            "Sdlc-Use: gate runs=1 wall=100 cpu=600 share=1200 slots=400 peak_mb=2",
            "Sdlc-Use: agent runs=1 wall=600 cpu=120 share=1800 slots=600",
        ], lines
        assert not [ln for ln in measured("no-rows", built) if ln.startswith("Sdlc-Use:")]
        by_hand = {"intent.md": INTENT.format(stage="test"), "runs/machine-use.jsonl": USE_ROWS}
        assert not [ln for ln in measured("by-hand", by_hand) if ln.startswith("Sdlc-Use:")]
        dropped = {**built, "intent.md": INTENT.format(stage="dropped"),
                   "runs/machine-use.jsonl": USE_ROWS}  # fmt: skip
        assert not [ln for ln in measured("dropped", dropped) if ln.startswith("Sdlc-Use:")]

        def raising(rows):
            raise RuntimeError("a bad sum")

        monkeypatch.setattr(sdlc.factory_records, "use_by_step", raising)
        failed = measured("failed", {**built, "runs/machine-use.jsonl": USE_ROWS})
        assert not [ln for ln in failed if ln.startswith("Sdlc-Use:")]
        [coverage] = [ln for ln in failed if ln.startswith("Sdlc-Coverage:")]
        assert coverage.endswith(" use=failed"), coverage
        [before] = [ln for ln in lines if ln.startswith("Sdlc-Coverage:")]
        assert coverage == before + " use=failed"
        rest = [ln for ln in lines if not ln.startswith(("Sdlc-Use:", "Sdlc-Coverage:", "Sdlc-Lead:"))]
        assert [ln for ln in failed if not ln.startswith(("Sdlc-Coverage:", "Sdlc-Lead:"))] == rest
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "use_trailer or close_writes_use" 2>&1 | tail -8
Exit: 0
Output:
    E         Use -v to get more diff

    tests/test_metrics.py:2675: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_use_trailers_round_trip - AttributeError: ...
    FAILED tests/test_metrics.py::test_use_trailer_leaves_unknown_peak_out - Attr...
    FAILED tests/test_metrics.py::test_close_writes_use_lines_or_says_it_failed
    3 failed, 225 deselected in 0.52s

### Call 40

Command:
    python3 - <<'EOF'
    p='scripts/metrics.py'
    s=open(p).read()
    old='''Where a change's finding came from goes on a line of its own,'''
    new='''What each kind of heavy factory step used of the machine, on lines of their own (360):

        use_trailers(by_step)                         -> [line]    `Sdlc-Use`, one per step

    `by_step` is `factory_records.use_by_step()` over the change's `runs/machine-use.jsonl`, the
    rows `factory.py` writes as each step that held slots ends: its children's CPU and peak memory
    from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
    wall=<s> cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, whole numbers, one line a step in
    `USE_STEPS` order then any other by name, read back as `use: {step: {field: int}}`: `wall` and
    `cpu` the steps' seconds summed, `share` the core-seconds they were given (`SDLC_CPUS` times
    wall), `slots` the slot-seconds they held, and `peak_mb` the largest single process's peak, left
    out when unknown, never 0. `cpu` is a lower bound: a process orphaned or left in the background
    isn't counted. Steps are never summed into one another (a check inside an agent's session is in
    both). Close writes them on a factory change's `Close` commit, never a dropped one's; a failure
    leaves them out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed
    before use was recorded, or recorded none: unmeasured, never a use of 0.

    Where a change's finding came from goes on a line of its own,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''def trailers(summary: dict) -> list[str]:'''
    new='''# The steps `Sdlc-Use` names first, in this order: a copy of `retro.WAIT_STEPS`, pinned.
    USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")


    def use_trailers(by_step: dict) -> list[str]:
        """`Sdlc-Use` lines from `factory_records.use_by_step()`' sums (360 R11): one a step, in
        `USE_STEPS` order then the rest by name, whole numbers, `peak_mb` only when known."""
        order = [*(s for s in USE_STEPS if s in by_step), *sorted(set(by_step) - set(USE_STEPS))]
        lines = []
        for step in order:
            s = by_step[step]
            fields = {"runs": s["runs"], "wall": round(s["wall"]), "cpu": round(s["cpu"]),
                      "share": round(s["share_s"]), "slots": round(s["slots_s"])}  # fmt: skip
            if s.get("peak_kb") is not None:
                fields["peak_mb"] = s["peak_kb"] // 1024
            lines.append(f"Sdlc-Use: {_word(step)} {_pairs(fields)}")
        return lines


    def trailers(summary: dict) -> list[str]:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        elif key == "aftergate" and name:'''
    new='''        elif key == "use" and name:
                out.setdefault("use", {})[name] = fields
            elif key == "aftergate" and name:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "^    use_trailers\|^    spec_line\|^    runtime_trailer" scripts/metrics.py
Exit: 0
Output:
    26:    spec_line(spec, counts, tier)                 -> line | None  `Sdlc-Spec`
    170:    runtime_trailer(events, role_models, plugin)  -> line | None   `Sdlc-Runtime`
    198:    use_trailers(by_step)                         -> [line]    `Sdlc-Use`, one per step

### Call 41

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old='''def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:'''
    new='''def _use_lines(main: Path, branch: str, folder: str, summary: dict) -> list[str]:
        """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
        step (`factory_records.use_by_step()`, `metrics.use_trailers()`): none with no rows. A
        failure drops only these lines, and `Sdlc-Coverage` gains ` use=failed`."""
        records = sdlc.factory_records
        try:
            rel = f"{folder}/{records.MACHINE_USE.as_posix()}"
            rows = records.machine_use(sdlc._git(main, "show", f"{branch}:{rel}") or "")
            return sdlc.metrics.use_trailers(records.use_by_step(rows))
        except Exception:
            summary["coverage"] += " use=failed"
            return []


    def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        spec = _spec_trailer(main, branch, folder, text, tier, summary)
            tail = [line for line in (lead, ran, spec) if line]'''
    new='''        spec = _spec_trailer(main, branch, folder, text, tier, summary)
            tail = [line for line in (lead, ran, spec) if line]
            # What each heavy step used of the machine, for a factory change that landed (360).
            if way == "factory" and sdlc.frontmatter_list(text, "stage") != ["dropped"]:
                tail += _use_lines(main, branch, folder, summary)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "use_trailer or close_writes_use" 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 225 deselected in 1.02s

### Call 42

Command:
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "close_writes_use" -o addopts="" -s 2>&1 | tail -3; grep -n "def history_summary" -A30 scripts/metrics.py | grep -n "elapsed\|minutes" 
Exit: 0
Output:
    .
    1 passed, 227 deselected in 0.93s
    1:1463:def history_summary(elapsed_seconds: float, way: str, tier: int, cfg: dict, reason: str) -> dict:
    2:1464-    """What history alone gives when the transcripts can't be read: elapsed time, the way of
    6:1468-        "elapsed": elapsed_seconds,

### Call 43

Command:
    python3 - <<'EOF'
    p='tests/test_metrics.py'
    s=open(p).read()
    old='''    sdlc = _sdlc_module("sdlc_use_close")
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        name = "008-reopen-drafts"
    '''
    new='''    sdlc = _sdlc_module("sdlc_use_close")
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        name = "008-reopen-drafts"
    '''
    assert old in s
    s=s.replace(old,new)
    old='''INTENT = "---\\nid: 008'''
    new='''class _Frozen(datetime):
        """`datetime` with a fixed `now()`, so two closes measure the same elapsed time."""

        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 14, 9, 30, tzinfo=tz)


    INTENT = "---\\nid: 008'''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    rest = [ln for ln in lines if not ln.startswith(("Sdlc-Use:", "Sdlc-Coverage:", "Sdlc-Lead:"))]
        assert [ln for ln in failed if not ln.startswith(("Sdlc-Coverage:", "Sdlc-Lead:"))] == rest''','''    rest = [ln for ln in lines if not ln.startswith(("Sdlc-Use:", "Sdlc-Coverage:"))]
        assert [ln for ln in failed if not ln.startswith("Sdlc-Coverage:")] == rest''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py -k "close_writes_use" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 227 deselected in 1.11s

### Call 44

Command:
    grep -n "^def _pipeline\b\|^def _pipeline(\|^def _factory(\|^def _wait_row\|metrics=True\|--metrics\|_pipeline_speed_text" tests/test_retro.py | head; grep -n "def _pipeline_speed_text" -A12 scripts/retro.py | head -20; grep -n "def test_no_machine_wait_reads_as_none" tests/test_retro.py
Exit: 0
Output:
    2863:    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    4019:def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    4511:    assert sdlc.retro.cmd_retro(root, metrics=True) == 0
    4803:    each change's own rows only with `--metrics`; and retro writes nothing."""
    5075:    """174 R7: `cost.changes` is each change's own figures, printed only with `--metrics`."""
    5081:    sdlc.retro.cmd_retro(root, metrics=True)
    2481:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    2482-    """Speed's pipeline part: the gates' seconds and slot waits (the round checks' apart, 321),
    2483-    this window's and the last's, and the landing's gates, ejections, bisections, base moves,
    2484-    accept stops and conflicts, each with its `n`; with no factory change, a sentence saying so
    2485-    (`_no_factory_text()`)."""
    2486-    if pipeline is None:
    2487-        return ""
    2488-    if not pipeline["factory"]:
    2489-        return _no_factory_text(window).strip()
    2490-    lines = []
    2491-    for side, gates in (("this window", pipeline["gates"]["window"]),
    2492-                        ("the last", pipeline["gates"]["previous"])):  # fmt: skip
    2493-        if gates is None:
    6897:def test_no_machine_wait_reads_as_none(tmp_path: Path) -> None:

### Call 45

Command:
    sed -n 6830,6862p tests/test_retro.py; grep -n "how the changes list is\|\"changes\"\].*metrics\|def _lean\|_lean(" scripts/retro.py | head
Exit: 0
Output:
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        assert "the machine's slots 30% (of 1), memory 20% (of 1)" in text, text


    def _wait_row(step: str, since: str, until: str, pool: float, memory: float, **kw) -> str:
        return (
            json.dumps(
                {
                    "step": step,
                    "kind": kw.get("kind", "gate"),
                    "since": since,
                    "until": until,
                    "pool": pool,
                    "memory": memory,
                    "took": True,
                }
            )
    5534:def _lean_out(out: dict, metrics: bool) -> dict:
    5537:        sdlc._lean(out["changes"], metrics),
    5538:        sdlc._lean(out["dropped"], metrics),

### Call 46

Command:
    sed -n 5530,5560p scripts/retro.py; grep -n "def _pipeline(root" -A5 tests/test_retro.py; grep -n "def _share\b\|def _share(" -A6 scripts/retro.py
Exit: 0
Output:
        with every host command list emptied, so none runs and no output of one is in a bundle.
        Read-only."""
        quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
        out = _lean_out(retro(home, quiet, today), metrics=False)
        out = json.loads(json.dumps(out, default=str))  # what an agent is shown, as `retro` prints it
        questions, problems = insight_questions(home, cfg)
        return {
    5329:def _pipeline(root: Path) -> dict:
    5330-    return _retro(root)["pipeline"]
    5331-
    5332-
    5333-def _nulls_and_ns(value, path=()) -> list[tuple]:
    5334-    """Every `(path, key, value)` under `value` whose key is `n` or a rate, share, median, p85 or
    945:def _share(part: int, n: int) -> float | None:
    946-    """`part / n` to two places, or None when there is nothing to divide by."""
    947-    return round(part / n, 2) if n else None
    948-
    949-
    950-def _cost_why(c: dict, waste: bool = False) -> str:
    951-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by

### Call 47

Command:
    sed -n 5333,5380p tests/test_retro.py; grep -n "_nulls_and_ns(" tests/test_retro.py
Exit: 0
Output:
        """175 R2: the round and landing gates' seconds and slot waits, median and nearest-rank 85th
        percentile, this window and the one before; an attempt without `Waited:` counts in
        `seconds.n` and not `wait.n`; the hand gate's record is in neither."""
        root = _repo(tmp_path)
        _factory(root, "001-old-run", {"decision.md": READY,
                 "build/round-1.gate.md": _gate_file(("PASS", 5.0, 0.0))})  # fmt: skip
        _retrospective(root, "2026-10-05", "# Direction\n")
        _factory(root, "002-reopen-drafts", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("FAIL", 10.0, 1.0), ("PASS", 20.0, 2.0)),
            "build/land-1.gate.md": _gate_file(("PASS", 50.0, 5.0)),
            "build/gate.md": _gate_file(("PASS", 999.0, 999.0)),
        }, closed="2026-10-06")  # fmt: skip
        _factory(root, "003-draft-titles", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("PASS", 30.0, 3.0)),
            "build/round-2.gate.md": _gate_file(("PASS", 40.0, None)),
    5333:def _nulls_and_ns(value, path=()) -> list[tuple]:
    5341:            found += _nulls_and_ns(v, (*path, k))
    5357:    found = _nulls_and_ns(out)

### Call 48

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    anchor='''def test_no_machine_wait_reads_as_none(tmp_path: Path) -> None:'''
    new='''def _use_row(step: str, at: str, wall: float, cpu: float, share: int, weight: int,
                 peak_kb: int | None = None) -> str:
        return json.dumps({"step": step, "kind": "gate", "level": "normal",
                           "since": f"2026-10-01T{at}Z", "until": f"2026-10-01T{at}Z", "wall": wall,
                           "cpu": cpu, "peak_kb": peak_kb, "share": share, "weight": weight,
                           "nested": 0, "pool": 8}) + "\\n"  # fmt: skip


    def test_pipeline_use_per_step(tmp_path: Path) -> None:
        """360 R13: the pipeline's `use` reads each factory change's committed use rows, summed by
        step: runs, the cores used (cpu over wall), the share given and the slots held (each over
        wall), cores over share, the largest peak, and the changes of `n`; a change with no rows is
        unmeasured, never a use of 0; each change's own figures are in `changes` alone, which only
        `--metrics` prints; the report gives a line a step."""
        root = _repo(tmp_path)
        rows = (_use_row("gate", "10:00:00", 100, 400, 6, 6, 2048)
                + _use_row("gate", "10:10:00", 100, 800, 6, 6, 4096)
                + _use_row("agent", "11:00:00", 600, 120, 1, 1))  # fmt: skip
        _factory(root, "001-reopen-drafts", {"decision.md": READY,
                                             "runs/machine-use.jsonl": rows})  # fmt: skip
        _factory(root, "002-draft-titles", {
            "decision.md": READY,
            "runs/machine-use.jsonl": _use_row("gate", "12:00:00", 200, 0, 6, 6),
        })  # fmt: skip
        _factory(root, "003-no-rows", {"decision.md": READY})
        _close(root, "004-by-hand")
        use = _pipeline(root)["use"]
        assert use["steps"]["gate"] == {"runs": 3, "cores": 3.0, "share": 6.0, "slots": 6.0,
                                        "ratio": 0.5, "peak_mb": 4, "changes": 2, "n": 3}, use
        assert use["steps"]["agent"] == {"runs": 1, "cores": 0.2, "share": 1.0, "slots": 1.0,
                                         "ratio": 0.2, "peak_mb": None, "changes": 1, "n": 3}, use
        assert list(use["steps"]) == ["gate", "agent"]
        assert (use["changes"], use["n"]) == (2, 3)
        by_change = {c["name"]: c["use"] for c in _pipeline(root)["changes"]}
        assert by_change["003-no-rows"] == {} and by_change["002-draft-titles"]["gate"]["cores"] == 0.0
        text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
        assert "Machine use, by step, over 2 of 3 factory changes" in text, text
        assert "- gate: 3 runs, 3 cores used of 6 given (ratio 0.5), 6 slots held" in text, text
        assert "peak 4 MB" in text and "- agent: 1 runs" in text, text
        out = sdlc.retro._lean_out(_retro(root), metrics=False)
        assert "changes" not in out["pipeline"] and "use" in out["pipeline"]


    def test_use_quotients_are_null_with_nothing_to_divide() -> None:
        """360 R13: with no wall, or no share given, every quotient is null, never 0."""
        found = [{"machine_use": [{"step": "check", "wall": 0.0, "cpu": 0.0, "share": None,
                                   "weight": None, "peak_kb": None}]}]  # fmt: skip
        step = sdlc.retro._machine_use(found)["steps"]["check"]
        assert (step["cores"], step["share"], step["slots"], step["ratio"]) == (None,) * 4, step
        assert sdlc.retro._machine_use([])["steps"] == {}


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    grep -n "^def _retro(" tests/test_retro.py; uv run --group dev pytest -q -n 0 tests/test_retro.py -k "use_per_step or use_quotients" 2>&1 | tail -5
Exit: 0
Output:
    159:def _retro(root: Path) -> dict:
    tests/test_retro.py:6944: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_pipeline_use_per_step - KeyError: 'use'
    FAILED tests/test_retro.py::test_use_quotients_are_null_with_nothing_to_divide
    2 failed, 346 deselected in 3.65s

### Call 49

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    old='''    `STEP`'s `DEPTH:`; and `machine_waits`, its steps' waits for the machine
        (`machine_waits()`, 359 R15).'''
    new='''    `STEP`'s `DEPTH:`; `machine_waits`, its steps' waits for the machine
        (`machine_waits()`, 359 R15); and `machine_use`, what they used once they held their slots
        (`machine_use()`, 360 R13).'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        "machine_waits": machine_waits(show(MACHINE_WAITS.as_posix()) or ""),
        }  # fmt: skip'''
    new='''        "machine_waits": machine_waits(show(MACHINE_WAITS.as_posix()) or ""),
            "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
        }  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='scripts/retro.py'
    s=open(p).read()
    old='''def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:'''
    new='''def _ratio(part: float, whole: float) -> float | None:
        """`part / whole` to two places, or None when there is nothing to divide by."""
        return round(part / whole, 2) if whole else None


    def _use_figures(sums: dict) -> dict:
        """One step's `use_by_step()` sums as rates over its wall time (360 R13): `cores` used,
        `share` given, `slots` held, `ratio` (cores over share) and the largest `peak_mb`."""
        cores, share = _ratio(sums["cpu"], sums["wall"]), _ratio(sums["share_s"], sums["wall"])
        return {
            "runs": sums["runs"], "cores": cores, "share": share,
            "slots": _ratio(sums["slots_s"], sums["wall"]),
            "ratio": _ratio(cores, share) if cores is not None and share is not None else None,
            "peak_mb": sums["peak_kb"] // 1024 if sums["peak_kb"] is not None else None,
        }  # fmt: skip


    def _machine_use(found: list[dict]) -> dict:
        """What the factory changes' heavy steps used of the machine (360 R13), from the rows each
        committed (`pipeline_counts()`' `machine_use`), summed by `factory_records.use_by_step()`:
        `steps`, per step that ran, `_use_figures()` with `changes`, the changes it ran in, of `n`,
        the factory changes; and `changes`, those with any row. A change with no rows is unmeasured,
        never a use of 0. Steps are never summed into one another, so there is no total."""
        records = sdlc.factory_records
        rows = [r for c in found for r in c["machine_use"]]
        sums = records.use_by_step(rows)
        steps = {}
        for step in [*WAIT_STEPS, *sorted(set(sums) - set(WAIT_STEPS))]:
            if step in sums:
                ran = sum(1 for c in found if any(r["step"] == step for r in c["machine_use"]))
                steps[step] = {**_use_figures(sums[step]), "changes": ran, "n": len(found)}
        return {"steps": steps, "changes": sum(1 for c in found if c["machine_use"]), "n": len(found)}


    def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None) -> dict:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        "machine": machine,
            "red_gate": {'''
    new='''        "machine": machine,
            "use": _machine_use(found),
            "red_gate": {'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''                "machine_wait": round(
                        sum(_wait_seconds(r) for r in c["counts"]["machine_waits"]), 1
                    ),  # fmt: skip
                }'''
    new='''                "machine_wait": round(
                        sum(_wait_seconds(r) for r in c["counts"]["machine_waits"]), 1
                    ),  # fmt: skip
                    "use": {
                        step: _use_figures(sums)
                        for step, sums in sdlc.factory_records.use_by_step(
                            c["counts"]["machine_use"]
                        ).items()
                    },
                }'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''        *_machine_text(pipeline.get("machine")),
        ]'''
    new='''        *_machine_text(pipeline.get("machine")),
            *_use_text(pipeline.get("use")),
        ]'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''def _pipeline_quality_text(pipeline: dict | None) -> str:'''
    new='''def _use_text(use: dict | None) -> list[str]:
        """The pipeline's lines on what each kind of step used of the machine (360 R13): over how
        many changes, then a line a step, the cores it used against the share it was given."""
        if not use or not use["steps"]:
            return []
        lines = [f"- Machine use, by step, over {use['changes']} of {use['n']} factory changes:"]
        for step, f in use["steps"].items():
            peak = f"; peak {f['peak_mb']} MB" if f["peak_mb"] is not None else ""
            lines.append(
                f"  - {step}: {f['runs']} runs, {_num(f['cores'])} cores used of {_num(f['share'])} "
                f"given (ratio {_num(f['ratio'])}), {_num(f['slots'])} slots held{peak}."
            )
        return lines


    def _pipeline_quality_text(pipeline: dict | None) -> str:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "^def _num" -A8 scripts/retro.py; uv run --group dev pytest -q -n 0 tests/test_retro.py -k "use_per_step or use_quotients" 2>&1 | tail -15
Exit: 0
Output:
    2483-    """A figure as the report writes it, `—` for none."""
    2484-    return "—" if value is None else indicators.number(value)
    2485-
    2486-
    2487-def _scorecard_text(
    2488-    card: dict | None, value: dict | None, process: dict, spend: dict | None,
    2489-    metrics: dict | None, cost: dict | None,
    2490-) -> str:  # fmt: skip
    --
    5034:def _numbers(fields: object) -> dict:
    5035-    """A trailer's fields kept to the numbers `HOST_NUMBERS` names."""
    5036-    if not isinstance(fields, dict):
    5037-        return {}
    5038-    return {
    5039-        k: v for k, v in fields.items()
    5040-        if k in HOST_NUMBERS and isinstance(v, int | float) and not isinstance(v, bool)
    5041-    }  # fmt: skip
    5042-
    ..                                                                       [100%]
    2 passed, 346 deselected in 8.63s

### Call 50

Command:
    cat >> tests/test_metrics.py <<'EOF'


    @pytest.mark.portable
    def test_docs_name_the_use_record() -> None:
        """360 R14: REFERENCE.md names `runs/machine-use.jsonl` and `Sdlc-Use`, and the factory's
        README names the record beside the machine's waits."""
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert "runs/machine-use.jsonl" in reference and "Sdlc-Use" in reference
        assert "runs/machine-use.jsonl" in readme
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py::test_docs_name_the_use_record 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_docs_name_the_use_record - AssertionError:...
    1 failed in 0.23s

### Call 51

Command:
    grep -n "Sdlc-Origin\|What the change ran on goes on the line after\|Sdlc-Runtime" docs/REFERENCE.md | head; sed -n 2160,2200p docs/REFERENCE.md
Exit: 0
Output:
    (its top-level `<n>.` items when it has none). `model` is the spec-writer's, from its
    `runs/costs.jsonl` rows (`,`-joined when it ran on several), `unknown` for a run that recorded
    none, and `hand` for a spec written with `/sdlc:spec`. It gets `requirements` and `model` alone,
    the run's own fields when the factory built it, and `drift`, `drift_reqs` and `drift_ids`, built
    by the factory or not, when its intent has a `spec_hash:` line. `/sdlc:spec` runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes,
    which writes `spec.md` into git's object store (`git hash-object -w`) and its blob id onto that line, replacing an earlier
    one, and refuses, writing nothing, on the base branch, for another change, a change that isn't
    Tier 2, one shipped or dropped, and a missing or unfilled `spec.md`. Close drifts the landed spec
    against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
    fields out.
    `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
    added and removed between the approved `runs/spec-draft.md` (a hand spec's `spec_hash:` blob) and
    the landed `spec.md`, and
    `drift_reqs` the requirements added, removed or reworded, named in `drift_ids`. `untestable` is the
    distinct requirements the builder reports marked `UNTESTABLE`; `escalations` the run's
    `DECISION: ESCALATE`s, current and archived, and `escalations_cited` those whose reasons or
    *Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    `D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
    and those whose archived decision cited one. A field that can't be known is left out, never 0.
    Numbers, model words and `R<n>` ids only. When building it fails, the line is left out and

### Call 52

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''and the seconds per factory change, the evidence for sizing `[machine] slots`.

    What the change ran on goes on the line after it,'''
    new='''and the seconds per factory change, the evidence for sizing `[machine] slots`.

    What each kind of heavy step used goes on lines of their own, on a factory change's `Close`
    commit (never a dropped one's or one built by hand): `Sdlc-Use: <step> runs=<n> wall=<s>
    cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, one line a step (`gate`, `build`, `check`,
    `precheck`, `accept`, `agent`, then any other), read from the branch's `runs/machine-use.jsonl`.
    Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
    `precheck`, `accept`, an agent session) adds one row there as it lets its slots go, failed or
    timed out included: its step, kind and level, when it ran, its `wall` seconds, the `cpu` seconds
    (user plus system) of the children that ended during it, from the operating system's own
    accounting (`getrusage(RUSAGE_CHILDREN)`), their `peak_kb` (the largest single process's peak,
    null when the step didn't raise it), its `share` (`SDLC_CPUS`), the `weight` it took, the weight
    its caller already held (`nested`, a check inside an agent's session) and the pool. `cpu` is a
    lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran. A step that never held its slots writes none, and
    where the platform has no such accounting (Windows) none is written. On the line, `wall` and `cpu`
    are the step's seconds summed, `share` the core-seconds it was given, `slots` the slot-seconds it
    held and `peak_mb` the largest peak, left out when unknown, never 0. Steps are never summed into
    one another: a check inside an agent's session is in both. When building them fails, they are
    left out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed before
    use was recorded, or had none: unmeasured, never a use of 0. The retrospective's pipeline reads
    the rows as recorded (`pipeline.use`): per step its runs, the `cores` it used and the `share` it
    was given and `slots` it held (each over its wall time), `ratio` (cores over share), the largest
    `peak_mb`, and the changes it ran in, of `n`, so a host can see which kinds use more or less than
    they hold.

    What the change ran on goes on the line after it,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    `build/land-accept.md` and `conflicts.md`)'''
    new='''`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    `runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''waits for the machine, by step and by cause, from `runs/machine-waits.jsonl` (*Metrics*).'''
    new='''waits for the machine, by step and by cause, from `runs/machine-waits.jsonl`, and `use` what
    each kind of step used against the share it was given, from `runs/machine-use.jsonl` (*Metrics*).'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
      this changes when a step starts: a record that can't be written is left unwritten.'''
    if old not in s:
        old='''  `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
      this changes when a step starts: a record that can't be written is left unwritten.'''
    assert s.count(old)==1, "readme"
    new=old+'''
      Once such a step held its slots, it also adds a row to the change's `runs/machine-use.jsonl`
      as it lets them go, failed or timed out included: what it used, its children's CPU seconds and
      their peak memory over its wall time, from the operating system's own accounting
      (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
      and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
      bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
      the largest single process's, never a sum across workers, and an agent session's row covers the
      commands it ran. Where the platform has no such accounting (Windows) no row is written. Close
      sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py::test_docs_name_the_use_record 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.04s

### Call 53

Command:
    sed -n 344,366p plugins/factory/README.md; uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
      commands it ran. Where the platform has no such accounting (Windows) no row is written. Close
      sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.
      To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
      ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the
      same with `--clear` added to take the mark away:

      ```bash
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:5198:101
         |
    5196 |         row = {
    5197 |             **fields, "since": since, "until": _utc_now(),
    5198 |             "wall": round(time.monotonic() - t0, 3), "cpu": round(max(0.0, after[0] - before[0]), 3),
         |                                                                                                     ^
    5199 |             "peak_kb": after[1] if after[1] > before[1] else None,
    5200 |         }  # fmt: skip
         |

    Found 1 error.

### Call 54

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    6929 +         "slots": 6.0,
    6930 +         "ratio": 0.5,
    6931 +         "peak_mb": 4,
    6932 +         "changes": 2,
    6933 +         "n": 3,
    6934 +     }, use
    6935 +     assert use["steps"]["agent"] == {
    6936 +         "runs": 1,
    6937 +         "cores": 0.2,
    6938 +         "share": 1.0,
    6939 +         "slots": 1.0,
    6940 +         "ratio": 0.2,
    6941 +         "peak_mb": None,
    6942 +         "changes": 1,
    6943 +         "n": 3,
    6944 +     }, use
    6945 |     assert list(use["steps"]) == ["gate", "agent"]
         |

    3 files would be reformatted, 395 files already formatted

### Call 55

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_metrics.py tests/test_retro.py && git status --short
Exit: 0
Output:
    3 files reformatted
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/360-measure-step-cores/
    [This command modified 3 files you've previously read: plugins/factory/scripts/factory.py, tests/test_metrics.py, tests/test_retro.py. Call Read before editing.]

### Call 56

Command:
    git diff --stat && git diff plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
    +            "gate",
    +            level,
    +            step=key if build else "gate",
    +            record=folder,
             ) as (slot, waited):
                 # Another worktree's close may have moved the base while this gate waited (326).
                 _git_forget()
    @@ -8769,11 +8839,11 @@ def deleted_sides(root: Path) -> list[dict]:

     # The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
     # cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    -# session's id, its session's wait for the machine, 359): staged by `--continue`, so they go into
    -# the rebased commit and the rebase never refuses on them.
    +# session's id, its session's wait for the machine, 359, and what it used, 360): staged by
    +# `--continue`, so they go into the rebased commit and the rebase never refuses on them.
     RESOLVE_RECORDS = (
         COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    -    Path("runs") / "resolver.sessions", MACHINE_WAITS,
    +    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE,
     )  # fmt: skip

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 360 > /tmp/check-360.log 2>&1; echo "exit $?"; tail -40 /tmp/check-360.log
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bjyz3w30e). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-360-measure-step-cores/46fc17aa-

### Call 58

Command:
    for i in $(seq 55); do grep -qE "passed|failed|error" /tmp/check-360.log 2>/dev/null && grep -qE "^(=|[0-9]+ (passed|failed))" /tmp/check-360.log && break; sleep 10; done; tail -c 3000 /tmp/check-360.log
Exit: 0
Output:
            )
            picked = set(picked) - {"tests/test_round_tests.py"}
            assert set(rounds.ALWAYS) <= picked and "tests/test_factory_loop.py" in picked
    >       assert len(picked) <= PROSE_CAP, sorted(picked)
    E       AssertionError: ['tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_board_browser.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evidence_record.py', ...]
    E       assert 28 <= 27
    E        +  where 28 = len({'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_board_browser.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evidence_record.py', ...})

    tests/test_round_tests.py:1113: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_the_gate_runs_the_base_branchs_check_and_records_each_attempt
    FAILED tests/test_factory_gate.py::test_a_green_check_writes_nothing_and_never_clears_the_gate
    FAILED tests/test_hand_gate.py::test_check_and_the_hand_gate_stay_full - Asse...
    FAILED tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line
    FAILED tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds
    FAILED tests/test_factory_park.py::test_check_passes_busy_through_and_writes_nothing
    FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    FAILED tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
    9 failed, 5793 passed, 62 skipped in 730.87s (0:12:10)

### Call 59

Command:
    uv run --group dev pytest -q -n 0 -x tests/test_factory_gate.py::test_the_gate_runs_the_base_branchs_check_and_records_each_attempt 2>&1 | grep -E "^E |Error" | head -20; uv run --group dev pytest -q -n 0 tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_hand_gate.py::test_check_and_the_hand_gate_stay_full 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    E           FileExistsError: [Errno 17] File exists: '<tmp>/pytest-of-<user>/pytest-494/test_the_gate_runs_the_base_br0/repo/.sdlc/work/008-reopen-drafts/runs'
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileExistsError
    E       AssertionError: over 100 lines: {'measure_change': 103}
    E       assert not {'measure_change': 103}
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_gate at 0x109758e00>(PosixPath('<tmp>/pytest-of-<user>/pytest-495/test_check_and_the_hand_gate_s0/repo'), '008')
    E        +    where <function cmd_gate at 0x109758e00> = sdlc.cmd_gate

### Call 60

Command:
    grep -n "def test_check_and_the_hand_gate_stay_full" -A40 tests/test_hand_gate.py | head -60
Exit: 0
Output:
    342-@pytest.mark.portable
    343-def test_the_copies_are_the_factorys() -> None:
    344-    """R3: the record's regexes and figures are `factory.py`'s."""
    345-    for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE", "PATH_TOKEN_RE", "SCOPE_RE"):
    346-        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    347-    for name in ("GATE_TAIL", "GATE_TIMEOUT"):
    348-        assert getattr(sdlc, name) == getattr(factory, name), name
    349-    for name in ("CLONE_MARK", "HOME_MARK", "TMP_MARK", "USER_MARK"):
    350-        assert getattr(sdlc.factory_records, name) == getattr(factory, name), name
    351-
    352-
    353-def test_a_main_checkout_through_a_symlink_is_marked(repo, monkeypatch) -> None:
    354-    """305: from a worktree reached through a symlink, the main checkout's path through that
    355-    link is `<path-to-clone>` too, as is its resolved path, in both copies, whether the root is
    356-    the resolved one a real run has (`repo_root()`, from git) or the path through the link; a
    357-    path beside it isn't."""
    358-    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    359-    tree = repo / ".claude" / "worktrees" / "009-elsewhere"
    360-    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    361-    link = repo.parent / "link"

### Call 61

Command:
    uv run --group dev pytest -q -n 0 tests/test_hand_gate.py::test_check_and_the_hand_gate_stay_full 2>&1 | grep -iE "refus|captured|stdout|\{" | head -20
Exit: 0
Output:
                f"round_check = {json.dumps(f'touch {fast.as_posix()}')}\n",
    ----------------------------- Captured stdout call -----------------------------
    {
      "refusals": [

### Call 62

Command:
    grep -n "def cmd_gate" -A60 scripts/sdlc.py | grep -n "refus\|return 1\|changed\|Verdict\|FAIL" | head -30
Exit: 0
Output:
    7:4082-    runs a command, as `accept` does. A factory run is refused while it builds (`factory.py gate`
    12:4087-    if refusal := trunk_refusal(home, trunk):
    13:4088-        return _refused(refusal)
    16:4091-        return _refused(f"the base branch's {HOST_DIR}/config.toml doesn't parse")
    19:4094-        return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
    22:4097-        return 1
    24:4099-        return _refused(f"{folder.name} is a factory run: its gate is `factory.py gate`")
    28:4103-        return _refused(
    35:4110-        return _refused(

### Call 63

Command:
    sed -n 4076,4120p scripts/sdlc.py; grep -n "def _factory_run\b\|def is_factory_run\|def factory_run" -A15 scripts/sdlc.py | head -30
Exit: 0
Output:
        branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD")
        if branch != folder.name:
            return _refused(
                f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "
                "must judge the change's own branch"
            )
        # Never appended to a record no script wrote (199): its forged attempts would be vouched too.
        path = folder / factory_records.HAND_GATE
        if path.is_file() and not _hand_vouched(checkout, folder, path):
            return _refused(
                f"{factory_records.HAND_GATE.as_posix()} isn't a record the script wrote: remove it, "
                "then run this again; nothing was run"
            )
        # With the factory, the hand gate takes a gate's weight in its pool (355 R14); without it,
        # none, and every core, as before 113.
        machine = _machine_at(home, trunk) if factory_enabled(home)[0] else None
        if machine:
            slot = _hand_slot(home, machine, folder.name, SLOT_WAIT)
            cpus = machine_share(machine["gate_weight"], machine["slots"])
        else:

### Call 64

Command:
    grep -n '"runs")\.is_dir\|"runs")\.exists\|/ "runs"\b' scripts/*.py plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    scripts/board.py:446:        "mode": "factory" if (folder / "runs").is_dir() else "manual",
    scripts/sdlc.py:4098:    if (folder / "runs").is_dir() and _stage(folder) != "test":
    scripts/sdlc.py:12545:        hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
    scripts/sdlc.py:12549:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    scripts/sdlc.py:12555:            "mode": "factory" if (folder / "runs").is_dir() else "manual",

### Call 65

Command:
    grep -n "def test_a_green_check_writes_nothing_and_never_clears_the_gate" -A30 tests/test_factory_gate.py; grep -n "def test_check_passes_busy_through_and_writes_nothing" -A30 tests/test_factory_park.py
Exit: 0
Output:
    435-    assert sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")) == before
    436-    plain = _busy_change(tmp_path / "plain", park="")
    437-    capfd.readouterr()
    438-    assert factory.cmd_check(plain, "008") == 75
    439-    seen = capfd.readouterr()
    440-    assert "SDLC-BUSY-RESOURCE" in seen.out and "busy:" not in seen.err
    441-
    442-
    443-# ---------------------------------------------------------------- park --wait, --clear, start
    444-
    445-
    446-class Clock:
    447-    """A stand-in clock that moves only when `park --wait` pauses."""
    448-
    449-    def __init__(self, when: datetime) -> None:
    450-        self.when, self.pauses = when, []
    451-
    452-    def __call__(self) -> datetime:
    453-        return self.when
    454-

### Call 66

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    root, _, _ = _step_change(tmp_path, monkeypatch, kind)
        _gate_config(root, BURN, f"build = {json.dumps(BURN)}\\n")'''
    new='''    root, _, _ = _step_change(tmp_path, monkeypatch, kind)
        (root / ".sdlc" / "work" / NAME / "runs").mkdir(exist_ok=True)  # a factory run's
        _gate_config(root, BURN, f"build = {json.dumps(BURN)}\\n")'''
    assert old in s; s=s.replace(old,new)
    old='''    root = _repo(tmp_path)
        record = tmp_path / "change"
        monkeypatch.setattr(sys, "platform", platform)'''
    new='''    root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        monkeypatch.setattr(sys, "platform", platform)'''
    assert old in s; s=s.replace(old,new)
    old='''    monkeypatch.setitem(sys.modules, "resource", None)
        assert factory._children_usage() is None
        record = tmp_path / "change"
        ran = []'''
    new='''    record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        with factory.machine_slots(tmp_path, factory.machine_of(4), "008-x", "agent", record=record):
            pass
        assert (record / factory.MACHINE_USE).is_file(), "with the accounting, a row"
        (record / factory.MACHINE_USE).unlink()
        monkeypatch.setitem(sys.modules, "resource", None)
        assert factory._children_usage() is None
        ran = []'''
    assert old in s; s=s.replace(old,new)
    old='''    assert ran and not (record / factory.MACHINE_USE).exists()
        text = (ROOT / "plugins" / "factory" / "scripts" / "factory.py").read_text(encoding="utf-8")
        assert "\\nimport resource" not in text and "\\nfrom resource" not in text
    '''
    new='''    assert ran and not (record / factory.MACHINE_USE).exists()


    def test_a_use_row_never_makes_a_runs_folder(tmp_path, capfd, monkeypatch) -> None:
        """360 R1, D1: core reads a change's `runs/` as the mark of a factory run, so a `check` on a
        change with none (one built by hand) writes no row and leaves its folder as it was."""
        root = _burning_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        (folder / "runs").rmdir()
        before = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*"))
        assert STEPS["check"](root) == 0
        capfd.readouterr()
        assert sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")) == before
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "_step_change(tmp_path, monkeypatch, kind)$" tests/test_machine.py | head -3
Exit: 0
Output:
    902:    root, told, seen = _step_change(tmp_path, monkeypatch, kind)
    923:    root, told, seen = _step_change(tmp_path, monkeypatch, kind)
    1119:    root, _, _ = _step_change(tmp_path, monkeypatch, kind)

### Call 67

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    root, _, _ = _step_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
        assert len(_rows(folder)) == 1 and not (folder / factory.MACHINE_USE).exists()'''
    new='''    root = _burning_change(tmp_path, monkeypatch, "check")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        with ExitStack() as stack:
            _hold_all(stack, root, 6)
            assert STEPS["check"](root) == 1
        assert len(_rows(folder)) == 1 and not (folder / factory.MACHINE_USE).exists()'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='scripts/closing.py'
    s=open(p).read()
    old='''def _use_lines(main: Path, branch: str, folder: str, summary: dict) -> list[str]:
        """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
        step (`factory_records.use_by_step()`, `metrics.use_trailers()`): none with no rows. A
        failure drops only these lines, and `Sdlc-Coverage` gains ` use=failed`."""
        records = sdlc.factory_records
        try:'''
    new='''def _use_lines(
        main: Path, branch: str, folder: str, text: str, factory: bool, summary: dict
    ) -> list[str]:
        """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
        step (`factory_records.use_by_step()`, `metrics.use_trailers()`): none with no rows, for a
        change built by hand (not `factory`) or for a dropped one (its intent's `text`). A failure
        drops only these lines, and `Sdlc-Coverage` gains ` use=failed`."""
        if not factory or sdlc.frontmatter_list(text, "stage") == ["dropped"]:
            return []
        records = sdlc.factory_records
        try:'''
    assert old in s; s=s.replace(old,new)
    old='''        tail = [line for line in (lead, ran, spec) if line]
            # What each heavy step used of the machine, for a factory change that landed (360).
            if way == "factory" and sdlc.frontmatter_list(text, "stage") != ["dropped"]:
                tail += _use_lines(main, branch, folder, summary)'''
    new='''        use = _use_lines(main, branch, folder, text, way == "factory", summary)
            tail = [line for line in (lead, ran, spec) if line] + use'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "Sdlc-Spec\b" docs/FEATURES.md | head -3
Exit: 0
Output:
    191:- **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metric

### Call 68

Command:
    sed -n 180,200p docs/FEATURES.md
Exit: 0
Output:
    - **`Sdlc-Role`**: each agent role's runs, time, tokens, model and behaviour counts. Specified: `scripts/metrics.py`. Depends on: `factory`.
    - **`Sdlc-Calls`**: each role's tool calls by name. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Role`.
    - **`Sdlc-Prompt`**: each tool prompt the person answered. Specified: `scripts/metrics.py`. Depends on: `stop`.
    - **`Sdlc-Tool`**: each tool call by name, a plugin script's by its command, and its errors. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Skill`**: each plugin skill the change's sessions ran, and how many times. Specified: `scripts/metrics.py`. Depends on: `/sdlc:intent`.
    - **`Sdlc-Extra`**: the extra stops per stage, by why each happened. Specified: `scripts/metrics.py`. Depends on: `stop`.
    - **`Sdlc-AfterGate`**: the stops typed after a skill's WAIT was answered, its approval given, by skill; the key keeps its name. Specified: `scripts/metrics.py`. Depends on: `WAIT`, `approval`.
    - **`Sdlc-Blocked`**: the time spent waiting on a change this one depends on. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metrics.py
    - **`Sdlc-Rework`**: rework within the change: stages re-entered, revises, failed checks, a factory run's rounds and decisions. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    - **`Sdlc-Review`**: what each review round found and how it was dealt with. Specified: `scripts/metrics.py`. Depends on: `finding`.
    - **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    - **`Sdlc-Spike`**: a spike's time, kept apart from rework. Specified: `scripts/metrics.py`. Depends on: `stage: spike`.
    - **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    - **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
    - **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified: `plugins/factory/RE
    - **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.
    - **`Sdlc-Origin`**: where the change's finding came from, `host` or `self`, from its intent's `origin:`; none when it named none. Specified: `scripts/closing.py`. Depends on: `origin:`.

### Call 69

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/closing.py tests/test_machine.py && uv run --group dev pytest -q -n 1 tests/test_factory_gate.py::test_the_gate_runs_the_base_branchs_check_and_records_each_attempt tests/test_factory_gate.py::test_a_green_check_writes_nothing_and_never_clears_the_gate tests/test_hand_gate.py::test_check_and_the_hand_gate_stay_full tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds tests/test_factory_park.py::test_check_passes_busy_through_and_writes_nothing tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_feature_map.py tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 1
Output:
            functions = _functions(_tree(CLOSING_PY))
            close = functions["cmd_close"]
            nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
            assert not nested, f"cmd_close defines {nested}: make each a top-level step"
            body = close.body[1:] if ast.get_docstring(close) else close.body
            lines = body[-1].end_lineno - body[0].lineno + 1
            assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
            long = {
                name: node.end_lineno - node.lineno + 1
                for name, node in functions.items()
                if node.end_lineno - node.lineno + 1 > 100
            }
    >       assert not long, f"over 100 lines: {long}"
    E       AssertionError: over 100 lines: {'measure_change': 101}
    E       assert not {'measure_change': 101}

    tests/test_modules.py:534: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
    1 failed, 17 passed in 12.53s

### Call 70

Command:
    git diff scripts/closing.py | tail -20
Exit: 0
Output:
    +        rows = records.machine_use(sdlc._git(main, "show", f"{branch}:{rel}") or "")
    +        return sdlc.metrics.use_trailers(records.use_by_step(rows))
    +    except Exception:
    +        summary["coverage"] += " use=failed"
    +        return []
    +
    +
     def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
         """What a change cost, as a summary and its `Sdlc-*` trailer lines: from this repo's
         transcripts when `metrics.transcripts` allows and they hold the change, else what history
    @@ -585,7 +604,8 @@ def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]
                 summary["coverage"] += " runtime=failed"
                 ran = None
             spec = _spec_trailer(main, branch, folder, text, tier, summary)
    -        tail = [line for line in (lead, ran, spec) if line]
    +        use = _use_lines(main, branch, folder, text, way == "factory", summary)
    +        tail = [line for line in (lead, ran, spec) if line] + use
             return summary, sdlc.metrics.trailers(summary) + extra + tail

         def from_history(reason: str) -> tuple[dict, list[str]]:

### Call 71

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old_start=s.index("def _use_lines(")
    old_end=s.index("    records = sdlc.factory_records\n    try:\n        rel = f\"{folder}/{records.MACHINE_USE")
    new='''def _use_lines(main: Path, branch: str, folder: str, way: str, summary: dict) -> list[str]:
        """A factory change's `Sdlc-Use` lines (360 R12), from its branch's `MACHINE_USE` summed by
        step (`factory_records.use_by_step()`, `metrics.use_trailers()`): none with no rows, for a
        change built by hand (`way` not `factory`) or for a dropped one. A failure drops only these
        lines, and `Sdlc-Coverage` gains ` use=failed`."""
        intent = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
        if way != "factory" or sdlc.frontmatter_list(intent, "stage") == ["dropped"]:
            return []
    '''
    s=s[:old_start]+new+s[old_end:]
    old='''        use = _use_lines(main, branch, folder, text, way == "factory", summary)
            tail = [line for line in (lead, ran, spec) if line] + use'''
    new='''        tail = [x for x in (lead, ran, spec) if x] + _use_lines(main, branch, folder, way, summary)'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/closing.py && uv run --group dev ruff format --check scripts/closing.py && uv run --group dev pytest -q -n 0 tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_metrics.py::test_close_writes_use_lines_or_says_it_failed
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    ..                                                                       [100%]
    2 passed in 0.97s
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 72

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_feature_map.py tests/test_round_tests.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 43%]
    ........................................................................ [ 49%]
    ........................................................................ [ 55%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 73%]
    ........................................................................ [ 79%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ....................                                                     [100%]
    1172 passed in 520.65s (0:08:40)

### Call 73

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  commands it ran. Where the platform has no such accounting (Windows) no row is written. Close'''
    new='''  commands it ran. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder (a `check` on a change built by hand leaves it as it was). Close'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''covers the session and the commands it ran. A step that never held its slots writes none, and
    where the platform has no such accounting (Windows) none is written.'''
    new='''covers the session and the commands it ran. A step that never held its slots writes none, a
    change with no `runs/` folder (one built by hand) gets none, and where the platform has no such
    accounting (Windows) none is written.'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    p='.sdlc/work/360-measure-step-cores/plan.md'
    s=open(p).read()
    old='''## Tests
    '''
    new='''**Departures, as built.** A use row is appended only into a `runs/` folder the change already
    has, never creating one (D1): core reads `runs/` as the mark of a factory run (the hand gate's
    refusal, the board's and `status`' mode), and 155 R5 and 222 R14 pin that `check` leaves a hand
    change's folder as it was. `closing._use_lines()` reads the intent's stage itself, so
    `measure_change()` stays within `test_close_is_a_sequence_of_named_steps`' 100 lines.
    `docs/FEATURES.md` gains `Sdlc-Use`, which `test_every_fixed_term_has_an_entry` requires.

    ## Tests
    '''
    assert old in s; s=s.replace(old,new)
    old='''- R7: `test_a_landing_build_is_its_own_step`.'''
    new='''- R1, D1: `test_a_check_inside_an_agent_names_what_its_caller_held` (`nested`), and
      `test_a_use_row_never_makes_a_runs_folder`.
    - R7: `test_a_landing_build_is_its_own_step`.'''
    assert old in s; s=s.replace(old,new)
    old='''- R13: `tests/test_retro.py::test_pipeline_use_per_step`.'''
    new='''- R13: `tests/test_retro.py::test_pipeline_use_per_step` and
      `test_use_quotients_are_null_with_nothing_to_divide`.'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    cat > .sdlc/work/360-measure-step-cores/notes.md <<'EOF'
    # Notes

    - [ ] `_append_wait()` (359) still makes a change's `runs/` folder when a `check` on a change
      built by hand waits past the grace, after which the hand gate refuses it as a factory run and
      the board shows it as one. 360's use rows never make the folder (D1); the wait rows could
      follow the same rule.
    - [ ] `factory_records.machine_use()` (a run's use rows, 360) and `sdlc.py`'s `machine_use()`
      (the board's strip, 359) share a name for different things; the spec named the reader, so it
      was kept.
    EOF
    uv run --group dev pytest -q -n 0 tests/test_metrics.py::test_docs_name_the_use_record
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.07s

### Call 74

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    399 files already formatted

### Call 75

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 97%]
    ..........................                                               [100%]
    890 passed in 341.02s (0:05:41)

### Call 76

Command:
    uv run --group dev pytest -q -n 1 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ......................................................................   [100%]
    214 passed in 94.99s (0:01:34)

### Call 77

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py -k "measure or lead or machine or coverage or trailer"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 14.55s

