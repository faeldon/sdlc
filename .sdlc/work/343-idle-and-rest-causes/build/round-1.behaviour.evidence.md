# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: adc730a5-3634-4422-ae2d-129812c472cf
Task: review

### Call 1

Command:
    ls -R .sdlc/work/343-idle-and-rest-causes; git status --short | head; git log --oneline -8
Exit: 0
Output:
    spec-writer.sessions
    step.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/343-idle-and-rest-causes/
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named

### Call 2

Command:
    git diff scripts/
Exit: 0
Output:
    -        n = next(iter(causes.values()))["changes"]
    -        by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
    -        text += f" Ready and waiting by cause (of {n}): {by}."
    +    for title, key, names in (
    +        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
    +        ("Idle by cause", "idle_causes", IDLE_NAMES),
    +    ):
    +        causes = lead.get(key) or {}
    +        if causes:
    +            # The count most causes share heads the sentence; a cause counted over fewer says so.
    +            n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
    +            by = ", ".join(
    +                f"{names[k]} {round(v['share'] * 100)}%"
    +                + (f" (of {v['changes']})" if v["changes"] != n else "")
    +                for k, v in causes.items()
    +            )
    +            text += f" {title} (of {n}): {by}."
         n = lead["unmeasured"]
         if n:
             text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."

### Call 3

Command:
    sed -n 300,372p scripts/closing.py; sed -n 440,500p scripts/closing.py; grep -n "_branch_files" -A14 scripts/closing.py | head -30; grep -n "def _lead_line" -B2 -A8 scripts/closing.py; grep -n "_lead_line(" scripts/closing.py scripts/sdlc.py
Exit: 0
Output:
    262-
    263-    def listing(rel: str) -> str:
    264-        listed = sdlc._git(main, "ls-tree", "-r", "--name-only", branch, f"{folder}/{rel}") or ""
    265-        return "\n".join(path[len(folder) + 1 :] for path in listed.splitlines())
    266-
    267-    return show, listing
    433-
    434-
    435:def _lead_line(
    436-    main: Path,
    437-    branch: str,
    438-    folder: str,
    439-    text: str,
    440-    factory: bool,
    441-    events: list[dict],
    442-    errors: list[str] | None = None,
    443-) -> tuple[str | None, str | None]:
    scripts/closing.py:435:def _lead_line(
    scripts/closing.py:525:    exception text for the person running close (`_lead_line()`), shown in close's report and
    scripts/closing.py:571:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)

### Call 4

Command:
    cat .sdlc/work/343-idle-and-rest-causes/plan.md .sdlc/work/343-idle-and-rest-causes/notes.md; ls .sdlc/work/343-idle-and-rest-causes/checks.md .sdlc/work/343-idle-and-rest-causes/decisions.md 2>&1; cat .sdlc/config.toml
Exit: 0
Output:
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 5

Command:
    sed -n 1725,1778p scripts/metrics.py; sed -n '/^def read_gate_attempts/,+45p' scripts/factory_records.py; sed -n '/^def gate_kind/,+20p;/^def timed_rows/,+20p;/^def _run_time/,+12p;/^def _json_rows/,+15p' scripts/factory_records.py
Exit: 0
Output:
        `record_cost()`'s `started` and `ended`. A row without them, or out of order, is passed
        over."""
        over."""
        out = []
        for row in _json_rows(text):
            start, end = _run_time(row.get("started")), _run_time(row.get("ended"))
            if start and end and start <= end:
                out.append((start, end, str(row.get("role") or "")))
        return out


    def ejections(show) -> list[dict]:
        """`runs/ejections.jsonl`'s rows, read through `show`, in order: each time a train put the
        change back, `{"at", "land", "cause", "train"}` (`train`, the train's `began`, from 180 on). A
        line that doesn't parse as an object is passed over."""
        return _json_rows(show(EJECTIONS.as_posix()) or "")


    def land_asks(listing) -> int:
        """How many fixes the person asked for at landing: the change's `build/land-<n>.ask.md`

### Call 6

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n 4 -k "idle or decide_waits or round_gates or answer_tasks or ready_split or ready_wait or ready_causes or lead_trailer or lead_shares or cause_field" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 45.50s

### Call 7

Command:
    grep -n "def closed_changes\|def parse_trailers\|def _closing\|closing.py\|retro.py\|def _retro\|def _load\|def load_closing" scripts/sdlc.py | head -30; grep -n "lead_view(\|_lead_text(\|def retro\b\|def retro(\|closed_changes\|parse_trailers" scripts/retro.py | head
Exit: 0
Output:
    8376:def _load_retro():
    8377:    """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
    8379:    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    8389:def _load_closing():
    8390:    """`scripts/closing.py`, close, the push and the main lock, bound like retro: kept apart so
    8393:        "sdlc_closing", PLUGIN_DIR / "scripts" / "closing.py"
    8404:def _load_updates():
    8419:def _load_ci_reading():
    8434:def _load_upstream():
    8448:def _load_board():
    5:`load_config`, `closed_changes`, `inbox_entries` …) is read as `sdlc.<name>` when it runs, so a
    1171:                fields = (sdlc.metrics.parse_trailers(line) or {}).get("spec") if line else None
    1537:def lead_view(changes: list[dict]) -> dict:
    1597:def _lead_text(lead: dict) -> str:
    1678:    return sdlc.closed_changes(home, older, since["sha"])
    1756:        "lead": lead_view(changes),
    1826:    `n`: the closed `changes`; `lead`, `lead_view()`'s `ways`; `throughput`, each way's closed
    2646:            values["cycle"] += "\n\n" + _lead_text(process["lead"])
    2670:        values["cycle"] = _lead_text(process["lead"])
    2927:    changes = sdlc.closed_changes(home, since["sha"] if since else None, trunk)

### Call 8

Command:
    sed -n 7538,7600p scripts/sdlc.py; sed -n 8366,8400p scripts/sdlc.py; sed -n 2915,2935p scripts/retro.py
Exit: 0
Output:
        last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
        and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
        (before the process views, so each change's `work` is set when the weeks are counted by it),
        the process views, the metrics, the cost (`_cost()`'s one call, `_landed` popped into
        `by_way()`), the figures by way, autonomy, the pipeline, the workarounds and the spend; with
        `surface`, the plugin's surface (a host's report leaves it out); and the `scorecard()`, its
        surface row only in the plugin's own repo; and the last retrospective's rating
        (`experience_last`, 190 R9), from the same read of its report. Each closed change keeps
        its `problems`, which `retro()` pops; `problems` here are what the passes found. Read-only."""
        trunk = cfg["git"]["base"]
        since = sdlc.last_retrospective(home, trunk)
        changes = sdlc.closed_changes(home, since["sha"] if since else None, trunk)
        bases: dict[str, str | None] = {}
        rows: dict[str, list] = {}
        paths: dict[str, list[str]] = {}
        for rec in changes:
            # A change ships as one commit or several, and its size is all of them: its branch from
            # where it started. Without that start, the last commit still says what it touched.
            bases[rec["name"]], rows[rec["name"]] = _change_rows(home, rec)
            paths[rec["name"]] = [path for path, _, _ in rows[rec["name"]]]

### Call 9

Command:
    S=$(mktemp -d); mkdir "$S/base"; git archive HEAD scripts templates defaults guide .claude-plugin | tar -x -C "$S/base"; cat > "$S/e2e.py" <<'EOF'
    import importlib.util, sys
    from datetime import datetime
    from pathlib import Path
    tree, base = Path(sys.argv[1]), Path(sys.argv[2])
    def load(root, name):
        spec = importlib.util.spec_from_file_location(name, root / "scripts" / "sdlc.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    new, old = load(tree, "new_sdlc"), load(base, "old_sdlc")
    closing = new._load_closing()
    changes = new.closed_changes(tree, None, "main")
    made = []; skipped = bad = 0; errs = []
    for rec in changes:
        sha, folder = rec["close_sha"] + "^", f".sdlc/work/{rec['name']}"
        lead = (rec.get("metrics") or {}).get("lead") or {}
        if "idle" not in lead or lead.get("source") != "runs":
            continue
        text = new._git(tree, "show", f"{sha}:{folder}/intent.md")
        opened = closing.opened_at(text)
        at = datetime.fromisoformat(rec["close_at"])
        first, ready, landing, iv, source = closing._lead_marks(tree, sha, folder, True, [])
        parts = new.metrics.lead_time(opened, at, first, ready, landing, iv)
        if source != "runs" or "idle" not in parts:
            skipped += 1; continue
        errors = []
        idle = closing._idle_split(tree, sha, folder, [], max(first, opened), ready, iv)
        split = closing._ready_split(tree, sha, folder, [], ready, landing or at, at)
        line = new.metrics.lead_trailer(parts, source, split, idle)
        got = new.metrics.parse_trailers(line)["lead"]
        i = sum(got[f"idle_{c}"] for c in new.metrics.IDLE_CAUSES)
        w = sum(got[f"wait_{c}"] for c in new.metrics.READY_CAUSES)
        if i != got["idle"] or w != got["ready_wait"] or min(got[k] for k in got if k.startswith(("idle_", "wait_"))) < 0:
            bad += 1
        made.append((rec, line, got, lead))
    print("factory closes computed", len(made), "skipped", skipped, "sum/neg failures", bad)
    print("idle within 1 min of recorded:", sum(abs(g["idle"] - l["idle"]) <= 1 for _, _, g, l in made), "of", len(made))
    for r, line, _, l in made[-3:]:
        print(r["name"], line)
    tot = sum(g["idle"] for _, _, g, _ in made)
    print("idle shares:", {c: round(sum(g[f"idle_{c}"] for _, _, g, _ in made) / tot, 3) for c in new.metrics.IDLE_CAUSES})
    a = old.retro.lead_view(changes); b = new.retro.lead_view(changes)
    print("history ready_causes old", a["ready_causes"]); print("history ready_causes new", b["ready_causes"])
    print("shares same", a["shares"] == b["shares"], "idle_causes", b["idle_causes"])
    print("text same on history:", old.retro._lead_text(a) == new.retro._lead_text(b))
    mixed = [dict(r) for r in changes]
    by = {r["name"]: g for r, _, g, _ in made[-5:]}
    for r in mixed:
        if r["name"] in by:
            r["metrics"] = {**r["metrics"], "lead": by[r["name"]]}
    m = new.retro.lead_view(mixed)
    print(new.retro._lead_text(m))
    EOF
    echo "$S"; uv run --group dev python "$S/e2e.py" "$PWD" "$S/base"
Exit: 0
Output:
    <tmp>/tmp.rRyJO5jw7X
    factory closes computed 166 skipped 0 sum/neg failures 0
    idle within 1 min of recorded: 166 of 166
    337-evidence-cwd-per-call Sdlc-Lead: lead=93 queued=0 agents=30 idle=23 idle_decide=3 idle_asked=0 idle_gate=12 idle_slot=8 idle_rest=0 ready_wait=33 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=33 landing=7 sou
    338-holding-module Sdlc-Lead: lead=704 queued=0 agents=14 idle=568 idle_decide=460 idle_asked=0 idle_gate=6 idle_slot=0 idle_rest=102 ready_wait=104 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=104 landing=19 so
    339-tests-pruned-1-14 Sdlc-Lead: lead=740 queued=0 agents=26 idle=619 idle_decide=46 idle_asked=0 idle_gate=6 idle_slot=0 idle_rest=567 ready_wait=38 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=38 landing=57 so
    idle shares: {'decide': 0.248, 'asked': 0.0, 'gate': 0.086, 'slot': 0.13, 'rest': 0.536}
    history ready_causes old {'checks': {'share': 0.0, 'changes': 27}, 'asked': {'share': 0.08, 'changes': 27}, 'train': {'share': 0.0, 'changes': 27}, 'slot': {'share': 0.0, 'changes': 27}, 'rest': {'share': 0.92, 'changes': 27}}
    history ready_causes new {'checks': {'share': 0.0, 'changes': 27}, 'asked': {'share': 0.08, 'changes': 27}, 'train': {'share': 0.0, 'changes': 27}, 'slot': {'share': 0.0, 'changes': 27}, 'rest': {'share': 0.92, 'changes': 27}}
    shares same True idle_causes {}
    text same on history: True
    | Tier | Way | Changes | Median lead | 85th percentile |
    |---|---|---|---|---|
    | 1 | factory | 80 | 2h 26m | 7h 36m |
    | 1 | manual | 1 | 4h 9m | 4h 9m |
    | 2 | factory | 86 | 2h 55m | 10h 18m |
    | 2 | manual | 1 | 7h 5m | 7h 5m |

    Lead time's shares: queued 15% (of 168), agents working 9% (of 168), idle 28% (of 168), ready and waiting 31% (of 168), landing 17% (of 166). Ready and waiting by cause (of 27): its checks 0%, the person asked 4%, a train 0%, the gate runni

### Call 10

Command:
    uv run --group dev python <tmp>/tmp.rRyJO5jw7X/e2e.py "$PWD" <tmp>/tmp.rRyJO5jw7X/base
Exit: 0
Output:
    factory closes computed 166 skipped 0 sum/neg failures 0
    idle within 1 min of recorded: 166 of 166
    337-evidence-cwd-per-call Sdlc-Lead: lead=93 queued=0 agents=30 idle=23 idle_decide=3 idle_asked=0 idle_gate=12 idle_slot=8 idle_rest=0 ready_wait=33 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=33 landing=7 sou
    338-holding-module Sdlc-Lead: lead=704 queued=0 agents=14 idle=568 idle_decide=460 idle_asked=0 idle_gate=6 idle_slot=0 idle_rest=102 ready_wait=104 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=104 landing=19 so
    339-tests-pruned-1-14 Sdlc-Lead: lead=740 queued=0 agents=26 idle=619 idle_decide=46 idle_asked=0 idle_gate=6 idle_slot=0 idle_rest=567 ready_wait=38 wait_checks=0 wait_asked=0 wait_train=0 wait_gate=0 wait_slot=0 wait_rest=38 landing=57 so
    idle shares: {'decide': 0.248, 'asked': 0.0, 'gate': 0.086, 'slot': 0.13, 'rest': 0.536}
    history ready_causes old {'checks': {'share': 0.0, 'changes': 27}, 'asked': {'share': 0.08, 'changes': 27}, 'train': {'share': 0.0, 'changes': 27}, 'slot': {'share': 0.0, 'changes': 27}, 'rest': {'share': 0.92, 'changes': 27}}
    history ready_causes new {'checks': {'share': 0.0, 'changes': 27}, 'asked': {'share': 0.08, 'changes': 27}, 'train': {'share': 0.0, 'changes': 27}, 'slot': {'share': 0.0, 'changes': 27}, 'rest': {'share': 0.92, 'changes': 27}}
    shares same True idle_causes {}
    text same on history: True
    | Tier | Way | Changes | Median lead | 85th percentile |
    |---|---|---|---|---|
    | 1 | factory | 80 | 2h 26m | 7h 36m |
    | 1 | manual | 1 | 4h 9m | 4h 9m |
    | 2 | factory | 86 | 2h 55m | 10h 18m |
    | 2 | manual | 1 | 7h 5m | 7h 5m |

    Lead time's shares: queued 15% (of 168), agents working 9% (of 168), idle 28% (of 168), ready and waiting 31% (of 168), landing 17% (of 166). Ready and waiting by cause (of 27): its checks 0%, the person asked 4%, a train 0%, the gate runni

### Call 11

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n 4 -k "idle or decide_waits or round_gates or answer_tasks or ready_split or ready_wait or ready_causes or lead_trailer or lead_shares or cause_field"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 8.70s

