# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 926cad34-9d37-498c-8250-8a3c22bc084d
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; ls .sdlc/work/360-measure-step-cores .sdlc/work/360-measure-step-cores/*/; echo $SDLC_CPUS; git log --oneline -5; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    step.md
    1
    f99ccc67 File 2026-12-13-21
    a7fdbba8 Retire 2026-12-13-14
    b95d83f5 File 2026-12-13-20
    a0401a09 File 2026-12-13-19
    f16c8fd2 Close 359-board-machine-waits
     M docs/FEATURES.md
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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; git diff HEAD -- plugins scripts docs; cat .sdlc/work/360-measure-step-cores/notes.md
Exit: 0
Output:
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -189,6 +189,7 @@ graph LR
     - **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified: `scripts/metrics.py`. Depends on: `change`.
     - **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
     - **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metrics.p
    +- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `factory`.
     - **`Sdlc-Rework`**: rework within the change: stages re-entered, revises, failed checks, a factory run's rounds and decisions. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
     - **`Sdlc-Review`**: what each review round found and how it was dealt with. Specified: `scripts/metrics.py`. Depends on: `finding`.
     - **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 4e070509..55b8bb7f 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1767,7 +1767,7 @@ Its `pipeline` is where the factory's pipeline spends time and takes risks, read
     each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md` and
     `build/land-<n>.gate.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,
     `runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; git diff HEAD -- plugins/factory/scripts scripts/closing.py scripts/factory_records.py
Exit: 0
Output:
    +    (`weight` times `wall`), each over the rows that name it; and `peak_kb`, the largest known,
    +    else None. Never adds one step into another: a check inside an agent's session is in both
    +    rows, and summing them would count its seconds twice."""
    +    out: dict[str, dict] = {}
    +    for row in rows:
    +        s = out.setdefault(row["step"], {"runs": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0,
    +                                         "slots_s": 0.0, "peak_kb": None})  # fmt: skip
    +        s["runs"] += 1
    +        s["wall"] += row["wall"]
    +        s["cpu"] += row["cpu"]
    +        s["share_s"] += (row["share"] or 0) * row["wall"]
    +        s["slots_s"] += (row["weight"] or 0) * row["wall"]
    +        if row["peak_kb"] is not None:
    +            s["peak_kb"] = max(s["peak_kb"] or 0, row["peak_kb"])
    +    return out
    +
    +
     def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:
         """`machine_waits()`' rows as spans by cause, for close's splits: each row's span laid out as
         `pool` first, then `memory`, each its share of the span by its seconds. A row with neither is

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; git diff HEAD -- scripts/metrics.py scripts/retro.py docs plugins/factory/README.md
Exit: 0
Output:
    +def _use_text(use: dict | None) -> list[str]:
    +    """The pipeline's lines on what each kind of step used of the machine (360 R13): over how
    +    many changes, then a line a step, the cores it used against the share it was given."""
    +    if not use or not use["steps"]:
    +        return []
    +    lines = [f"- Machine use, by step, over {use['changes']} of {use['n']} factory changes:"]
    +    for step, f in use["steps"].items():
    +        peak = f"; peak {f['peak_mb']} MB" if f["peak_mb"] is not None else ""
    +        lines.append(
    +            f"  - {step}: {f['runs']} runs, {_num(f['cores'])} cores used of {_num(f['share'])} "
    +            f"given (ratio {_num(f['ratio'])}), {_num(f['slots'])} slots held{peak}."
    +        )
    +    return lines
    +
    +
     def _pipeline_quality_text(pipeline: dict | None) -> str:
         """Quality's pipeline part: the red-gate rate per build, the round check's misses (321), the
         share of runs at full depth, and the landings with paths no review read, each with its `n`;

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; git diff HEAD -- tests; ls .sdlc/work/360-measure-step-cores/checks.md
Exit: 1
Output:
    +    assert "Machine use, by step, over 2 of 3 factory changes" in text, text
    +    assert "- gate: 3 runs, 3 cores used of 6 given (ratio 0.5), 6 slots held" in text, text
    +    assert "peak 4 MB" in text and "- agent: 1 runs" in text, text
    +    out = sdlc.retro._lean_out(_retro(root), metrics=False)
    +    assert "changes" not in out["pipeline"] and "use" in out["pipeline"]
    +
    +
    +def test_use_quotients_are_null_with_nothing_to_divide() -> None:
    +    """360 R13: with no wall, or no share given, every quotient is null, never 0."""
    +    found = [{"machine_use": [{"step": "check", "wall": 0.0, "cpu": 0.0, "share": None,
    +                               "weight": None, "peak_kb": None}]}]  # fmt: skip
    +    step = sdlc.retro._machine_use(found)["steps"]["check"]
    +    assert (step["cores"], step["share"], step["slots"], step["ratio"]) == (None,) * 4, step
    +    assert sdlc.retro._machine_use([])["steps"] == {}
    +
    +
     def test_no_machine_wait_reads_as_none(tmp_path: Path) -> None:
         """359 R15: with no rows, nothing dominates, the seconds are 0 and the steps none; with no
         factory change, the per-change figure is null."""
    ls: .sdlc/work/360-measure-step-cores/checks.md: No such file or directory

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; grep -n "MACHINE_WAITS\|LAND_GATE_RECORDS\|LAND_TIMES\|LAND_TRAIN\b\|def land_records\|_RECORDS = \|def dirty\|status.*porcelain\|--porcelain" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -90; cat round-check.sh; cat .sdlc/work/360-measure-step-cores/build/round-1.files
Exit: 0
Output:
      if [[ -n "$path" ]]; then
        tests+=("$path")
      fi
    done <<< "$picked"
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" "${tests[@]}"

    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    91a3e51d49e2077a812a566528da772790f0b63b167f9aa4c40840a950b000d0  docs/FEATURES.md
    f2082596688da261cc24c2201f769fee0d483f7ddf38a19442df4ce45132e2c0  docs/REFERENCE.md
    73cd3f835dd27a5aa8afd4a4963fb4282d0a3d5067d4dbb5c1cf0328ab67d619  plugins/factory/README.md
    f31118de92a0c51ecec93a25ab9cffad3fb04f5b0e4b69142000e1188e7317d9  plugins/factory/scripts/factory.py
    4ca6d2ab6e766295acabd52b88202249f2b56c9d78360de8bc8dd07c7b0df3a6  scripts/closing.py
    33d23584d85831e1b431374dd30b538078dd4dcfb5053448ee29b07ce7308e97  scripts/factory_records.py
    da5157c1979bf1e36303d8ced75cff40ec462bb33e4478d722c8300f055018c9  scripts/metrics.py
    17ffb3037df9def222d165c01145e425b5cc5991c79d44252f3552c110b94e1f  scripts/retro.py
    dd214bfc2fe08e9003023040fb0afb9b8228ee8b46f44ffcf9e236f521ad267f  tests/test_machine.py
    14522d8f91d17bc30bbd89902a46915609afd103729d1747bb9f7484e558c93b  tests/test_metrics.py
    ebee9d8c8c318fc1f68258e1c7787aa65e6d52427509d2ef2610ce3ba76dc68b  tests/test_modules.py
    c3e51e444ec3ce11a26bb133fe96f8c62208bbce17920f665accccb2d70b18bf  tests/test_retro.py

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores/plugins/factory/scripts; sed -n 1925,2075p landing.py; grep -n "uncommitted(\|dirty_paths\|leftover\|def record_paths\|work_rel\|\"add\"\|'add'\|add\", \"-A\|\"-A\"" landing.py | head -60
Exit: 0
Output:
    2247:        folder = t["tree"] / factory.work_rel(t["tree"]) / name
    2629:    args = ("diff", "--quiet", a, b, "--", ".", f":(exclude){factory.work_rel(root)}")
    2691:    intent = factory._git(tree, "show", f"{head}:{factory.work_rel(tree)}/{name}/intent.md") or ""
    2836:        folder = tree / factory.work_rel(tree) / r["change"]
    2889:        if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:
    2918:        if read_impact(tree / factory.work_rel(tree) / name) != part:
    2985:        folder = tree / factory.work_rel(tree) / name
    3002:            n = factory.land_round(tree / factory.work_rel(tree) / name)
    3009:                _fresh_round(tree / factory.work_rel(tree) / name, mine)
    3033:        folder = tree / factory.work_rel(tree) / name
    3064:        folder = tree / factory.work_rel(tree) / other
    3198:        folder = tree / factory.work_rel(tree) / name
    3226:        folder = tree / factory.work_rel(tree) / name
    3282:    folder = tree / factory.work_rel(tree) / name
    3317:        folder = tree / factory.work_rel(tree) / name
    3577:    return checks_clearance(tree, tree / factory.work_rel(tree) / name, state["changes"][name])
    3610:        folder = tree / factory.work_rel(tree) / stopped["change"]
    3745:    factory._git(root, "add", "--", factory.COUNTER)
    4087:        factory._git(root, "add", "--", f)
    4104:            factory._git(root, "add", "--", (folder / record).relative_to(root).as_posix())

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; grep -n "def cmd_close\|status\b.*porcelain\|uncommitted\|diff-index\|def _dirty" scripts/closing.py | head -30; grep -n "def cmd_close_step\|def cmd_land_close\|def cmd_train\b\|def _run_loop\|def land_close\|--close" plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
    815:                f"{reg} has uncommitted edits close left as they were ({why}); its `Close` "
    971:def cmd_close(root: Path, ident: str | None, check_only: bool = False) -> int:
    1106:    if sdlc._git(tree, "status", "--porcelain") not in ("", None):
    1107:        report["refusals"].append(f"{tree} has uncommitted or untracked files")
    1114:    if sdlc._git(main, "status", "--porcelain", "--untracked-files=no") not in ("", None):
    1115:        report["refusals"].append(f"the main checkout ({main}) has uncommitted changes")
    30:version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,
    2091:def cmd_land_close(root: Path, ident: str) -> int:
    2239:    """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
    2496:# and the changes closed in order (`land --close`, which rebases each onto the base past the
    2500:# a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
    2718:def cmd_train(
    2741:    --commit`), `close` (`land <NNN> --close`), `stop` (`train --stop`, with its `reason`) or
    3385:    "close": (("land", "{change}", "--close"),),
    3562:        cwd = main if template[0] == "train" or "--close" in template else Path(reading["worktree"])
    3587:    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, and
    3648:def _run_loop(main: Path) -> int:
    3699:                if result["argv"][-1] == "--close":
    3701:                if result["argv"][-1] == "--close" and out.get("push_failed"):

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores/plugins/factory/scripts; sed -n 2091,2240p landing.py; sed -n 3540,3720p landing.py
Exit: 0
Output:
                    if result["argv"][-1] == "--close" and out.get("push_failed"):
                        return end({
                            "next": nxt, "change": name, "cause": None,
                            "reason": f"{name} landed, but its push was refused",
                            "way_on": out["push_failed"],
                        })  # fmt: skip
                    # A red gate or a failed check is the next reading's to read (R3); a refusal
                    # still stops the loop.
                    failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                    if failed or out.get("problem") or out.get("refusals"):
                        why = out.get("problem") or "; ".join(out.get("refusals") or [])
                        why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                        if _met_lock(result):
                            return end({
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip
                        return end({

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores/plugins/factory/scripts; grep -n "_amend_record(\|def cmd_accept\|def cmd_land_check\|def cmd_land\b\|def cmd_land(\|clean worktree\|_dirty(" landing.py factory.py | head -60
Exit: 0
Output:
    landing.py:112:    """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
    landing.py:1055:def cmd_land_check(root: Path, idents: list[str]) -> int:
    landing.py:1747:def cmd_land(root: Path, ident: str, by: str) -> int:
    landing.py:1959:def _dirty(root: Path) -> list[str] | None:
    landing.py:2033:def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
    landing.py:2039:    dirty = _dirty(root)
    landing.py:2059:    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    landing.py:2064:    _amend_record(root, folder)
    landing.py:2086:    if why := _amend_record(root, folder):
    landing.py:2169:        if why := _amend_record(root, folder):
    landing.py:2186:        if why := _amend_record(root, folder):
    landing.py:2234:        _amend_record(root, folder)
    landing.py:2292:    changed (`fixed`) into the change's commit through `_amend_record()`, so the new `HEAD` is
    landing.py:2336:        elif why := _amend_record(root, folder, also=fixed) or _say_fixed(
    landing.py:2398:    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.
    landing.py:2704:    _amend_record(tree, folder)  # dirty records into the stacked commit, so the reset is clean
    landing.py:3298:        _amend_record(tree, folder)
    landing.py:3326:            _amend_record(tree, folder)
    landing.py:3934:        if why := _amend_record(root, folder):
    factory.py:8512:def cmd_accept(root: Path, ident: str) -> int:

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; grep -n "def cmd_new\|add_parser(\"new\"\|add_parser(\"ship\"\|add_parser(\"close\"\|add_parser(\"retro\"" -A8 scripts/sdlc.py | grep -n "add_argument" | head -30; grep -n "def cmd_check\b" -A45 plugins/factory/scripts/factory.py | head -70; grep -n "way = \|way ==" scripts/closing.py scripts/metrics.py | head
Exit: 0
Output:
    5782-            held_weight(),
    5783-            step="check",
    5784-            record=folder,
    5785-        ):
    5786-            sys.stdout.flush()
    5787-            try:
    5788-                done = _run_check(root, command, catch, cpus)
    5789-            except subprocess.TimeoutExpired:
    5790-                print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
    5791-                      flush=True)  # fmt: skip
    5792-                return 1
    5793-            except OSError as e:
    5794-                print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
    5795-                return 1
    5796-    except SlotWaitExpired as e:
    5797-        print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
    scripts/closing.py:553:    way = "factory" if decided is not None else "manual"
    scripts/closing.py:592:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)
    scripts/metrics.py:1397:    if way == "manual" and tier == 1 and plan_made:
    scripts/metrics.py:1400:    if way == "factory" and tier == 2 and specced:

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; S=$(mktemp -d /tmp/use360.XXXXXX); echo $S; cat > $S/e2e.sh <<'EOF'
    #!/bin/sh
    # end to end: factory check in a change -> row; sdlc ship/close -> Sdlc-Use; retro -> pipeline.use
    set -u
    W="$1"; R="$2/host"
    mkdir -p "$R/.sdlc"; cd "$R"
    git init -q -b main; git config user.email t@example.com; git config user.name t
    printf '[git]\nbase = "main"\n[commands]\ncheck = "python3 -c \\"sum(i*i for i in range(20000000))\\""\n[metrics]\ntranscripts = false\n' > .sdlc/config.toml
    echo x > a.txt; git add -A; git commit -qm init
    S="uv run --quiet --script $W/scripts/sdlc.py"; F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    $S new reopen-drafts --tier 1 > "$2/new.json"; echo "new=$?"
    T="$R/.claude/worktrees/001-reopen-drafts"; D="$T/.sdlc/work/001-reopen-drafts"
    cd "$T"
    echo "--- check, no runs/"; $F check 001; echo "exit=$?"; ls "$D"
    mkdir -p "$D/runs"; echo "--- check, factory"; $F check 001; echo "exit=$?"
    cat "$D/runs/machine-use.jsonl"
    echo "--- gate"; $F gate 001 > "$2/gate.json"; echo "exit=$?"
    cat "$D/runs/machine-use.jsonl"
    EOF
    sh $S/e2e.sh "$PWD" $S
Exit: 1
Output:
    /tmp/use360.mEtKBp/e2e.sh: line 12: cd: /tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts: No such file or directory
    --- check, no runs/
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    exit=1
    ls: /tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: No such file or directory
    --- check, factory
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    exit=1
    cat: /tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/runs/machine-use.jsonl: No such file or directory
    --- gate
    exit=1
    cat: /tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/runs/machine-use.jsonl: No such file or directory

### Call 13

Command:
    cat /tmp/use360.mEtKBp/new.json; cd /tmp/use360.mEtKBp/host && git worktree list && git branch && ls -R .sdlc
Exit: 0
Output:
      created  /private/tmp/use360.mEtKBp/host/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in /private/tmp/use360.mEtKBp/host/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    /private/tmp/use360.mEtKBp/host  c27124a [main]
    * main
    config.toml
    last-id
    work

    .sdlc/work:
    001-reopen-drafts

    .sdlc/work/001-reopen-drafts:
    intent.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/360-measure-step-cores

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; uv run --quiet --script scripts/sdlc.py new --help
Exit: 0
Output:
    usage: sdlc.py new [-h] [--tier {1,2}] [--title TITLE] [--worktree]
                       [--base BASE]
                       slug

    positional arguments:
      slug           kebab-case name, e.g. reopen-drafts

    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; S=/tmp/use360.mEtKBp; sed -i '' 's/--tier 1 > /--tier 1 --worktree > /; s/^set -u/set -u; rm -rf "$2\/host"/' $S/e2e.sh && sh $S/e2e.sh "$PWD" $S
Exit: 0
Output:
    new=0
    --- check, no runs/
    exit=0
    intent.md
    --- check, factory
    exit=0
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 6, "nested": 1, "pool": 10, "since": "2026-12-13T14:37:02Z", "until": "2026-12-13T14:37:03Z", "wall": 1.012, "cpu": 0.973, "peak_kb": 9984}
    --- gate
    exit=1
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 6, "nested": 1, "pool": 10, "since": "2026-12-13T14:37:02Z", "until": "2026-12-13T14:37:03Z", "wall": 1.012, "cpu": 0.973, "peak_kb": 9984}

### Call 16

Command:
    cat /tmp/use360.mEtKBp/gate.json; env | grep '^SDLC' 
Exit: 0
Output:
    {
      "refusals": [
        "no builder report yet: build/round-1.md comes first"
      ]
    }
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; S=/tmp/use360.mEtKBp; cat >> $S/e2e.sh <<'EOF'
    mkdir -p "$D/build"; printf 'done\n' > "$D/build/round-1.md"
    echo y >> a.txt
    echo "--- gate with report"; $F gate 001 > "$2/gate.json"; echo "exit=$?"; cat "$2/gate.json"
    cat "$D/runs/machine-use.jsonl"
    printf 'READY\n' > "$D/decision.md"
    printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 1\nstage: build\ncreated: 2026-12-13\nupdated: 2026-12-13\norigin: self\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nDrafts cannot be reopened.\n\n## Outcome\n\nThey can.\n\n## Approach\n\nAppend a line.\n' > "$D/intent.md"
    git add -A; git commit -qm "Reopen drafts"
    echo "--- ship"; $S ship 001; echo "exit=$?"
    git add -A; git commit -qm "Ship" || true
    cd "$R"; echo "--- close"; $S close 001 --metrics > "$2/close.txt" 2>&1; echo "exit=$?"; tail -30 "$2/close.txt"
    echo "--- log"; git log -3 --format='== %s%n%b'
    echo "--- retro"; $S retro --metrics > "$2/retro.json" 2>&1; echo "exit=$?"
    python3 -c 'import json,sys; t=open(sys.argv[1]).read(); d=json.loads(t[t.index("{"):]); p=d["pipeline"]; print(json.dumps(p["use"],indent=1)); print([c["use"] for c in p.get("changes",[])])' "$2/retro.json"
    grep -n -A4 "Machine use" "$R"/.sdlc/reports/*.md "$R"/.sdlc/retros/*.md 2>/dev/null
    EOF
    env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh $S/e2e.sh "$PWD" $S
Exit: 2
Output:
    exit=1
    On branch 001-reopen-drafts
    nothing to commit, working tree clean
    --- close
    exit=2
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,sync,lookup,config,readines
                   ...
    sdlc.py: error: unrecognized arguments: --metrics
    --- log
    == init

    --- retro
    exit=0
    {
     "steps": {},
     "changes": 0,
     "n": 0
    }
    []

### Call 18

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; S=/tmp/use360.mEtKBp; sed -i '' 's/^origin: self\\n---/origin: self\\nimpact: patch\\n---/; s/close 001 --metrics/close 001/' $S/e2e.sh && env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh $S/e2e.sh "$PWD" $S
Exit: 2
Output:
      "refusals": [
        "001-reopen-drafts isn't shipped: /private/tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:drop to drop it."
      ],
      "done": [],
      "skipped": [],
      "worktree": "/private/tmp/use360.mEtKBp/host/.claude/worktrees/001-reopen-drafts",
      "branch": "001-reopen-drafts",
      "kind": "build"
    }
    --- log
    == init

    --- retro
    exit=0
    {
     "steps": {},
     "changes": 0,
     "n": 0
    }
    []

### Call 19

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; S=/tmp/use360.mEtKBp; python3 -I -c 'import sys;p=sys.argv[1];t=open(p).read();assert "origin: self" in t;open(p,"w").write(t.replace("origin: self","origin: self\\nimpact: patch"))' $S/e2e.sh && grep -c 'impact: patch' $S/e2e.sh && env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh $S/e2e.sh "$PWD" $S
Exit: 2
Output:
       "ratio": 0.14,
       "peak_mb": 9,
       "changes": 1,
       "n": 1
      },
      "check": {
       "runs": 1,
       "cores": 0.98,
       "share": 7.0,
       "slots": 7.0,
       "ratio": 0.14,
       "peak_mb": 9,
       "changes": 1,
       "n": 1
      }
     },
     "changes": 1,
     "n": 1
    }
    [{'check': {'runs': 1, 'cores': 0.98, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 9}, 'gate': {'runs': 1, 'cores': 0.98, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 9}}]

### Call 20

Command:
    cd <path-to-clone>/.claude/worktrees/360-measure-step-cores; grep -rn "Writes nothing\|writes nothing" plugins/factory/README.md plugins/factory/scripts/factory.py docs/REFERENCE.md | grep -in "check" ; cd /tmp/use360.mEtKBp/host && git status --short
Exit: 0
Output:
    10:plugins/factory/scripts/factory.py:77:`check`, an agent's full run of the same command, which writes nothing; `sdlc.py gate`,
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/360-measure-step-cores

### Call 21

Command:
    python3 -I -c 'import sys;p=sys.argv[1];L=open(p).read().splitlines(True);open(p,"w").write("".join(l for l in L if not l.startswith("grep -n -A4")))' /tmp/use360.mEtKBp/e2e.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh /tmp/use360.mEtKBp/e2e.sh "$PWD" /tmp/use360.mEtKBp
Exit: 0
Output:
       "ratio": 0.14,
       "peak_mb": 9,
       "changes": 1,
       "n": 1
      },
      "check": {
       "runs": 1,
       "cores": 0.99,
       "share": 7.0,
       "slots": 7.0,
       "ratio": 0.14,
       "peak_mb": 9,
       "changes": 1,
       "n": 1
      }
     },
     "changes": 1,
     "n": 1
    }
    [{'check': {'runs': 1, 'cores': 0.99, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 9}, 'gate': {'runs': 1, 'cores': 0.98, 'share': 7.0, 'slots': 7.0, 'ratio': 0.14, 'peak_mb': 9}}]

### Call 23

Command:
    git status --short
Exit: 0
Output:
     M docs/FEATURES.md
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

