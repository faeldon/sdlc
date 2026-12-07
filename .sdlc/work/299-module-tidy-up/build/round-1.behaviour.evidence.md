# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f76f731e-dfbb-49bb-a7ef-54dfbc7b7aff
Task: review

### Call 1

Command:
    ls .sdlc/work/299-module-tidy-up .sdlc/work/299-module-tidy-up/build .sdlc/work/299-module-tidy-up/reviews 2>/dev/null; git status --short; git log --oneline -8; git diff --stat main...HEAD
Exit: 0
Output:
    round-1.files
    round-1.gate.md
    round-1.md
     M .sdlc/function-heat.py
     M AGENTS.md
     M plugins/factory/scripts/parking.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_function_heat.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/299-module-tidy-up/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28

### Call 2

Command:
    git diff
Exit: 0
Output:
         REPO / ".sdlc" / "function-heat.py",
         REPO / ".sdlc" / "comment-health.py",
    @@ -333,9 +337,14 @@ def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
         ]


    -def test_every_factory_module_is_a_windows_script() -> None:
    -    """293 R13: the park's module is held to the Windows rules with the rest of the factory."""
    -    assert REPO / "plugins" / "factory" / "scripts" / "parking.py" in SCRIPTS
    +def test_every_script_is_a_windows_script() -> None:
    +    """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
    +    rules, so a module split out later fails here until it is listed."""
    +    found = {
    +        *(REPO / "scripts").rglob("*.py"),
    +        *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
    +    }
    +    assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))


     def test_no_script_imports_a_one_platform_module_at_the_top() -> None:

### Call 3

Command:
    grep -n "CONTROL_RE" plugins/factory/scripts/*.py scripts/*.py; echo ---; grep -n "read_park\|\[\"holder\"\]\|\[\"resource\"\]\|PARKED" scripts/sdlc.py scripts/board.py scripts/factory_records.py | head -40; echo ---; grep -n "_sh(\|shell=True\|\"sh\", \"-c\"\|Popen(" plugins/factory/scripts/*.py; echo ---; grep -rn "def _park\b\|def _park(" plugins/factory/scripts/; grep -n "PARKED" tests/test_board.py tests/test_hand_gate.py | head
Exit: 0
Output:
    scripts/factory_records.py:246:    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    scripts/factory_records.py:249:    dropped (299). A copy of `parking.py`'s `read_park()`, pinned to it."""
    scripts/factory_records.py:251:    step = PARKED_RE.match(lines[0]) if lines else None
    scripts/factory_records.py:290:    """The park a factory run left in `folder` (`read_park()`), its deadline cut by the base
    scripts/factory_records.py:295:        text = (folder / PARKED).read_text(encoding="utf-8", errors="replace")
    scripts/factory_records.py:298:    found = read_park(text)
    ---
    plugins/factory/scripts/factory.py:539:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:4793:            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:4797:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:8697:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:9058:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:9059:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    plugins/factory/scripts/factory.py:9112:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
    plugins/factory/scripts/landing.py:3117:            proc = subprocess.Popen(
    ---
    plugins/factory/scripts/parking.py:65:def _park(root: Path) -> tuple[dict, list[str]]:
    tests/test_board.py:3530:    _write(folder / factory.PARKED, factory.parking.park_text(fields, []))
    tests/test_board.py:3554:    _write(repo / ".sdlc" / "work" / "016-draft-tags" / factory.PARKED,
    tests/test_board.py:3586:    _write(folder / factory.PARKED,

### Call 4

Command:
    sed -n 430,475p scripts/board.py; grep -n "\"parked\"\|park\[\|\.get(\"park\|\[.holder.\]\|resource" scripts/board.py scripts/sdlc.py | head -30; sed -n 4770,4800p plugins/factory/scripts/factory.py; sed -n 3105,3125p plugins/factory/scripts/landing.py; sed -n 3515,3600p tests/test_board.py
Exit: 0
Output:
        building = "\n".join(_sections(out)["Building"])
        held, _, when = PARK_LINE.format(deadline=later).partition("; ")
        assert "016" in building and f"⏸ {held};\n" in building and f"  {when}\n" in building, building
        folder = repo / ".sdlc" / "work" / "016-draft-tags"
        park = sdlc.factory_records.park(folder, 60)
        _write(folder / factory.PARKED,
               factory.parking.park_text({**park, "deadline": "2020-01-01T01:00:00Z"}, []))  # fmt: skip
        out, _ = _status(repo, monkeypatch, capsys)
        assert "016" in "\n".join(_sections(out)["Needs you"])
        assert "016" not in "\n".join(_sections(out)["Building"])


    def _mending_run(root: Path, way: str, ago: int) -> Path:
        """A run stopped for a `mend` (or `way`) whose builder mend started `ago` seconds ago, its
        records as `verdicts --record` and `agent --task mend` write them."""
        folder = _stopped_run(root)
        _write(folder / factory.STOPPED, factory.stop_text(folder.name, way, ["no ## Evidence"]))
        since = datetime.fromtimestamp(time.time() - ago, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        out = {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "builder"}
        _write(folder / factory.STEP, factory.step_text(out, since))

### Call 5

Command:
    grep -n "def _run_at\b" -A25 tests/test_board.py; grep -n "def repo\b" -B3 -A30 tests/test_board.py | head -60; grep -n "def factory_mode\|\"factory\" if\|def mode_of" -A8 scripts/sdlc.py scripts/factory_records.py | head -40
Exit: 0
Output:
    108-    _write(three / "build" / "round-2.md", "Reworked.\n")
    109-    _write(three / "reviews" / "round-1" / "code.md",
    110-           "VERDICT: CHANGES\n- CHANGE: src/a.py:1: a\n- CHANGE: src/a.py:2: b\n")  # fmt: skip
    111-    _write(three / "reviews" / "round-1" / "test.md", "VERDICT: PASS\n")
    112-    _write(three / "reviews" / "round-1" / "verified.md",
    113-           "- KEPT: code: src/a.py:1: a\n- DROPPED: code: src/a.py:2: b — not so\n")  # fmt: skip
    114-    _write(three / "reviews" / "round-2" / "code.md", "VERDICT: PASS\n")
    115-    _write(three / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    116-    _write(three / "decisions.md", "# Decisions\n\n"
    117-           "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
    118-           "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip
    scripts/sdlc.py:12196:            "mode": "factory" if (folder / "runs").is_dir() else "manual",
    scripts/sdlc.py-12197-            "change": f"{rec['id']}-{rec['slug']}",
    scripts/sdlc.py-12198-            "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    scripts/sdlc.py-12199-        }  # fmt: skip
    scripts/sdlc.py-12200-        # A landing in flight, and a record that won't read, as the board reads them.
    scripts/sdlc.py-12201-        reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
    scripts/sdlc.py-12202-        reading["problems"] += [problem] if problem else []
    scripts/sdlc.py-12203-        # A ship by hand under way (245), read as the board reads it.
    scripts/sdlc.py-12204-        rec["shipping"] = reading["shipping"] = shipping_of(

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import json, pathlib, subprocess, sys, tempfile

    wt = pathlib.Path(sys.argv[1])
    root = pathlib.Path(tempfile.mkdtemp()) / "repo"
    root.mkdir()


    def git(*a):
        subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)


    (root / "README.md").write_text("a repo\n")
    git("init", "-q", "-b", "main")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    folder = root / ".sdlc" / "work" / "016-draft-tags"
    (folder / "runs").mkdir(parents=True)
    (folder / "intent.md").write_text(
        "---\nid: 016\nslug: draft-tags\ntier: 1\nstage: build\ncreated: 2026-12-07\n"
        "updated: 2026-12-07\n---\n\n# 016 — Draft tags\n"
    )
    (folder / "runs" / "builder.sessions").write_text("s-1\n")
    (folder / "runs" / "parked.md").write_text(
        "PARKED: gate\nROUND: 1\nRESOURCE: db\x1b[2J\x07\nHOLDER: \x9b31mh\x7f\n"
        "SINCE: 2998-12-31T23:30:00Z\nRETRY: 2998-12-31T23:35:00Z\n"
        "DEADLINE: 2999-01-01T00:00:00Z\nATTEMPTS: 1\n",
        encoding="utf-8",
    )
    script = str(wt / "scripts" / "sdlc.py")
    for args in (["status"], ["status", "--json"]):
        p = subprocess.run(
            ["uv", "run", "--quiet", "--script", script, *args],
            cwd=root, capture_output=True, encoding="utf-8",
        )
        print(args, "exit", p.returncode, p.stderr[-500:])
        out = p.stdout
        if "--json" in args:
            out = json.dumps(json.loads(out), ensure_ascii=False)
            print("escaped controls in json:", [e for e in ("\\u001b", "\\u0007", "\x9b", "\x7f") if e in out])
        else:
            print(out)
        bad = sorted({hex(ord(c)) for c in p.stdout if (ord(c) < 32 and c != "\n") or 127 <= ord(c) <= 159})
        print("control characters in output:", bad)
    EOF
    python3 "$S/e2e.py" "$PWD"
Exit: 0
Output:
    ■ Building: 1
        016  T1 build      0d  draft-tags                   intent  · touched 0m ago
                                  016 — Draft tags
                                  ⏸ parked on db[2J, held by 31mh;
                                    retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

    control characters in output: []
    ['status', '--json'] exit 0
    escaped controls in json: []
    control characters in output: []

### Call 7

Command:
    uv run --quiet --script .sdlc/function-heat.py > "${TMPDIR:-/tmp}/heat299.out"; echo "exit $?"; wc -c "${TMPDIR:-/tmp}/heat299.out"; python3 -c "
    import json,collections,os
    c=collections.Counter(json.loads(l)['name'].split('::')[0] for l in open(os.environ.get('TMPDIR','/tmp').rstrip('/')+'/heat299.out') if l.startswith('{'))
    print(c)"; git status --short
Exit: 0
Output:
    exit 0
       16656 <tmp>//heat299.out
    Counter({'scripts/sdlc.py': 24, 'scripts/closing.py': 24, 'plugins/factory/scripts/factory.py': 24, 'plugins/factory/scripts/landing.py': 24, 'plugins/factory/scripts/evidence.py': 24, 'plugins/factory/scripts/parking.py': 24, 'plugins/fact
     M .sdlc/function-heat.py
     M AGENTS.md
     M plugins/factory/scripts/parking.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_function_heat.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/299-module-tidy-up/

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_windows.py::test_every_script_is_a_windows_script tests/test_function_heat.py::test_heat_reads_every_factory_module tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 0.48s

### Call 9

Command:
    sed -n 8670,8702p plugins/factory/scripts/factory.py; sed -n 9095,9112p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            before = json.loads(record_path.read_text(encoding="utf-8"))
            if before.get("problem") is None and all(p.is_file() for p in paths):
                return paths, before
        where.mkdir(parents=True, exist_ok=True)
        record: dict = {"serve": None, "port": None, "shots": [], "problem": None, "retries": []}
        log = where / "serve.log"
        with log.open("wb") as sink:
            proc = None
            try:
                proc, port = _serve(root, where, ui, record, sink)
                for page, w, h, path in want if record["problem"] is None else []:
                    url = _fill(ui["url"], port=port).rstrip("/") + "/" + page.lstrip("/")
                    # Relative to the checkout, where the command runs: the record names no machine.
                    out = path.relative_to(root).as_posix()
                    command = _fill(ui["shoot"], url=url, width=w, height=h, out=out)
                    try:
                        done = subprocess.run(
                            _sh(command), cwd=root, capture_output=True, encoding="utf-8",

### Call 10

Command:
    python3 <tmp>/tmp.apDEsXiEre/e2e.py "$PWD"
Exit: 0
Output:
    ■ Building: 1
        016  T1 build      0d  draft-tags                   intent  · touched 0m ago
                                  016 — Draft tags
                                  ⏸ parked on db[2J, held by 31mh;
                                    retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

    control characters in output: []
    ['status', '--json'] exit 0
    escaped controls in json: []
    control characters in output: []

### Call 11

Command:
    uv run --quiet --script .sdlc/function-heat.py > <tmp>/tmp.apDEsXiEre/heat.out
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    python3 -c "
    import collections, json, sys
    text = open(sys.argv[1], encoding='utf-8').read()
    print(len(text), 'characters')
    print(collections.Counter(json.loads(l)['name'].split('::')[0] for l in text.splitlines()))
    " <tmp>/tmp.apDEsXiEre/heat.out
Exit: 0
Output:
    16656 characters
    Counter({'scripts/sdlc.py': 24, 'scripts/closing.py': 24, 'plugins/factory/scripts/factory.py': 24, 'plugins/factory/scripts/landing.py': 24, 'plugins/factory/scripts/evidence.py': 24, 'plugins/factory/scripts/parking.py': 24, 'plugins/fact

