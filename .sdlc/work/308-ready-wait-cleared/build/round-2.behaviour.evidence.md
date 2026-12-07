# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9b77ab9-a0b8-44c7-94b6-5d5d54315115
Task: review

### Call 1

Command:
    git status --short && git log --oneline -5 && ls -R .sdlc/work/308-ready-wait-cleared && git diff --stat main
Exit: 0
Output:
     scripts/closing.py                    |  44 +++-
     scripts/factory_records.py            |  87 +++++--
     scripts/metrics.py                    |  74 +++++-
     scripts/retro.py                      |  31 ++-
     scripts/sdlc.py                       |  13 +-
     tests/test_archive.py                 |  66 +++++-
     tests/test_autopilot.py               |  51 ++++
     tests/test_factory.py                 | 406 +-------------------------------
     tests/test_factory_depth.py           |  26 +-
     tests/test_factory_loop.py            |  27 +++
     tests/test_factory_seed.py            |   8 +-
     tests/test_function_heat.py           |  11 +-
     tests/test_land.py                    | 239 ++++++++++++++++++-
     tests/test_metrics.py                 |  55 +++++
     tests/test_modules.py                 |  33 +--
     tests/test_retro.py                   |  34 ++-
     tests/test_skills.py                  |   3 +-
     tests/test_train.py                   |  39 +++
     tests/test_windows.py                 |  15 +-
     32 files changed, 1177 insertions(+), 951 deletions(-)

### Call 2

Command:
    git diff HEAD -- plugins/factory/scripts/landing.py scripts/factory_records.py scripts/metrics.py plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md; ls .sdlc/work/308-ready-wait-cleared/checks.md 2>/dev/null
Exit: 1
Output:
    +    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    +    (folder / factory.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    +    with (folder / factory.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
    +        f.write(json.dumps(row) + "\n")
    +    return factory.emit({**found, **out, "ran": True, "held": None})
    +
    +
     def _note_says(folder: Path, line_re: re.Pattern) -> bool:
         """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
         path = folder / "findings.md"
    @@ -2178,13 +2248,34 @@ def train_path(root: Path) -> Path | None:
         return where / TRAIN_STATE if where else None


    +def _log_train(root: Path, row: dict) -> None:
    +    """Append `row` to the train log (`factory.TRAIN_LOG`, 308 R4) in the git common dir: a
    +    train's `began`, then its `began` and `ended`. A row it can't write is lost, never a refusal:
    +    the log only measures."""
    +    where = factory._slot_dir(root)
    +    if where i

### Call 3

Command:
    cat /tmp/behaviour308.xwDEJu/e2e.py; cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && git diff HEAD -- scripts/factory_records.py scripts/metrics.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    +
    +
    +def lead_trailer(lead: dict, source: str, split: dict | None = None) -> str:
    +    """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only. With
    +    `ready_split()`'s `split` and a `ready_wait`, its five `wait_<cause>` fields follow
    +    `ready_wait=`, `wait_rest` the minutes the other four leave, so they add up to it."""
         fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
    +    if split is not None and "ready_wait" in fields:
    +        # Rounded cumulatively, each field the minutes its running total adds, so rounding each
    +        # on its own can never make the five overrun `ready_wait`.
    +        waits, total, before = {}, 0.0, 0
    +        for c in READY_CAUSES[:-1]:
    +            total += split.get(c) or 0
    +            waits[f"wait_{c}"] = _minutes(total) - before
    +            before = _minutes(total)
    +        waits["wait_rest"] = max(0, fields["ready_wait"] - before)
    +        keys = list(fields)
    +        at = keys.index("ready_wait") + 1
    +        fields = {k: fields[k] for k in keys[:at]} | waits | {k: fields[k] for k in keys[at:]}
         return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"

### Call 4

Command:
    git diff HEAD -- plugins/factory/README.md plugins/factory/skills/land/SKILL.md tests/test_land.py
Exit: 0
Output:
    +              "held": CHECKS.replace("true", "touch x")}.get(how, CHECKS)  # fmt: skip
    +    tree, folder = _at_build(root, how, checks)
    +    assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
    +    if how == "stale":
    +        (tree / "README.md").write_text("changed since\n", encoding="utf-8")
    +    elif how == "edited":
    +        (folder / "checks.md").write_text(CHECKS.replace("true", "true && true"), "utf-8")
    +    _staged(folder, "test")
    +    pre, _ = factory.landing._preflight(folder, tree)
    +    parts = factory.landing.land_parts(folder, pre, tree)
    +    assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    +    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    +    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    +    assert "its acceptance checks run as shown, and again as stacked" in asked
    +    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]
    +
    +
     def _ledger_rows(tree: Path) -> list[dict]:
         common = Path(_git(tree, "rev-parse", "--path-format=absolute", "--git-common-dir"))
         path = common / factory.RECORDS_LEDGER

### Call 5

Command:
    grep -n -A22 "def accept_verdict" scripts/*.py; grep -n -A22 "def read_gate_attempts\|def gate_attempts" scripts/factory_records.py; grep -n -A4 "def _minutes" scripts/metrics.py; mktemp -d /tmp/behaviour308r2.XXXXXX
Exit: 0
Output:
    1388-        if line.startswith("## Attempt "):
    1389-            attempts.append(
    1390-                {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
    1391-                 "command": None, "tail": []}
    1392-            )  # fmt: skip
    1393-            in_tail = False
    1394-        elif in_tail and line.startswith("    "):
    1395-            attempts[-1]["tail"].append(line[4:])
    1396-        elif attempts and line.startswith("Command: "):
    1397-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    1398-        elif attempts and TAIL_RE.match(line):
    1399-            in_tail = True
    1400-        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
    1401-            attempts[-1]["verdict"] = m.group(1)
    1080:def _minutes(seconds: float) -> int:
    1081-    return int(round(seconds / 60))
    1082-
    1083-
    1084-def _blank_stage() -> dict:
    /tmp/behaviour308r2.nvAfpC

### Call 6

Command:
    cat > /tmp/behaviour308r2.nvAfpC/e2e.py <<'EOF'
    import json, random, subprocess, sys, tempfile
    from datetime import datetime, timedelta, timezone
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    rec_mod = t.sdlc.factory_records
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8")
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-1500:], r.stderr[-1500:]); return {}
    def pick(d, *k): print({x: d.get(x) for x in k})
    def counts(folder):
        show = lambda rel: (folder / rel).read_text() if (folder / rel).is_file() else None
        ls = lambda rel: "\n".join(p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file())
        return rec_mod.pipeline_counts(show, ls)["accepts"]
    for label, cmd in (("pass", "grep -q two README.md"), ("fail", "grep -q absentword README.md"), ("held", "python3 -c pass")):
        print("=====", label)
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        tree, folder = t._at_build(root, label, t.CHECKS.replace("true", cmd))
        pick(cli(tree, "precheck", "001"), "ran", "verdict", "held", "refusals")
        cli(tree, "stage", "001", "test")
        out = cli(root, "land-check")
        for c in out.get("batch", []): pick(c, "change", "checks")
        q = out.get("question") or ""
        i = q.find("its acceptance"); print("question clause:", q[i:i+75])
        print((folder / "build" / "land-accept.md").read_text())
        print("accept_stops after precheck:", counts(folder), "| board verdict:", rec_mod.accept_verdict(folder),
              "| land-step:", (folder / "runs/land-step.md").exists(), "| land-times:", (folder / "runs/land-times.jsonl").exists())
        if label == "held":
            pick(cli(tree, "accept", "001"), "verdict", "refusals")
            print("accept_stops after landing accept:", counts(folder), "| board verdict:", rec_mod.accept_verdict(folder))
        if label == "pass":
            pick(cli(root, "train", "--begin", "001", "--by", "person"), "state", "refusals")
            pick(cli(root, "train", "--stop"), "state", "refusals")
            log = root / ".git" / "sdlc-factory-trains.jsonl"
            print(log.read_text() if log.is_file() else "no train log")
    print("===== rounding")
    m = t.sdlc.metrics if hasattr(t.sdlc, "metrics") else None
    if m is None:
        import importlib.util
        s = importlib.util.spec_from_file_location("metrics", wt / "scripts/metrics.py")
        m = importlib.util.module_from_spec(s); sys.modules["metrics"] = m; s.loader.exec_module(m)
    print(m.lead_trailer({"lead": 120, "ready_wait": 120}, "factory", {"checks": 40, "asked": 40, "train": 40, "slot": 0, "rest": 0}))
    random.seed(1); bad = 0
    for _ in range(100000):
        parts = [random.choice([0, random.uniform(0, 200), 30, 90]) for _ in range(5)]
        line = m.lead_trailer({"lead": sum(parts), "ready_wait": sum(parts)}, "x", dict(zip(m.READY_CAUSES, parts)))
        f = dict(p.split("=") for p in line.split()[1:])
        w = [int(f["wait_" + c]) for c in m.READY_CAUSES]
        bad += sum(w) != int(f["ready_wait"]) or min(w) < 0
    print("splits not adding up to ready_wait:", bad, "of 100000")
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r2.nvAfpC/e2e.py "$PWD" /tmp/behaviour308r2.nvAfpC
Exit: 0
Output:
    --- land-check -> exit 0
    {'change': '001-held', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}]}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacke
    ACCEPT: HELD

    ## Attempt 1

    Held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names
    Build: 145a25c943df02af
    By: precheck

    - held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names

    accept_stops after precheck: 0 | board verdict: None | land-step: False | land-times: False
    --- accept 001 -> exit 0
    {'verdict': 'PASS', 'refusals': None}
    accept_stops after landing accept: 1 | board verdict: PASS
    ===== rounding
    Sdlc-Lead: lead=2 ready_wait=2 wait_checks=1 wait_asked=0 wait_train=1 wait_slot=0 wait_rest=0 source=factory
    splits not adding up to ready_wait: 0 of 100000

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_land.py::test_precheck_holds_every_check_not_just_the_first tests/test_land.py::test_precheck_holds_checks_it_cant_read tests/test_land.py::test_precheck_refuses_outside_stage_build tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 30.42s

### Call 8

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

## Run 2

Session: 895a6aae-ca6f-4500-abac-07f1b9dfeb00
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/308-ready-wait-cleared && git status --short && git log --oneline | head -8 && ls -d /tmp/behaviour308* 2>/dev/null
Exit: 0
Output:
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    /tmp/behaviour308.xwDEJu
    /tmp/behaviour308r2.nvAfpC

### Call 2

Command:
    ls -la /tmp/behaviour308r2.nvAfpC /tmp/behaviour308.xwDEJu
Exit: 0
Output:
    /tmp/behaviour308.xwDEJu:
    total 8
    drwx------@   5 <term>  wheel    160  7 Dec 23:22 .
    drwxrwxrwt  403 root       wheel  12896  8 Dec 00:03 ..
    -rw-r--r--@   1 <term>  wheel   2099  7 Dec 23:21 e2e.py
    drwx------@   3 <term>  wheel     96  7 Dec 23:22 tmp5qcgashb
    drwx------@   3 <term>  wheel     96  7 Dec 23:22 tmpn53s3kxh

    /tmp/behaviour308r2.nvAfpC:
    total 8
    drwx------@   6 <term>  wheel    192  8 Dec 00:01 .
    drwxrwxrwt  403 root       wheel  12896  8 Dec 00:03 ..
    -rw-r--r--@   1 <term>  wheel   3261  8 Dec 00:01 e2e.py
    drwx------@   3 <term>  wheel     96  8 Dec 00:01 tmpfjkxevia
    drwx------@   3 <term>  wheel     96  8 Dec 00:01 tmpp05v4fxa
    drwx------@   3 <term>  wheel     96  8 Dec 00:01 tmpvz07lwvx

### Call 3

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r2.nvAfpC/e2e.py "$PWD" /tmp/behaviour308r2.nvAfpC
Exit: 0
Output:
    --- land-check -> exit 0
    {'change': '001-held', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}]}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacke
    ACCEPT: HELD

    ## Attempt 1

    Held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names
    Build: 145a25c943df02af
    By: precheck

    - held: It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names

    accept_stops after precheck: 0 | board verdict: None | land-step: False | land-times: False
    --- accept 001 -> exit 0
    {'verdict': 'PASS', 'refusals': None}
    accept_stops after landing accept: 1 | board verdict: PASS
    ===== rounding
    Sdlc-Lead: lead=2 ready_wait=2 wait_checks=1 wait_asked=0 wait_train=1 wait_slot=0 wait_rest=0 source=factory
    splits not adding up to ready_wait: 0 of 100000

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_land.py::test_precheck_holds_every_check_not_just_the_first tests/test_land.py::test_precheck_holds_checks_it_cant_read tests/test_land.py::test_precheck_refuses_outside_stage_build tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 8.75s

### Call 5

Command:
    git diff -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown,
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev

     `<moves>` is `config`'s `land.moves`.

    @@ -167,8 +168,9 @@ with `--by person`.
     **First, what the yes approved running**, each command named here and never in a rule this skill
     holds, so the harness asks before each run, for each change in the batch in order:

    -- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    -  recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    +- for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
    +  run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
    +  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
       `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
     - for a change with skills' cases in scope whose `cases` still isn't `noted` (Step 1 runs them;
       this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

