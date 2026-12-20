# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2b588b8c-044b-467a-b50e-17d1a006cdfd
Task: build

### Call 1

Command:
    ls .sdlc/work/495-one-record-reader/ && cat .sdlc/work/495-one-record-reader/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/495-one-record-reader/
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    ls -la .sdlc/work/495-one-record-reader/runs; cat .sdlc/work/495-one-record-reader/runs/* 2>/dev/null | head -50; git status --short; git log --oneline -3; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
       - no subprocess, no git;
       - no import or name of `sdlc`;
       - no load of anything;
       - nothing done at load but defining names;
       - nothing bound into it by either script.

       Check: `test_run_records_is_pure_and_loaded_twice` in `tests/test_modules.py` (today's `test_factory_records_is_pure_and_loaded_once`, renamed and widened). It fails on any of those, and on an attribute of either loaded copy that the fil
    3. R3. Exactly two scripts load the module, each once, by path, and each binds it as `run_records`:
       - `sdlc.py`, from its own `scripts/` folder;
       - `factory.py`, from the folder of the `sdlc.py` that `sdlc_path()` names.

       No other file in `scripts/`, `scripts/trackers/` or `plugins/factory/scripts/` loads it. Check: the same test. It reads the `spec_from_file_location` sites in the source. It also asserts that in this clone `sdlc.run_records.__file__` and
    4. R4. When `sdlc_path()` refuses, `factory.py` runs no command. It exits 1 before it parses its arguments, and prints one line on stderr that holds `sdlc_path()`'s reason. Check: `test_the_factory_refuses_without_its_own_sdlc`, marked `por
    5. R5. No top-level name is defined both in `run_records.py` and in any of `factory.py`, `landing.py`, `run_state.py`, `autopilot.py`, `evidence.py`, `parking.py` or `holding.py`.
       - "Defined" means a `def`, a `class` or an assignment target; imports don't count.
    ?? .sdlc/work/495-one-record-reader/
    6a4a0745 File 2026-12-20-33
    3fed7f5f Close 492-builder-proves-tests-and-docs
    e23afb0a The builder proves each new requirement's test can fail, and checks the lists its docs restate, before it hands back
    SDLC_CPUS=1

### Call 4

Command:
    cat .sdlc/work/495-one-record-reader/runs/spec-questions.md; ls .sdlc/work/495-one-record-reader/
Exit: 0
Output:
    - **Where the module lives, and how the factory finds it.** Under `sdlc`'s `scripts/`, as `run_records.py`, found as the sibling of the `sdlc.py` that `sdlc_path()` names. `sdlc_path()` already finds the factory's own version in both the cl
    - **Which parsers move.** Every name both sides define today, in one change. A phase would keep the old pin running beside the new rule. The constants are equal by the current pin, and the bodies I compared are identical.
    - **Copies that read differently.** Kept. A pair with the same name but different parameters or body is listed in `KEPT_APART`. A differently named copy keeps its behaviour pin, for example `unbuilt()` and `reading()` beside `card_reading()
    - **The other pinned copies** (`risk_paths()`, `[machine] slots`, `key_line()`, the command registry, `FRESH_RE`, `CASES_RE`, `_utf8_streams`). Out of scope. They are config and review rules, not a run's records, and several go from `sdlc`

    Left for you:

    1. **Refusing every factory command without its own `sdlc`.** After this change, every `factory.py` command refuses when the `sdlc` of its own version isn't beside it. The `instruct --hook` session hook does too, exiting 1. Today only `fres
       - (a) accept it, as designed;
       - (b) load the module from the factory's own folder, so it never refuses, which reverses "`sdlc`'s cached copy never loads it";
       - (c) let `config`, `sdlc-path` and `instruct --hook` run on a refusal, through a second path that reads no record.
    2. **The rename.** The design renames the file to satisfy the intent's "keeps only what is core's alone, or is gone". Keeping the name `factory_records.py` for the one module would save about 600 mechanical edits across 51 files, and fewer
    3. **The hotspot measure.** The intent measures O5 by `factory_records.py` leaving the top of `hotspots`. The rename makes that true by itself, and `run_records.py` may take its place, since every record change still touches it. The real ga
    4. **Nit 2026-12-20-32** (make the drawer's "no open deploy" sentence neutral; S, ux): left out. Its fix is in `scripts/board.html`, which this design doesn't edit. `tests/test_board.py` changes only for the module's new name, and the nit's
    5. **Design notes:** the prompt named none, so none were read.
    intent.md
    plan.md
    runs
    spec.md

### Call 5

Command:
    wc -l scripts/factory_records.py plugins/factory/scripts/*.py scripts/sdlc.py tests/test_modules.py; git grep -c factory_records | sort -t: -k2 -n -r | head -70
Exit: 0
Output:
    .sdlc/retros/2026-11-22.md:2
    .sdlc/retros/2026-11-20.md:2
    .sdlc/DIRECTION.md:2
    tests/test_windows.py:1
    tests/test_unrun.py:1
    tests/test_preflight.py:1
    tests/test_patch_round.py:1
    tests/test_output_checks.py:1
    tests/test_folder_ignores.py:1
    tests/test_factory_gate.py:1
    tests/test_factory_docs.py:1
    tests/test_autopilot.py:1
    tests/round_gate.py:1
    tests/fixtures/evidence-327-behaviour.evidence.md:1
    plugins/factory/scripts/run_state.py:1
    plugins/factory/scripts/parking.py:1
    plugins/factory/scripts/landing.py:1
    plugins/factory/scripts/holding.py:1
    plugins/factory/README.md:1
    docs/REFERENCE.md:1

### Call 6

Command:
    mkdir -p /tmp/b495 && cat > /tmp/b495/shared.py <<'EOF'
    import ast, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    def defs(p):
        t = ast.parse(p.read_text())
        out = {}
        for n in t.body:
            names = []
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names = [n.name]
            elif isinstance(n, ast.Assign):
                for tg in n.targets:
                    for x in ast.walk(tg):
                        if isinstance(x, ast.Name): names.append(x.id)
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                names = [n.target.id]
            for nm in names:
                out.setdefault(nm, []).append(n)
        return out
    def strip(n):
        n = ast.parse(ast.unparse(n)).body[0]
        for x in ast.walk(n):
            if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and x.body and isinstance(x.body[0], ast.Expr) and isinstance(getattr(x.body[0], 'value', None), ast.Constant) and isinstance(x.body[0].value.value, str):
                x.body = x.body[1:] or [ast.Pass()]
        return ast.dump(n)
    rec = defs(root / "scripts/factory_records.py")
    print("records names:", len(rec))
    mods = ["factory", "landing", "run_state", "autopilot", "evidence", "parking", "holding"]
    same = {}; diff = {}
    for m in mods:
        d = defs(root / f"plugins/factory/scripts/{m}.py")
        for nm in sorted(set(d) & set(rec)):
            a = [strip(x) for x in rec[nm]]; b = [strip(x) for x in d[nm]]
            (same if a == b else diff).setdefault(m, []).append(nm)
    for m in mods:
        print(m, "same", len(same.get(m, [])), "diff", diff.get(m, []))
    import json
    json.dump({"same": same, "diff": diff}, open("/tmp/b495/shared.json", "w"), indent=1)
    EOF
    uv run --group dev python /tmp/b495/shared.py .
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 24ms
    records names: 339
    factory same 201 diff ['BEFORE_BUILD_ANSWERS', 'SEED_ENTRY', 'SEED_OPENED', 'URGENT_AFTER', '_terms', 'landing', 'newest_round']
    landing same 2 diff ['gate_kind', 'landed_tip', 'look_mark', 'resolved_files', 'shown_items']
    run_state same 0 diff []
    autopilot same 3 diff ['_whole']
    evidence same 0 diff ['REPLY_RE']
    parking same 0 diff ['capped_park', 'read_park']
    holding same 0 diff ['held', 'held_approves']

### Call 7

Command:
    cat > /tmp/b495/diff.py <<'EOF'
    import ast, sys, difflib
    from pathlib import Path
    root = Path(sys.argv[1])
    def src(p, name):
        t = ast.parse(p.read_text()); s = p.read_text().splitlines()
        out = []
        for n in t.body:
            nm = []
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)): nm = [n.name]
            elif isinstance(n, ast.Assign): nm = [x.id for tg in n.targets for x in ast.walk(tg) if isinstance(x, ast.Name)]
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name): nm=[n.target.id]
            if name in nm: out.append("\n".join(s[n.lineno-1:n.end_lineno]))
        return "\n".join(out)
    rec = root/"scripts/factory_records.py"
    for pair in sys.argv[2:]:
        m, name = pair.split(":")
        a = src(rec, name); b = src(root/f"plugins/factory/scripts/{m}.py", name)
        print(f"=== {m}.{name}")
        print("\n".join(difflib.unified_diff(a.splitlines(), b.splitlines(), "records", m, lineterm="", n=1)))
    EOF
    uv run --group dev python /tmp/b495/diff.py . factory:BEFORE_BUILD_ANSWERS factory:SEED_ENTRY factory:SEED_OPENED factory:URGENT_AFTER factory:_terms factory:landing factory:newest_round autopilot:_whole evidence:REPLY_RE landing:landed_tip
Exit: 0
Output:
    @@ -1,2 +1,2 @@
     def _whole(value: object) -> bool:
    -    return isinstance(value, int) and not isinstance(value, bool)
    +    return isinstance(value, int) and not isinstance(value, bool) and value > 0
    === evidence.REPLY_RE
    --- records
    +++ evidence
    @@ -1 +1 @@
    -REPLY_RE = re.compile(r"^reviews/(?:round|land)-\d+/([^/]+\.md)$")
    +REPLY_RE = re.compile(r"^(build|reviews)/(round|land|patch)-(\d+)(?:\.md|/([a-z-]+)\.md)$")
    === landing.landed_tip
    --- records
    +++ landing
    @@ -6,4 +6,4 @@
         the factory's names as its own. Pure."""
    -    if f"\n{LANDED}: " not in "\n" + body.strip():
    +    if f"\n{factory.LANDED}: " not in "\n" + body.strip():
             return False
    -    return frontmatter(intent.strip()).get("stage") == "shipped"
    +    return factory.frontmatter(intent.strip()).get("stage") == "shipped"

### Call 8

Command:
    uv run --group dev python /tmp/b495/diff.py . parking:capped_park parking:read_park holding:held holding:held_approves 2>&1 | head -120; cd plugins/factory/scripts && grep -n "^GATE_TIMEOUT\|^BEFORE_BUILD_OPTIONS\|^def build_round\|^SEED_SHOWN\|SEED_ENTRY, SEED" factory.py
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 9

Command:
    uv run --group dev python /tmp/b495/diff.py . parking:capped_park parking:read_park holding:held holding:held_approves 2>&1 | head -120; cd plugins/factory/scripts && grep -n "^GATE_TIMEOUT\|^BEFORE_BUILD_OPTIONS\|^def build_round\|^SEED_SHOWN\|SEED_ENTRY, SEED" factory.py
Exit: 0
Output:
    -    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
    -    `factory.py`'s, pinned. Never raises."""
    +    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent."""
         try:
    -        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    +        text = (folder / factory.HELD).read_text(encoding="utf-8", errors="replace")
         except OSError:
    @@ -9,4 +8,6 @@
         lines = text.splitlines()
    -    if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
    +    if not any(factory.HELD_RE.match(x) for x in lines) or any(
    +        factory.RELEASED_RE.match(x) for x in lines
    +    ):
             return None
    -    return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)
    +    return next((m.group(1) for m in map(factory.APPROVES_RE.match, lines) if m), None)
    389:BEFORE_BUILD_OPTIONS = (
    445:GATE_TIMEOUT = 30 * 60
    3181:def build_round(folder: Path) -> int:
    13693:SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader && grep -n "def sdlc_path\|def _plugin\b\|def _plugin(\|^FACTORY_ROOT\|def _load_\|spec_from_file_location\|= _load_\|^import\|^from\|^global\|^    global" plugins/factory/scripts/factory.py | head -60; echo ---; grep -n "_load_factory_records\|spec_from_file_location" scripts/*.py; echo ---; sed -n '/\[tool.ruff/,/^$/p' pyproject.toml; grep -n -A12 "^\[tool.ruff" pyproject.toml | head -40
Exit: 0
Output:
    [tool.ruff.lint]
    select = ["E", "F", "I", "UP", "B", "SIM"]

    27:[tool.ruff]
    28-line-length = 100
    29-target-version = "py311"
    30-
    31:[tool.ruff.lint]
    32-select = ["E", "F", "I", "UP", "B", "SIM"]
    33-
    34-[tool.pytest.ini_options]
    35-testpaths = ["tests"]
    36-# The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    37-# reach is written down rather than implied.
    38-markers = [
    39-  "portable: must pass on Windows too; the Windows CI job runs only these",
    40-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
    41-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
    42-  "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
    43-  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",

### Call 11

Command:
    sed -n '1,107p' plugins/factory/scripts/factory.py | grep -n "records\|copy\|copies\|sdlc_path" ; sed -n '139,170p;12755,12770p;12830,12900p;15380,15470p' plugins/factory/scripts/factory.py; sed -n '9838,9870p' scripts/sdlc.py
Exit: 0
Output:
    metrics = _load_metrics()


    def _load_factory_records():
        """`scripts/factory_records.py`, the one reader of a factory run's files, by path like
        `metrics.py`, and pure like it: nothing is bound into it. The board and close read it through
        their binding, as `sdlc.factory_records`, so a test's stand-in here reaches them too."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_factory_records", PLUGIN_DIR / "scripts" / "factory_records.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    factory_records = _load_factory_records()
    # What `folder_ignores()` asks git about, relative to a change's folder, `/`-separated (335): the
    # files core writes there and a factory run's records, so a host's rule on any part of a folder is
    # named before a change opens. Its top-level names and its folders are a plugin file's (`_ours()`).

### Call 12

Command:
    cat > /tmp/b495/an2.py <<'EOF'
    import ast, sys, json
    from pathlib import Path
    root = Path(sys.argv[1])
    S = root/"plugins/factory/scripts"
    def defs(p):
        t = ast.parse(p.read_text()); out = {}
        for n in t.body:
            names = []
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)): names=[n.name]
            elif isinstance(n, ast.Assign): names=[x.id for tg in n.targets for x in ast.walk(tg) if isinstance(x, ast.Name)]
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name): names=[n.target.id]
            for nm in names: out.setdefault(nm, []).append(n)
        return out
    class Norm(ast.NodeTransformer):
        def visit_Attribute(self, n):
            self.generic_visit(n)
            if isinstance(n.value, ast.Name) and n.value.id == "factory":
                return ast.copy_location(ast.Name(id=n.attr, ctx=n.ctx), n)
            return n
    def strip(n, norm):
        n = ast.parse(ast.unparse(n)).body[0]
        if norm: n = Norm().visit(n)
        for x in ast.walk(n):
            if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and x.body and isinstance(x.body[0], ast.Expr) and isinstance(getattr(x.body[0], 'value', None), ast.Constant) and isinstance(x.body[0].value.value, str):
                x.body = x.body[1:] or [ast.Pass()]
        return ast.dump(n)
    rec = defs(root/"scripts/factory_records.py")
    mods = ["factory","landing","run_state","autopilot","evidence","parking","holding"]
    res = {}
    for m in mods:
        d = defs(S/f"{m}.py")
        for nm in sorted(set(d)&set(rec)):
            a=[strip(x, False) for x in rec[nm]]; b=[strip(x, m!="factory") for x in d[nm]]
            res.setdefault(nm, []).append((m, a==b))
    multi = {k:v for k,v in res.items() if len(v)>1}
    print("multi:", multi)
    print("differ:", {k:v for k,v in res.items() if not all(s for _,s in v)})
    json.dump(res, open("/tmp/b495/res.json","w"))
    # dependency check: for each moved (same) record name, which record top-level names does its record def reference
    moved = {k for k,v in res.items() if all(s for _,s in v)}
    differ = set(res)-moved
    for nm in sorted(moved):
        refs = {x.id for n in rec[nm] for x in ast.walk(n) if isinstance(x, ast.Name)}
        bad = refs & differ
        if bad: print("moved", nm, "refs differing", bad)
    print("moved count", len(moved))
    EOF
    uv run --group dev python /tmp/b495/an2.py .
Exit: 0
Output:
    multi: {'_whole': [('factory', True), ('autopilot', False)]}
    differ: {'BEFORE_BUILD_ANSWERS': [('factory', False)], 'SEED_ENTRY': [('factory', False)], 'SEED_OPENED': [('factory', False)], 'URGENT_AFTER': [('factory', False)], '_terms': [('factory', False)], '_whole': [('factory', True), ('autopilot'
    moved queue_order refs differing {'URGENT_AFTER'}
    moved read_hold refs differing {'_whole'}
    moved count 209

### Call 13

Command:
    cat > /tmp/b495/tests_scan.py <<'EOF'
    import ast, sys, json, collections
    from pathlib import Path
    root = Path(sys.argv[1])
    res = json.load(open("/tmp/b495/res.json"))
    moved = {k for k,v in res.items() if all(s for _,s in v)}
    cnt = collections.Counter(); files = collections.defaultdict(set); strs = collections.Counter()
    for p in sorted((root/"tests").glob("*.py")):
        t = ast.parse(p.read_text())
        for x in ast.walk(t):
            if isinstance(x, ast.Attribute) and x.attr in moved:
                v = ast.unparse(x.value)
                cnt[v] += 1; files[v].add(p.name)
            if isinstance(x, ast.Call) and ast.unparse(x.func).endswith("setattr") and len(x.args)>=2 and isinstance(x.args[1], ast.Constant) and x.args[1].value in moved:
                strs[(ast.unparse(x.args[0]), p.name)] += 1
    for v,c in cnt.most_common(): print(c, v, sorted(files[v])[:8], len(files[v]))
    print("setattr strings:")
    for k,c in strs.most_common(): print(c, k)
    EOF
    uv run --group dev python /tmp/b495/tests_scan.py .; grep -rn "def load_factory\|factory.py\"" tests/conftest.py tests/*.py | grep -v "^.*#" | head -20
Exit: 0
Output:
    tests/in_process.py:76:SCRIPTS = frozenset({"sdlc.py", "factory.py"})
    tests/factory_helpers.py:28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/factory_helpers.py:73:    script = Path("/clone/.claude/worktrees", f"999-{slug}", "plugins/factory/scripts/factory.py")
    tests/factory_helpers.py:374:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/round_gate.py:34:    "plugins/factory/scripts/factory.py": "loaded by every factory test file",
    tests/test_board_browser.py:313:        "factory_board_browser", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_archive.py:647:        (["plugins/factory/scripts/factory.py"], {"scripts": True}),
    tests/test_archive.py:3061:        "factory_lead_pin", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_autopilot.py:3069:    causes = _a_change_editing(tmp_path, monkeypatch, "plugins/factory/scripts/factory.py")
    tests/test_autopilot.py:3071:    assert len(mine) == 1 and "plugins/factory/scripts/factory.py" in mine[0], causes
    tests/test_autopilot.py:3100:    before = (own / "scripts" / "factory.py").read_bytes()
    tests/test_autopilot.py:3105:    assert f"{RUNS_IT} plugins/factory/scripts/factory.py" in mine["why"], mine["why"]
    tests/test_autopilot.py:3109:    assert (own / "scripts" / "factory.py").read_bytes() == before
    tests/test_autopilot.py:3121:    assert code["factory/scripts/factory.py"] == hashlib.sha256(script).hexdigest()
    tests/test_autopilot.py:3135:    steps.hooks["gate"] = lambda argv, cwd: (own / "scripts" / "factory.py").write_text(
    tests/test_autopilot.py:3140:    why = "the plugin's own code changed under the run: factory/scripts/factory.py"
    tests/test_autopilot.py:3219:    assert (own / "scripts" / "factory.py").is_file()
    tests/test_decision_alternatives.py:15:    "factory_decision_alternatives", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_defaults.py:285:    path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_defaults.py:468:    path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"

### Call 14

Command:
    python3 -c "
    import json; r=json.load(open('/tmp/b495/res.json'))
    for k,v in r.items():
      for m,s in v:
        if m!='factory': print(m,k,s)
    "; grep -n "^def test_\|^RECORDS_PY\|^[A-Z_]* = " tests/test_modules.py | head -150
Exit: 0
Output:
    2283:def test_landed_tip_is_the_factorys() -> None:
    2306:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    2320:def test_the_evidence_clone_mark_is_the_factorys() -> None:
    2351:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    2383:def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    2402:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    2424:RUN = "a" * 64
    2425:HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
    2435:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2453:def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    2466:def test_held_step_names_an_approved_run() -> None:
    2520:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    2539:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    2559:def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
    2607:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    2632:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    2667:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    2683:def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    2700:def test_answer_tasks_are_the_factorys() -> None:
    2708:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:

### Call 15

Command:
    git mv scripts/factory_records.py scripts/run_records.py && git grep -l factory_records -- . ':!tests/fixtures' ':!.sdlc' > /tmp/b495/files.txt && cat /tmp/b495/files.txt | wc -l && python3 - <<'EOF'
    from pathlib import Path
    for f in Path("/tmp/b495/files.txt").read_text().split():
        p = Path(f); t = p.read_text(encoding="utf-8")
        p.write_text(t.replace("factory_records", "run_records"), encoding="utf-8", newline="\n")
    EOF
    git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md; echo "grep exit $?"; git grep -n "run_records" -- plugins docs AGENTS.md README.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 4, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    AGENTS.md:69:`upstream.py`, `metrics.py`, `indicators.py`, `factory_records.py` and the trackers are loaded by
    AGENTS.md:75:way to `factory.py`'s, as `factory.<name>`. `metrics.py`, `indicators.py` and `factory_records.py`
    AGENTS.md:77:`factory_records.py` through their binding, as `sdlc.factory_records`. `closing.py` and `landing.py`
    AGENTS.md:216:`scripts/factory_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    AGENTS.md:357:its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in the gate queue
    AGENTS.md:386:`scripts/factory_records.py` alone, under `factory.py`'s names, and no other core file names a
    AGENTS.md:513:backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a
    docs/REFERENCE.md:2504:  board in a band, each read through core's copies in `scripts/factory_records.py` and never
    plugins/factory/README.md:455:  `factory_records.py`; where they don't, the reading has changed and per-command holds need a
    plugins/factory/scripts/factory.py:1314:    history or CPU reading (366). Pure; `factory_records.py` keeps a copy, pinned."""
    plugins/factory/scripts/factory.py:2471:# The hold's record: the ids the change waits on, and when it was held. `factory_records.py`
    plugins/factory/scripts/factory.py:2476:# (`run_digest()`), and when `hold --release` spent it. `factory_records.py` copies the first and
    plugins/factory/scripts/factory.py:2886:    earlier one, a line with no `: ` skipped. Pure; `factory_records.py`'s copy is pinned to it."""
    plugins/factory/scripts/factory.py:3791:    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    plugins/factory/scripts/factory.py:4229:# `build/patch-<k>.md`. `sdlc`'s `factory_records.py` keeps copies, pinned.
    ...
    </persisted-output>

### Call 16

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    for f in Path("/tmp/b495/files.txt").read_text().split():
        p = Path(f); t = p.read_text(encoding="utf-8")
        p.write_text(t.replace("factory_records", "run_records"), encoding="utf-8", newline="\n")
    EOF
    git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md; echo "grep exit $?"; git status --short | head -60
Exit: 0
Output:
     M tests/test_folder_ignores.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_output_checks.py
     M tests/test_patch_round.py
     M tests/test_preflight.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_ship_ledger.py
     M tests/test_stalled.py
     M tests/test_status.py
     M tests/test_train.py
     M tests/test_unrun.py
     M tests/test_windows.py
    ?? .sdlc/work/495-one-record-reader/

### Call 17

Command:
    git grep -n "run_records" HEAD -- . | head; uv run --group dev pytest -q -x -n 1 tests/test_modules.py tests/test_hand_gate.py tests/test_board.py 2>&1 | tail -15
Exit: 0
Output:
    HEAD:tests/in_process.py:28:        "test_train.py::test_train_run_records_each_step",
    HEAD:tests/test_factory_agent.py:503:def test_each_agent_run_records_its_figures_and_a_resume_is_not_counted_twice(
    HEAD:tests/test_factory_decisions.py:893:def test_an_agent_run_records_closes_without_start(tmp_path, capsys, claude) -> None:
    HEAD:tests/test_train.py:2854:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    .........................................................sss.........ss. [ 40%]
    .................................s.sssssssss..s.......................s. [ 48%]
    .....................................ss.........ss.....s.........ss..... [ 56%]
    .........ss......sssssssss..s................sssss.ss..s......sss..s.... [ 64%]
    .sss..s....sss..s...sss..s..sss..s..ss..s..s............................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    .................................                                        [100%]
    829 passed, 68 skipped in 157.86s (0:02:37)

### Call 18

Command:
    grep -n "^def _\|^    return" tests/test_modules.py | sed -n '1,80p' | grep -B0 -A1 "def _load\b\|def _load(\|def _tree\|def _defined\|def _named\|def _reached\|def _source_of"; grep -n "def _load(\|def _tree(\|def _defined(\|def _named(\|def _reached(\|def _source_of(" tests/test_modules.py
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 19

Command:
    grep -n "def _load(\|def _tree(\|def _defined(\|def _named(\|def _reached(\|def _source_of(" tests/test_modules.py
Exit: 0
Output:
    380:def _tree(path: Path) -> ast.Module:
    385:def _defined(tree: ast.Module) -> set[str]:
    409:def _reached(tree: ast.AST, via: str) -> set[str]:
    420:def _named(tree: ast.AST) -> set[str]:
    425:def _load(name: str, path: Path):
    2265:def _source_of(path: Path, name: str) -> str:

### Call 20

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text(encoding="utf-8")
    t = t.replace("import re\nimport subprocess\nfrom pathlib", "import re\nimport shutil\nimport subprocess\nimport sys\nfrom pathlib", 1)
    t = t.replace('    loads it through one line on stderr."""\n', '', 1)
    t = t.replace('    before it reads its arguments, saying why in one line on stderr."""\n    import shutil\n    import sys\n\n', '    before it reads its arguments, saying why in one line on stderr."""\n', 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 21

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text(encoding="utf-8")
    t = t.replace("import re\nimport subprocess\nfrom pathlib", "import re\nimport shutil\nimport subprocess\nimport sys\nfrom pathlib", 1)
    t = t.replace('    before it reads its arguments, saying why in one line on stderr."""\n    import shutil\n    import sys\n\n', '    before it reads its arguments, saying why in one line on stderr."""\n', 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
            assert RECORDS_PY.exists(), "scripts/run_records.py is missing"
    >       assert sites == {"sdlc.py": 1, "factory.py": 1}, sites
    E       AssertionError: {'sdlc.py': 1}
    E       assert {'sdlc.py': 1} == {'sdlc.py': 1...actory.py': 1}
    tests/test_modules.py:1597: AssertionError
    >       assert done.returncode == 1, (done.returncode, done.stdout, done.stderr)
    E       AssertionError: (0, '{
    E       assert 0 == 1
    tests/test_modules.py:1659: AssertionError
    2 failed in 4.29s

### Call 22

Command:
    sed -n '12740,12760p' plugins/factory/scripts/factory.py; sed -n '1,30p;100,107p' plugins/factory/scripts/factory.py
Exit: 0
Output:
    close keep one implementation.

        uv run --script factory.py config
        uv run --script factory.py start 008 --for build
        uv run --script factory.py seed 2026-12-04-34
        uv run --script factory.py start 2026-12-04-34 --for build
        uv run --script factory.py open-seed 2026-12-04-34
        uv run --script factory.py fresh 008
        uv run --script factory.py decisions 008
        uv run --script factory.py ask 008 --answered D2,D3
        uv run --script factory.py verdicts 008 --head 1a2b3c4 --record
        uv run --script factory.py gate 008
        uv run --script factory.py check 008
    what the change needs next.

    **An upgrade to Tier 2.** A Tier 1 change found bigger than its Approach is upgraded only by the
    person's answer to a blocking decision, one that starts `upgrade to Tier 2`: `verdicts` names
    `upgrade`, then `spec` until the approved spec moves the change to `stage: build`, then `build` at
    round P, the upgraded run's first, which resumes the builder. Once only, and never back.
    """

### Call 23

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text(encoding="utf-8")
    root_line = "FACTORY_ROOT = Path(__file__).resolve().parents[1]\n"
    assert t.count(root_line) == 1
    t = t.replace(root_line, "", 1)
    start = t.index("def _plugin(root: Path) -> dict:\n")
    end = t.index("def _sdlc(\n")
    funcs = t[start:end]
    assert funcs.count("\ndef ") == 1, funcs[:200]
    t = t[:start] + t[end:]
    anchor = "\n\ndef _load_evidence():\n"
    assert t.count(anchor) == 1
    loader = '''

    def _load_run_records():
        """`run_records.py`, the one reader of a run's records (495), from the `scripts/` of the
        `sdlc` that `sdlc_path()` names: the module `sdlc.py` reads them with too, so a record is
        parsed in one place, by the rules of this factory's own version. Loaded by path, never
        imported, and pure: nothing is bound into it. Without that `sdlc` beside it, no command can
        read a record, so none runs: one line on stderr says why, and the script exits 1."""
        path, why = sdlc_path()
        if path is None:
            print(f"factory.py can't read a run's records: {why}", file=sys.stderr)
            raise SystemExit(1)
        spec = importlib.util.spec_from_file_location(
            "factory_run_records", path.parent / "run_records.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    run_records = _load_run_records()
    '''
    t = t.replace(anchor, "\n\n" + root_line + "\n\n" + funcs.rstrip("\n") + loader + anchor, 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -n '136,215p' plugins/factory/scripts/factory.py
Exit: 0
Output:
        spec.loader.exec_module(mod)
        return mod


    run_records = _load_run_records()


    def _load_evidence():
        """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
        apart so a change to it needn't reopen this whole file. Loaded by path, never imported, and
        bound to a live view of this module's globals as `factory`. Loaded here, before any other
        name, since this module reads its words while it loads (`MEND_MARKERS`); it reads nothing of
        this module's while it loads, so the names defined below reach it by the time it runs."""
        spec = importlib.util.spec_from_file_location(
            "factory_evidence", Path(__file__).resolve().parent / "evidence.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        return mod

### Call 24

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_modules.py && uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
    2 files reformatted
    2 passed in 1.86s
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 25

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E           AssertionError: factory binds ['factory'] into the module
    E           assert not {'factory'}
    E       AssertionError: factory.py can't read a run's records: no sdlc 2.0.0 beside this factory: install sdlc, which the factory depends on
    E         Traceback (most recent call last):
    E           File "<tmp>/pytest-of-<user>/pytest-3146/popen-gw0/test_the_factory_refuses_witho0/plugins/factory/scripts/factory.py", line 199, in <module>
    E             run_records = _load_run_records()
    E                           ^^^^^^^^^^^^^^^^^^^
    E           File "<tmp>/pytest-of-<user>/pytest-3146/popen-gw0/test_the_factory_refuses_witho0/plugins/factory/scripts/factory.py", line 191, in _load_run_records
    E             "factory_run_records", path.parent / "run_records.py"
    E                                    ^^^^^^^^^^^
    E         AttributeError: 'NoneType' object has no attribute 'parent'
    E
    E       assert 9 == 1
    E        +  where 9 = len(["factory.py can't read a run's records: no sdlc 2.0.0 beside this factory: install sdlc, which the factory depends on...46/popen-gw0/test_the_factory_refuses_witho0/plugins/factory/scripts/factory.py", line 191, i
    2 failed in 1.77s

### Call 26

Command:
    grep -n "^\s*\(mod\|ap\|fr\|RECORDS\) = \|^\(mod\|ap\|fr\|RECORDS\) = " tests/test_gate_queue.py tests/test_machine.py tests/test_autopilot.py tests/test_retro.py | head; grep -n "def test.*\|mod = " tests/test_gate_queue.py | grep -B1 "mod = " | head -6
Exit: 0
Output:
    tests/test_gate_queue.py:38:    mod = importlib.util.module_from_spec(spec)
    tests/test_machine.py:39:    mod = importlib.util.module_from_spec(spec)
    tests/test_machine.py:216:RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
    tests/test_machine.py:1155:RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
    tests/test_machine.py:1488:    mod = types.ModuleType("resource")
    tests/test_autopilot.py:35:ap = factory.autopilot
    tests/test_autopilot.py:204:    fr = sdlc.run_records
    tests/test_retro.py:29:    mod = importlib.util.module_from_spec(spec)
    tests/test_retro.py:3776:    fr = sdlc.run_records
    tests/test_retro.py:3831:    fr = sdlc.run_records
    38:    mod = importlib.util.module_from_spec(spec)

### Call 27

Command:
    grep -n "mod\.[a-zA-Z_]*" -o tests/test_gate_queue.py tests/test_machine.py | sort | uniq -c | sort -rn | head -20; grep -n "for mod in\|mod in (" tests/test_gate_queue.py tests/test_machine.py | head; grep -n "ap\.\(RISK_OTHER\|change_risk\|review_debt\)" tests/test_autopilot.py | head
Exit: 0
Output:
       1 tests/test_machine.py:3964:mod.take_plan
       1 tests/test_machine.py:3960:mod.take_plan
       1 tests/test_machine.py:3956:mod.take_plan
       1 tests/test_machine.py:3955:mod.take_plan
       1 tests/test_machine.py:3941:mod.take_plan
       1 tests/test_machine.py:3938:mod.take_plan
       1 tests/test_machine.py:3937:mod.take_plan
       1 tests/test_machine.py:3933:mod.take_plan
       1 tests/test_machine.py:389:mod.slot_pick
       1 tests/test_machine.py:387:mod.slot_pick
       1 tests/test_machine.py:386:mod.slot_pick
    tests/test_machine.py:183:    for mod in (factory, RECORDS):
    tests/test_machine.py:3546:    for mod in (factory, RECORDS):
    233:    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    252:    debt = ap.review_debt(state)
    256:    assert ap.review_debt(heavy)["spent"] == 1 + 10 + 3 + 2 + 1, "a weight is read"
    505:    risk = ap.change_risk({"config": _config(), "changes": changes})
    3389:    risk = ap.change_risk({"config": _config(), "changes": changes})
    3390:    assert risk["by_change"] == {"008-a": ap.RISK_OTHER}, risk
    3391:    quiet = ap.change_risk({"config": _config(), "changes": {"008-a": {"place": "landed"}}})

### Call 28

Command:
    uv run --group dev python /tmp/b495/move.py . --dry && grep "^!!" /tmp/b495/move.log; grep -c "" /tmp/b495/move.log
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 304.1s, so the command didn't run

### Call 29

Command:
    uv run --group dev python /tmp/b495/move.py . --dry && grep "^!!" /tmp/b495/move.log; grep -c "" /tmp/b495/move.log
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 30

Command:
    uv run --group dev python /tmp/b495/move.py . --dry && grep "^!!" /tmp/b495/move.log; grep -c "" /tmp/b495/move.log
Exit: 0
Output:
    215 names moved; 5 manual
    !! factory.py:445 manual: ['BEFORE_BUILD_ANSWERS']
    !! factory.py:13716 manual: ['SEED_ENTRY', 'SEED_SHOWN', 'SEED_OPENED']
    !! factory.py:445 stores BEFORE_BUILD_ANSWERS
    !! factory.py:13716 stores SEED_ENTRY
    !! factory.py:13716 stores SEED_OPENED
    400

### Call 31

Command:
    sed -n '425,447p;13712,13718p' plugins/factory/scripts/factory.py; grep -n "BEFORE_BUILD_OPTIONS\|BEFORE_BUILD_ANSWERS" plugins/factory/scripts/*.py scripts/run_records.py | head
Exit: 0
Output:
        ("done", "you did it: the build goes on to its slow gate"),
        ("not needed", "the slow gate doesn't need it: the build goes on"),
    )
    BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
    # The person's answers that take a before-build step off the landing's list (R18).
    BEFORE_BUILD_SETTLED_RE = re.compile(r"^\s*(done|not needed)\b", re.I)
    # command runs, until `open-seed`, after the yes, runs `sdlc.py new` and the setup command the
    # question named, and moves what was shown into the change it made, then removes the folder.

    SEEDS = REPORTS / "seeds"
    SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"
    # Written by `open-seed` just before it runs the setup command, so a rerun never runs it twice.
    SEED_SETUP = "setup"
    plugins/factory/scripts/factory.py:441:BEFORE_BUILD_OPTIONS = (
    plugins/factory/scripts/factory.py:445:BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
    plugins/factory/scripts/factory.py:3300:    options = [{"option": option, "notes": notes} for option, notes in BEFORE_BUILD_OPTIONS]
    plugins/factory/scripts/factory.py:4425:    (`BEFORE_BUILD_ANSWERS`): the step was done, or is needed by nothing, so the build has nothing
    plugins/factory/scripts/factory.py:4430:        and words.strip().lower() in BEFORE_BUILD_ANSWERS
    scripts/run_records.py:137:BEFORE_BUILD_ANSWERS = ("done", "not needed")
    scripts/run_records.py:1147:                and words.lower() in BEFORE_BUILD_ANSWERS):  # fmt: skip

### Call 32

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text(encoding="utf-8")
    old = '''# The options `decisions` files a before-build line with (448 R16), and their words: a line
    # answered one of them, trimmed and any case, asks the build for nothing (483).
    BEFORE_BUILD_OPTIONS = (
        ("done", "you did it: the build goes on to its slow gate"),
        ("not needed", "the slow gate doesn't need it: the build goes on"),
    )
    BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
    '''
    new = '''# The options `decisions` files a before-build line with (448 R16): the words a line answered
    # one of, trimmed and any case, asks the build for nothing (483, `BEFORE_BUILD_ANSWERS`), each
    # with its notes.
    BEFORE_BUILD_OPTIONS = tuple(
        zip(
            run_records.BEFORE_BUILD_ANSWERS,
            (
                "you did it: the build goes on to its slow gate",
                "the slow gate doesn't need it: the build goes on",
            ),
            strict=True,
        )
    )
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = 'SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"\n'
    assert t.count(old2) == 1
    t = t.replace(old2, 'SEED_SHOWN = "shown"\n')
    p.write_text(t, encoding="utf-8", newline="\n")
    m = Path("/tmp/b495/move.py"); s = m.read_text()
    s = s.replace('MANUAL = {"SEED_ENTRY", "SEED_OPENED", "BEFORE_BUILD_ANSWERS"}', 'MANUAL: set[str] = set()')
    m.write_text(s)
    EOF
    uv run --group dev python /tmp/b495/move.py . && grep "^!!" /tmp/b495/move.log; git diff --stat | tail -3
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 33

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); t = p.read_text(encoding="utf-8")
    old = '''# The options `decisions` files a before-build line with (448 R16), and their words: a line
    # answered one of them, trimmed and any case, asks the build for nothing (483).
    BEFORE_BUILD_OPTIONS = (
        ("done", "you did it: the build goes on to its slow gate"),
        ("not needed", "the slow gate doesn't need it: the build goes on"),
    )
    BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
    '''
    new = '''# The options `decisions` files a before-build line with (448 R16): the words a line answered
    # one of, trimmed and any case, asks the build for nothing (483, `BEFORE_BUILD_ANSWERS`), each
    # with its notes.
    BEFORE_BUILD_OPTIONS = tuple(
        zip(
            run_records.BEFORE_BUILD_ANSWERS,
            (
                "you did it: the build goes on to its slow gate",
                "the slow gate doesn't need it: the build goes on",
            ),
            strict=True,
        )
    )
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = 'SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"\n'
    assert t.count(old2) == 1
    t = t.replace(old2, 'SEED_SHOWN = "shown"\n')
    p.write_text(t, encoding="utf-8", newline="\n")
    m = Path("/tmp/b495/move.py"); s = m.read_text()
    s = s.replace('MANUAL = {"SEED_ENTRY", "SEED_OPENED", "BEFORE_BUILD_ANSWERS"}', 'MANUAL: set[str] = set()')
    m.write_text(s)
    EOF
    uv run --group dev python /tmp/b495/move.py . && grep "^!!" /tmp/b495/move.log; git diff --stat | tail -3
Exit: 0
Output:
    215 names moved; 0 manual
     tests/test_windows.py                |    2 +-
     tests/train_driver.py                |    6 +-
     57 files changed, 1678 insertions(+), 2706 deletions(-)

### Call 34

Command:
    uv run --group dev ruff format plugins/factory/scripts tests scripts >/dev/null; uv run --group dev ruff check plugins/factory/scripts tests scripts --output-format concise 2>&1 | tail -40
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1747:101: E501 Line too long (103 > 100)
    plugins/factory/scripts/factory.py:113:8: F401 [*] `getpass` imported but unused
    plugins/factory/scripts/factory.py:522:101: E501 Line too long (104 > 100)
    plugins/factory/scripts/factory.py:3380:101: E501 Line too long (105 > 100)
    plugins/factory/scripts/factory.py:10949:101: E501 Line too long (108 > 100)
    plugins/factory/scripts/factory.py:12559:101: E501 Line too long (104 > 100)
    plugins/factory/scripts/factory.py:12560:101: E501 Line too long (119 > 100)
    plugins/factory/scripts/factory.py:13355:101: E501 Line too long (107 > 100)
    plugins/factory/scripts/holding.py:219:101: E501 Line too long (110 > 100)
    plugins/factory/scripts/holding.py:220:101: E501 Line too long (108 > 100)
    plugins/factory/scripts/holding.py:587:101: E501 Line too long (107 > 100)
    plugins/factory/scripts/holding.py:678:101: E501 Line too long (104 > 100)
    plugins/factory/scripts/holding.py:855:101: E501 Line too long (104 > 100)
    plugins/factory/scripts/landing.py:4619:101: E501 Line too long (110 > 100)
    tests/test_modules.py:2420:101: E501 Line too long (113 > 100)
    Found 15 errors.
    [*] 1 fixable with `--fix`.
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_modules.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev ruff check --fix --select F401 plugins/factory/scripts/factory.py --output-format concise | tail -1; for spec in autopilot.py:1745:1748 factory.py:520:523 factory.py:3378:3381 factory.py:10947:10950 factory.py:12556:12561 factory.py:13353:13356 holding.py:217:221 holding.py:585:588 holding.py:676:679 holding.py:853:856 landing.py:4617:4620; do f=${spec%%:*}; r=${spec#*:}; echo "== $f $r"; sed -n "${r%%:*},${r#*:}p" plugins/factory/scripts/$f; done; sed -n '2417,2421p' tests/test_modules.py
Exit: 0
Output:
        state = release_state(root, folder, start)
        if state is None:
            why = f"{factory.run_records.HELD.as_posix()} approves no run: a plain hold asks again at start"
            return factory.emit({**out, "refusals": [why]}, 1)
    == holding.py 853:856
                    factory._vouch(root, folder, record, body)
                except OSError as e:
                    why = f"couldn't vouch for {factory.run_records.HELD.as_posix()}, so wrote nothing: {e}"
                    return factory.emit({**out, "refusals": [why]}, 1)
    == landing.py 4617:4620
                f.write(json.dumps(row) + "\n")
        except OSError as e:
            return f"couldn't record the {cause} in {factory.run_records.EJECTIONS.as_posix()}: {e.strerror or e}"
        return None
        assert records.review_debt(state) == factory.run_records.review_debt(state)
        assert records.change_risk(state) == factory.run_records.change_risk(state)
        assert (records.AUTOPILOT_STATE, records.AUTOPILOT_RUN_LOCK, records.REPORTS) == (
            factory.run_records.AUTOPILOT_STATE, factory.run_records.AUTOPILOT_RUN_LOCK, factory.run_records.REPORTS,
        )  # fmt: skip
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 36

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    S = Path("plugins/factory/scripts")
    fixes = {
    "autopilot.py": [(
    '        "debt": factory.run_records.review_debt(state), "risk": factory.run_records.change_risk(state),\n',
    '        "debt": factory.run_records.review_debt(state),\n        "risk": factory.run_records.change_risk(state),\n')],
    "factory.py": [(
    '''    {"option": run_records.RECONSIDER_KEEP, "notes": "the build stands as it is; the approach is never "
         "reconsidered"},
    ''', '''    {"option": run_records.RECONSIDER_KEEP,
         "notes": "the build stands as it is; the approach is never reconsidered"},
    '''), (
    '''        "archive": archive, "round": rnd, "reconsider": run_records.reconsider_section(text) is not None,
    ''', '''        "archive": archive, "round": rnd,
            "reconsider": run_records.reconsider_section(text) is not None,
    '''), (
    '''    (run_records.NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
    ''', '''    (run_records.NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"),
        (NO_REASON, "no-reason"),
    '''), (
    '''    run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES, Path("runs") / "builder.sessions",
        Path("runs") / "resolver.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
    ''', '''    run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
        Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
        run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
    '''), (
    '''           "to": (folder / run_records.SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
    ''', '''           "to": (folder / run_records.SPEC_DRAFT).relative_to(main).as_posix(),
               "exit": code}  # fmt: skip
    ''')],
    "holding.py": [(
    '''    for key, regex in (("since", factory.run_records.SINCE_RE), ("approves", factory.run_records.APPROVES_RE),
                           ("run", factory.RUN_RE), ("released", factory.run_records.RELEASED_RE)):  # fmt: skip
    ''', '''    for key, regex in (("since", factory.run_records.SINCE_RE),
                           ("approves", factory.run_records.APPROVES_RE), ("run", factory.RUN_RE),
                           ("released", factory.run_records.RELEASED_RE)):  # fmt: skip
    '''), (
    '''        why.append(f"{factory.run_records.HELD.as_posix()} isn't one the script wrote: the records ledger "
                       "doesn't vouch for it")  # fmt: skip
    ''', '''        why.append(f"{factory.run_records.HELD.as_posix()} isn't one the script wrote: the "
                       "records ledger doesn't vouch for it")  # fmt: skip
    '''), (
    '''        why = f"{factory.run_records.HELD.as_posix()} approves no run: a plain hold asks again at start"
    ''', '''        held = factory.run_records.HELD.as_posix()
            why = f"{held} approves no run: a plain hold asks again at start"
    '''), (
    '''                why = f"couldn't vouch for {factory.run_records.HELD.as_posix()}, so wrote nothing: {e}"
    ''', '''                held = factory.run_records.HELD.as_posix()
                    why = f"couldn't vouch for {held}, so wrote nothing: {e}"
    ''')],
    "landing.py": [(
    '''        return f"couldn't record the {cause} in {factory.run_records.EJECTIONS.as_posix()}: {e.strerror or e}"
    ''', '''        ejections = factory.run_records.EJECTIONS.as_posix()
            return f"couldn't record the {cause} in {ejections}: {e.strerror or e}"
    ''')],
    }
    for name, pairs in fixes.items():
        p = S / name; t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (name, a[:60])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts >/dev/null; uv run --group dev ruff check plugins/factory/scripts scripts --output-format concise 2>&1 | tail -5; grep -n "^\s*held = \|\bheld\b" plugins/factory/scripts/holding.py | sed -n '1,5p'
Exit: 0
Output:
    All checks passed!
    15:`runs/held.md`, its lines `HELD:` (the ids), `SINCE:` (a UTC stamp) and, for a hold whose answer
    117:    """A held question's preview opens with one `Waits on:` line for each change it waits on."""
    168:            "still opens the change (its number, worktree, issue and setup) with no spec, held "
    207:    """`runs/held.md` read whole (303): `on`, the ids it waits on; `since`; `approves`, `build`,
    215:    on = factory.run_records.held(folder)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 37

Command:
    grep -v "^tests:" /tmp/b495/move.log | wc -l; grep -v "^tests:" /tmp/b495/move.log | head -150
Exit: 0
Output:
    # never rewritten: a `train --eject`'s `reset --keep` back to an older version still reads.
    # `sdlc.py gate` appends the hand gate's line through core's copies
    # (`run_records.ledger_line()`), pinned to these by `tests/test_records_ledger.py`. It guards
    # against a write in a worktree, never one into the git common dir itself.

    # What each session the factory starts started with (454 R5): one JSON row a new session, its
    # `session`, `role`, `model`, `effort` and `model_from`, appended before `claude` runs and vouched
    # whole at each append, so a `--resume` keeps its model and effort whatever the config says now.

    # The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    # run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    # the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
    # `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
    # through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.

    # An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.

    # The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
    # to them by a test), each with the form a filed record writes instead: a change cited by a bare
    # number as that number in `<` and `>`, and another machine's home as its placeholder. A record

### Call 38

Command:
    cat > /tmp/b495/comments.py <<'EOF'
    import ast, json, subprocess, sys, re
    from pathlib import Path
    exec(open("/tmp/b495/move.py").read().split("log: list[str] = []")[0].replace("root = Path(sys.argv[1])", "root = Path('.')").replace('DRY = "--dry" in sys.argv', 'DRY=True'))
    def blocks(text):
        """name -> (comment above its top-level def, whether the def follows straight on, the next node's names)"""
        tree = ast.parse(text); lines = text.splitlines()
        out = {}
        body = tree.body
        for i, n in enumerate(body):
            first = min([n.lineno, *[d.lineno for d in getattr(n, "decorator_list", [])]]) - 1
            j = first
            while j > 0 and lines[j-1].lstrip().startswith("#"): j -= 1
            com = "\n".join(lines[j:first])
            # does the line after the node start a code line with no blank between?
            after = lines[n.end_lineno] if n.end_lineno < len(lines) else ""
            nxt = top_names(body[i+1]) if i+1 < len(body) else []
            for nm in top_names(n):
                out[nm] = (com, bool(after.strip()) and not after.lstrip().startswith("#"), nxt)
        return out
    rec = blocks(Path("scripts/run_records.py").read_text())
    stats = {"none": [], "copy": [], "own": []}
    group = []
    for mod in ["factory", *BOUND]:
        old = subprocess.run(["git", "show", f"HEAD:plugins/factory/scripts/{mod}.py"], capture_output=True, text=True).stdout
        ob = blocks(old)
        for nm in sorted(MOVED_FROM.get(mod, ())):
            fc, glued, nxt = ob.get(nm, ("", False, []))
            if not fc: continue
            rc = rec.get(nm, ("",))[0]
            kind = "none" if not rc else ("copy" if re.search(r"cop(y|ies)|pinned", rc) else "own")
            stats[kind].append((mod, nm))
            kept_next = [x for x in nxt if x not in MOVED_FROM.get(mod, ())]
            if glued and kept_next: group.append((mod, nm, kept_next))
    print({k: len(v) for k, v in stats.items()})
    print("none:", stats["none"]); print("copy:", stats["copy"])
    print("glued to a kept name:", group)
    EOF
    uv run --group dev python /tmp/b495/comments.py
Exit: 0
Output:
    {'none': 38, 'copy': 18, 'own': 31}
    none: [('factory', 'ANSWERED_RE'), ('factory', 'AUTOPILOT_STATE'), ('factory', 'BUSY_NAME'), ('factory', 'CLAUDE_SEEN'), ('factory', 'COSTS'), ('factory', 'DIRECTED_RE'), ('factory', 'ENTRY_RE'), ('factory', 'FENCE_MARK_RE'), ('factory', 'G
    copy: [('factory', 'AUTOPILOT_RUN_LOCK'), ('factory', 'BUILT_RE'), ('factory', 'DECIDED_AUTOPILOT'), ('factory', 'DEFUSE'), ('factory', 'HELD'), ('factory', 'HOLD_NAME'), ('factory', 'LANDED'), ('factory', 'OPTION_RE'), ('factory', 'PARKED'
    glued to a kept name: [('factory', 'APPROVES_RE', ['RUN_RE']), ('factory', 'AUTOPILOT_RUN_LOCK', ['AUTOPILOT_RUN_ENV']), ('factory', 'CONTROL_RE', ['UNTIL_RE']), ('factory', 'ENTRY_RE', ['ENTRY_END_RE']), ('factory', 'MENDED', ['REASK']), (

### Call 39

Command:
    cat >> /tmp/b495/comments.py <<'EOF'

    # transplant
    p = Path("scripts/run_records.py"); text = p.read_text(encoding="utf-8"); lines = text.splitlines(keepends=True)
    tree = ast.parse(text)
    where = {}
    for n in tree.body:
        for nm in top_names(n):
            where.setdefault(nm, n)
    olds = {mod: blocks(subprocess.run(["git", "show", f"HEAD:plugins/factory/scripts/{mod}.py"], capture_output=True, text=True).stdout) for mod in ["factory", *BOUND]}
    ops = []
    for kind in ("none", "copy"):
        for mod, nm in stats[kind]:
            n = where[nm]
            first = min([n.lineno, *[d.lineno for d in getattr(n, "decorator_list", [])]]) - 1
            j = first
            while j > 0 and lines[j-1].lstrip().startswith("#"): j -= 1
            ops.append((j, first, olds[mod][nm][0] + "\n", nm))
    seen = set()
    for j, first, com, nm in sorted(ops, reverse=True):
        if (j, first) in seen:  # two names under one block: the second's comment joins
            continue
        seen.add((j, first))
        lines[j:first] = [com]
    p.write_text("".join(lines), encoding="utf-8", newline="\n")
    print("transplanted", len(seen), "of", len(ops))
    EOF
    uv run --group dev python /tmp/b495/comments.py | tail -1; for n in APPROVES_RE AUTOPILOT_RUN_LOCK CONTROL_RE ENTRY_RE MENDED REPORTS RESTART_RE SPEC_DRAFT SUPERVISOR_LEDGER; do echo "== $n"; git show HEAD:plugins/factory/scripts/factory.py | grep -n -B8 -A3 "^$n = " | grep -v "^[0-9]*-$" ; done 2>&1 | head -150
Exit: 0
Output:
    10308-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    10309-    return [{"id": m.group(1), "words": m.group(2)} for m in map(DIRECTION_RE.match, lines) if m]
    10312-# Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.
    10313:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    10314-SPEC_QUESTIONS = Path("runs") / "spec-questions.md"
    10315-# A fence's opening or closing line, as CommonMark reads one: its character and its length.
    10316-FENCE_MARK_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
    == SUPERVISOR_LEDGER
    8854-# instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
    8855-# unread). It still carries the keys an older reader needs: `until` (null now; a row from before
    8856-# 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
    8857-# `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
    8858-# field; a `close` row ends one when the person says so. A line's state is read, never stored
    8859-# (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    8860-# `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s
    8861-# copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.
    8862:SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
    8863-SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"
    8864-SUPERVISOR_LOCK_WAIT = 30.0
    8865-# Where the build skill puts the person's words for `instruct`, with `Write`, in the main

### Call 40

Command:
    grep -n -i "factory_records\|cop\(y\|ies\)\|pinned\|pin it\|pins it" scripts/run_records.py | head -120; grep -c "" scripts/run_records.py
Exit: 0
Output:
    2027:    `## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned."""
    2039:    None when it has none. A copy of `factory.py`'s, pinned."""
    2252:# The factory's run files' times (`factory.py`'s `_utc_now()`), read with this copy of its format.
    2463:# Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.
    2584:# `sdlc.py gate` appends the hand gate's line through core's copies
    2585:# (`factory_records.ledger_line()`), pinned to these by `tests/test_records_ledger.py`. It guards
    2671:    A copy of `factory.py`'s `_login()`."""
    2689:    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
    2708:    a whole path: never inside a longer one. A copy of `factory.py`'s."""
    2727:    A copy of `factory.py`'s."""
    2751:    skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned
    2768:# The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
    2792:# board read through `factory_records.py`'s copies, pinned by `tests/test_gate_queue.py`.
    2917:    copy with `effective`, the level it ranks at."""
    2946:# `sdlc`'s `factory_records.py` keeps copies of these names, pinned by `tests/test_modules.py`;
    2981:    `run_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    3331:# then, read here under `factory.py`'s names, pinned by `tests/test_modules.py`.
    3344:    """A seed folder's `entry.md` as `(id, text)` pairs, in order: a copy of `factory.py`'s
    3345:    `seed_entries()`, pinned by a test."""
    3427

### Call 41

Command:
    sed -n '1,40p' scripts/run_records.py; for r in 130:136 183:187 212:217 228:232 272:279 290:296 333:338 349:353 390:395 418:423 446:450 460:464 474:478 498:503 511:516 561:566 616:621 809:815 866:871 920:924 938:942 955:959 1103:1108 1119:1122 1171:1177 1259:1263 1290:1295 1311:1315 1381:1386 1582:1587 2250:2253 2461:2464 2580:2586 2668:2672 2686:2691 2705:2709 2724:2728 2748:2753 2766:2772 2788:2793 2913:2918 2942:2948 2977:2982 3327:3332 3342:3346; do echo "== $r"; sed -n "${r%%:*},${r#*:}p" scripts/run_records.py; done
Exit: 0
Output:
    == 2977:2982
        strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
        of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
        `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
        or more as written, else None, which an older writer's hold is. `factory.py` and
        `run_records.py` hold the same source, pinned by `tests/test_modules.py`."""
        try:
    == 3327:3332
    # `/sdlc-factory:build <register id>` drafts a seed group in `.sdlc/reports/seeds/<lead>/` in the
    # main checkout before any change exists: `entry.md` (the group's entries, in order), the draft
    # `intent.md`, and for a Tier 2 the spec-writer's `runs/` records. `open-seed` writes `opened` the
    # moment the change is made, then removes the folder. The board shows each folder as a card until
    # then, read here under `factory.py`'s names, pinned by `tests/test_modules.py`.
    SEEDS = REPORTS / "seeds"
    == 3342:3346

    def seed_entries(text: str) -> list[tuple[str, str]]:
        """A seed folder's `entry.md` as `(id, text)` pairs, in order: a copy of `factory.py`'s
        `seed_entries()`, pinned by a test."""
        found: list[tuple[str, list[str]]] = []

### Call 42

Command:
    cat > /tmp/b495/reword.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py"); t = p.read_text(encoding="utf-8")
    head_end = t.index("Two readers of the ledger")
    new_head = '''"""run_records — the one reader of the files a factory run leaves in a change's folder.

    `sdlc-factory` is optional: the core never imports or runs `factory.py`, and the factory never
    imports `sdlc.py`. Both read a run's records (its decision, ledger, rounds, gate records, step and
    landing records, costs and sessions) through this one module, which ships in `sdlc` (495).
    `sdlc.py` loads it from beside itself, and `factory.py` from beside the `sdlc.py` of its own
    version that `sdlc_path()` names, so a record is parsed in one place, by one version's rules. It
    holds no copy: a record the factory adds or changes is read here alone, under one name, and
    `tests/test_modules.py` refuses a second definition of any of its names in the factory's scripts.
    The reader of a seed group's private folder, `.sdlc/reports/seeds/<lead>/`, which the board shows
    before any change exists, lives here too; nothing else in core opens one of those files its own
    way or spells its name (`tests/test_modules.py`). `status`, the hand gate and `vet` read through
    it in `sdlc.py`, and the board, close's measure step and the retrospective's `autonomy` and `spec`
    through `sdlc`'s binding, as `sdlc.run_records.<name>`; `factory.py` reads it as
    `run_records.<name>`, and the modules bound to it as `factory.run_records.<name>`.

    What lives here: each constant, regex and path that names or reads a record, and each function
    that turns a record's text, or a change folder's record files, into fields, beside core's own
    readers over them (`reading()`, `card_reading()`, `run_counts()` and the rest). What stays in
    `sdlc.py`: core's own rules over those fields (`needs_of()`, `column()`, `seen_stage()`,
    `answered()`, `decide_step()`, `FACTORY_STOP_NEEDS`), the hand gate's runner and writer, and the
    copies of what isn't a run's record (`factory.toml`'s slots and `[ui]`). A few names are defined
    both here and in a factory script for different things, or with other parameters (`_terms()`,
    `capped_park()`, `shown_items()` and the rest): `tests/test_modules.py` lists each pair in
    `KEPT_APART`, with how the two differ, and they stay apart until a change means to merge them.

    Pure, like `metrics.py`: loaded by path, once by `sdlc.py` and once by `factory.py`, with nothing
    bound into it, no subprocess and nothing done at load but defining names. It reads files on disk
    in a change folder. A record that must come from git history (close's measure step reads the
    branch, the retrospective a closed change's own commit) comes in through the caller's callables:
    `show(rel) -> str | None` reads `<folder>/<rel>`, and `listing(rel) -> str` lists every path under
    `<folder>/<rel>`, one a line, relative to the folder. The module never runs git.

    '''
    t = new_head + t[head_end:]
    R = [
    ("# copies of `autopilot.py`'s `note()` path and the line `record_calls()` writes through it,\n# `- <stamp> decided by autopilot: D<n> (<kind>): <answer>`, pinned by a test that renders one.",
     None),  # autopilot's own names: kept
    ("# `sdlc.py status` (each with its own copies of these, pinned by tests), never by the loop.",
     "# `sdlc.py status`, never by the loop."),
    ("# `sdlc`'s `factory_records.py` keeps copies of these and of `parking.read_park()`, pinned by tests.\n",
     ""),
    ("# The hold's record: the ids the change waits on, and when it was held. `factory_records.py`\n# holds a copy, pinned.",
     "# The hold's record: the ids the change waits on, and when it was held."),
    ("# The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s, pinned\n# by a test): held",
     "# The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s): held"),
    ("# The train under way, in the git common dir (`landing.py`'s, pinned by a test): core reads only",
     "# The train under way, in the git common dir (`landing.py`'s): core reads only"),
    ("# through `factory_records.py`'s copies, pinned) try each",
     "# through this module) try each"),
    ('''    """A factory reply's answer line, `(index, match)`, or None: a copy of `factory.py`'s
        `opening()`, pinned to it over a shared table of cases."""''',
     '''    """A factory reply's answer line, `(index, match)`, or None."""'''),
    ("    character dropped (299, 318). A copy of `parking.py`'s `read_park()`, pinned to it.\"\"\"",
     "    character dropped (299, 318).\"\"\""),
    ('''    """The ids `runs/held.md` says the change was held on, or None without a readable record. A
        copy of `factory.py`'s, pinned. Never raises."""''',
     '''    """The ids `runs/held.md` says the change was held on, or None without a readable record.
        Never raises."""'''),
    ('''    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
        `factory.py`'s, pinned. Never raises."""''',
     '''    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. Never
        raises."""'''),
    ("# `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s\n# copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.",
     "# `start`, the hold and the landing decide the same whatever it holds."),
    ('''    nor null, or whose `check` is neither text nor null (485 R9). A copy of `factory.py`'s,
        pinned."""''',
     '''    nor null, or whose `check` is neither text nor null (485 R9)."""'''),
    ('''    `S<n>` (485 R8). A copy of `factory.py`'s, pinned: the caller reads the closed and open
        changes."""''',
     '''    `S<n>` (485 R8). The caller reads the closed and open changes."""'''),
    ('''    """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and `AT:`:
        `factory.py`'s `read_owed()`, pinned."""''',
     '''    """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and
        `AT:`."""'''),
    ('''    """The newest round built or reviewed: a copy of `factory.py`'s `newest_round()` (and its
        `build_round()`), pinned to it by a test."""''',
     '''    """The newest round built or reviewed: one past it is the round a restart or an upgrade
        starts."""'''),
    ('''    """A look's risk, `{"severity", "breaks"}`, or None: a copy of `factory.py`'s, pinned."""''',
     '''    """A look's risk, `{"severity", "breaks"}`, or None."""'''),
    ('''    """The lines `line` continues in, from `lines`, and how many it takes: a copy of
        `factory.py`'s, pinned."""''',
     '''    """The lines `line` continues in, from `lines`, and how many it takes."""'''),
    ("# `build/patch-<k>.md`. `sdlc`'s `factory_records.py` keeps copies, pinned.",
     "# `build/patch-<k>.md`."),
    ('''    """Each line of `text` outside a fenced code block: a copy of `factory.py`'s, pinned."""''',
     '''    """Each line of `text` outside a fenced code block."""'''),
    ('''    and the first why; the first line that is neither ends it. A copy of `factory.py`'s."""''',
     '''    and the first why; the first line that is neither ends it."""'''),
    ('''    """`UNRUN`'s text as `{reply path from the folder: why}`: a copy of `factory.py`'s
        `read_unrun()`, pinned to it by a test."""''',
     '''    """`UNRUN`'s text as `{reply path from the folder: why}`."""'''),
    ("# `sdlc.py gate` appends the hand gate's line through core's copies\n# (`factory_records.ledger_line()`), pinned to these by `tests/test_records_ledger.py`. It guards",
     "# `sdlc.py gate` appends the hand gate's line through `ledger_line()`, as the factory does. It guards"),
    ('''    A copy of `factory.py`'s `_login()`."""''', None),
    ("    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is",
     "    305). The record is"),
    ('''    a whole path: never inside a longer one. A copy of `factory.py`'s."""''',
     '''    a whole path: never inside a longer one."""'''),
    ('''    resolved, is left.
        A copy of `factory.py`'s."""''',
     '''    resolved, is left."""'''),
    ("# board read through `factory_records.py`'s copies, pinned by `tests/test_gate_queue.py`.",
     "# board read through this module."),
    ('''    """`factory.py`'s `queue_order()`: the tickets in the order a freed slot goes to them, each a
        copy with `effective`, the level it ranks at."""''',
     '''    """The tickets in the order a freed slot goes to them, each a copy with `effective`, the
        level it ranks at."""'''),
    ("# `sdlc`'s `factory_records.py` keeps copies of these names, pinned by `tests/test_modules.py`;\n# `sdlc.py`'s `machine_use()` reads them for the board.",
     "# `sdlc.py`'s `machine_use()` reads them for the board."),
    ('''    or more as written, else None, which an older writer's hold is. `factory.py` and
        `run_records.py` hold the same source, pinned by `tests/test_modules.py`."""''',
     '''    or more as written, else None, which an older writer's hold is."""'''),
    ("# then, read here under `factory.py`'s names, pinned by `tests/test_modules.py`.",
     "# then."),
    ('''    """A seed folder's `entry.md` as `(id, text)` pairs, in order: a copy of `factory.py`'s
        `seed_entries()`, pinned by a test."""''',
     '''    """A seed folder's `entry.md` as `(id, text)` pairs, in order."""'''),
    ]
    for a, b in R:
        assert t.count(a) == 1, a[:70]
        if b is not None:
            t = t.replace(a, b)
    # _login: moved, so its copy line goes
    t = t.replace('''    """The login name, as pytest names its temp folder by it; None when the platform can't say.
        A copy of `factory.py`'s `_login()`."""''', '''    """The login name, as pytest names its temp folder by it; None when the platform can't say."""''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/b495/reword.py && grep -n -i "factory_records\|cop\(y\|ies\)\|pinned" scripts/run_records.py
Exit: 0
Output:
    341:# relative to the folder: core's own name, pinned to that function.
    424:    deadline`, and its retry to that deadline (229). A copy of `parking.py`'s `capped_park()`,
    425:    which takes the config the minutes come from, pinned to it."""
    466:    `HELD:` line) or the record has no `SINCE:`. Pinned to it by a test. Never raises."""
    813:    undecodable file (`open_ledger()`) or agree with a strict copy in `factory.py` keeps its own
    957:    its lines: each once, in order. A copy, pinned."""
    1173:    """The decided lines whose answer the build doesn't follow: a copy of `factory.py`'s
    1174:    `unbuilt_answers()` (456 R4), pinned by `tests/test_modules.py` over the same fixtures, but
    1261:    line that raised it: a copy of `factory.py`'s `built_after_raise()` (456 R28), pinned."""
    1292:    """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
    1293:    of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
    1584:# and `LAND_ACCEPT`, pinned by `tests/test_modules.py`.
    1988:    none is left out. Core's own reader, not a copy: `factory.py` never reads a reason back."""
    2025:    `## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned."""
    2037:    None when it has none. A copy of `factory.py`'s, pinned."""
    2250:# The factory's run files' times (`factory.py`'s `_utc_now()`), read with this copy of its format.
    2461:# Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.
    2746:    skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned
    2763:# The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
    2911:    """The tickets in the order a freed slot goes to them, each a copy with `effective`, the

### Call 43

Command:
    sed -n '2018,2040p' scripts/run_records.py; grep -n "def \w*(" scripts/run_records.py | awk -F: '$1>790 && $1<830'
Exit: 0
Output:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None
        start = [line.strip() for line in lines].index(RECONSIDER)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\n".join(lines[start:end]).rstrip()


    def reconsider_look(text: str) -> str | None:
        """The `look` reason a decision's `## Reconsider the approach` section stands for (262):
        `reconsider the approach — <its first sentence>`, or the prefix alone for an empty section;
        None when it has none. A copy of `factory.py`'s, pinned."""
        section = reconsider_section(text)
        if section is None:
            return None
    803:def builder_started(folder: Path) -> float | None:
    810:def _text_or_empty(path: Path) -> str:
    818:def specifying(folder: Path) -> bool:

### Call 44

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ("`## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned.\"\"\"",
     "`## ` heading, word for word; None when it has none.\"\"\""),
    ("    None when it has none. A copy of `factory.py`'s, pinned.\"\"\"", "    None when it has none.\"\"\""),
    ]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    git diff HEAD -M --stat -- scripts/run_records.py; uv run --group dev ruff format scripts/run_records.py; uv run --group dev ruff check scripts/run_records.py --output-format concise | tail -3
Exit: 0
Output:
     scripts/run_records.py | 3419 ++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 3419 insertions(+)
    1 file left unchanged
    scripts/run_records.py:279:101: E501 Line too long (174 > 100)
    scripts/run_records.py:2582:101: E501 Line too long (101 > 100)
    Found 2 errors.

### Call 45

Command:
    sed -n '274,284p;2578,2584p' scripts/run_records.py
Exit: 0
Output:
    # the one gated or built record its `gate` or `build` too (`landing.train_gating()`, 470).
    LAND_STEPS = (
        "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
        "review", "mend", "arbitrate", "close", "eject",
    )  # fmt: skip
    # The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s): held by another process, a train in flight is being landed; free, no loop runs it.
    TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    # The train under way, in the git common dir (`landing.py`'s): core reads only
    # whether its `order` names a change, for a landed change's deploy's way on (463).
    TRAIN_STATE = "sdlc-factory-train.json"
    # What the supervisor owes a change at `stage: build`, and since when (435): `runs/owed.md`, which
    # and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
    # and the gate slots, outside every worktree, so an agent editing the change's folder can't vouch
    # for a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are
    # never rewritten: a `train --eject`'s `reset --keep` back to an older version still reads.
    # `sdlc.py gate` appends the hand gate's line through `ledger_line()`, as the factory does. It guards
    # against a write in a worktree, never one into the git common dir itself.
    RECORDS_LEDGER = "sdlc-factory-records.jsonl"

### Call 46

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ("""# The lock a `train --run` holds in the git common dir for its whole life (`landing.py`'s): held by another process, a train in flight is being landed; free, no loop runs it.
    """, """# The lock a `train --run` (`landing.py`) holds in the git common dir for its whole life: held by
    # another process, a train in flight is being landed; free, no loop runs it.
    """),
    ("""# The train under way, in the git common dir (`landing.py`'s): core reads only
    # whether its `order` names a change, for a landed change's deploy's way on (463).
    """, """# The train under way, in the git common dir, which `landing.py` writes: core reads only whether
    # its `order` names a change, for a landed change's deploy's way on (463).
    """),
    ("""# `sdlc.py gate` appends the hand gate's line through `ledger_line()`, as the factory does. It guards
    # against a write in a worktree, never one into the git common dir itself.
    """, """# `sdlc.py gate` appends the hand gate's line through `ledger_line()`, as the factory does. It
    # guards against a write in a worktree, never one into the git common dir itself.
    """),
    ]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check scripts/run_records.py --output-format concise | tail -1
Exit: 0
Output:
    All checks passed!

### Call 47

Command:
    cd plugins/factory/scripts && for n in RUN_RE AUTOPILOT_RUN_ENV ENTRY_END_RE REASK REPORT_KINDS WORDS_RE SPEC_QUESTIONS SUPERVISOR_LOCK; do grep -n -B3 "^$n = " factory.py | head -5; echo; done; grep -n -i "run_records[^\n]*\(cop\|pin\)\|cop\(y\|ies\)[^\n]*run_records\|core's cop\|sdlc's cop\|keeps a copy\|keeps copies\|holds a copy\|its copy\|copies of" *.py | head -60
Exit: 0
Output:
    8197-
    8198-
    8199:SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"

    evidence.py:257:    """Copies of `calls`, each one's command, output and why (when it has one) through
    factory.py:405:# what a filed `[nit]` may hold, copies of `sdlc.py`'s, pinned by a test: `L` cost is an idea and
    factory.py:448:# the upgraded run's first, as a restart's round is. `sdlc.py` keeps a copy of the file's pattern.
    factory.py:868:    read then, never cached. `factory.py` keeps a copy, pinned."""
    factory.py:1200:    caller can name or remove that one line (357 R10). `sdlc.py` keeps a copy, pinned."""
    factory.py:5113:        elif attempts and (m := run_records.SCOPE_RE.match(line)):
    factory.py:5980:# `sdlc.py gate`, the gate run by hand, takes the same slots through copies of these, pinned by
    factory.py:7778:    the tree as it found it. Writes only that file, its copy of the output holding no path of
    factory.py:11889:# cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    factory.py:12575:# `Close` commits' `Sdlc-Fixes` and `Sdlc-Base` lines) with copies of its parsing, pinned to it by
    factory.py:14049:        # A git repo a server built in its copy holds read-only objects Windows won't remove.
    holding.py:36:path this code reads (`run_records.py`'s copies of `HELD` and its regexes are pinned against
    landing.py:1057:# earlier change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    landing.py:1757:# in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    parking.py:58:constant, regex and path this code reads (`run_records.py`'s copies of `PARKED` and its regexes
    run_state.py:31:(`run_records.py`'s copies are pinned against `factory.py`'s globals), `cmd_verdicts` and the

### Call 48

Command:
    sed -n '860,869p;1195,1201p;2360,2366p' factory.py; sed -n '30,40p' holding.py; sed -n '54,62p' parking.py; sed -n '26,34p' run_state.py; grep -n "run_records" landing.py autopilot.py evidence.py | grep -v "factory.run_records\.\w" | head
Exit: 0
Output:
    `hold` command's adapter in its registry.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of the park's or readiness's named entries or only code here calls it;
    anything `factory.py` or another of its modules also calls stays there. So `factory.py` keeps every
    constant, regex and path this code reads (`run_records.py`'s copies of `PARKED` and its regexes
    are pinned against `factory.py`'s globals), the clock (`_clock()`, `_stamp_time()`, `_stamp_of()`),
    and the `park` and `ready` commands' adapters in its registry.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right
    never `claude`, never a host's command.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is `loop_state` or only code here calls it; anything `factory.py` or `landing.py`
    also calls stays there. So `factory.py` keeps every constant, regex and path this code reads
    (`run_records.py`'s copies are pinned against `factory.py`'s globals), `cmd_verdicts` and the
    records it writes (`stop_text()`, `step_text()`, `read_step()`, which the board's copies follow),
    and `cmd_agent`'s task building.

### Call 49

Command:
    cd <path-to-clone>/.claude/worktrees/495-one-record-reader && git show HEAD:plugins/factory/scripts/factory.py | sed -n '8840,8862p'; grep -n "^# The supervisor\|instruct" scripts/run_records.py | head -5; grep -n -B2 -A2 "^SUPERVISOR_LEDGER" scripts/run_records.py | head
Exit: 0
Output:
    # ids it names (none, maybe), an optional `rank` (1 at the top: a focus item; none: a standing
    # instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
    # unread). It still carries the keys an older reader needs: `until` (null now; a row from before
    # 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
    # `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
    # field; a `close` row ends one when the person says so. A line's state is read, never stored
    # (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    # `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s
    # copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.
    SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
    494:# The person's instructions about the queue, across changes or before a change exists (`hold B
    499:# instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
    504:# (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    512:def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    557:def instruction_state(
    504-# (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    505-# `start`, the hold and the landing decide the same whatever it holds.
    506:SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
    507-INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
    508-INSTRUCTION_LINE_KEYS = ("id", "at", "by", "words", "names", "until", "points")

### Call 50

Command:
    for f in factory landing autopilot parking holding; do a=$(git show HEAD:plugins/factory/scripts/$f.py | grep -c "^# ------"); b=$(grep -c "^# ------" plugins/factory/scripts/$f.py); echo "$f $a $b"; done; diff <(git show HEAD:plugins/factory/scripts/factory.py | grep "^# ------") <(grep "^# ------" plugins/factory/scripts/factory.py)
Exit: 0
Output:
    factory 8 7
    landing 2 2
    autopilot 11 11
    parking 0 0
    holding 0 0
    2d1
    < # ---------------------------------------------------------------- the supervisor ledger (434)

### Call 51

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    S = Path("plugins/factory/scripts")
    p = S / "factory.py"; t = p.read_text(encoding="utf-8")
    E = [
    ("# The code is `holding.py`'s, its docstring the rules; its constants stay here, for the pins.\n\nRUN_RE = ",
     "# The code is `holding.py`'s, its docstring the rules; the hold record's names and readers are\n# `run_records`' (`HELD`, `HELD_RE`, `APPROVES_RE`, `RELEASED_RE`, `held()`).\n\n# An approving hold's digest of the run its yes approved (`run_digest()`, 303).\nRUN_RE = "),
    ("\n\nAUTOPILOT_RUN_ENV = ",
     "\n\n# What autopilot's children are told (216 R1): the file of its run lock,\n# `run_records.AUTOPILOT_RUN_LOCK`, which `autopilot --run` holds for its whole life on an open\n# descriptor, as `train --run` holds its own. `--by autopilot` is accepted only while it names this\n# repo's lock and another process holds it (`autopilot_running()`, R2), so no skill, no person and\n# no other loop can record a call as autopilot's.\nAUTOPILOT_RUN_ENV = "),
    ("\n\nENTRY_END_RE = ",
     "\n\n# Where a register entry ends, below its heading (`run_records.ENTRY_RE`): a heading at level\n# one or two; a deeper one is its own.\nENTRY_END_RE = "),
    ("\nREASK = \"reask\"\n",
     "\n# A reask's word on its line in `run_records.MENDED` (264): `<role> <round> reask` (`<role>\n# land-<n> reask` at landing), once a round, which the mends' readers skip.\nREASK = \"reask\"\n"),
    ("\nREPORT_KINDS = (",
     "\n# The two kinds of run that write under `run_records.REPORTS`, uncommitted: the eval and the\n# review.\nREPORT_KINDS = ("),
    ("\nWORDS_RE = re.compile(",
     "\n# A restart record's `WORDS:` line (its first is `run_records.RESTART_RE`'s): the person's own\n# words, when they gave any, as a ticked `R<k> (person, restart)` line in `decisions.md`, which\n# the ledger reads past.\nWORDS_RE = re.compile("),
    ("\n\nSPEC_QUESTIONS = ",
     "\n\n# Where a spec-writer's questions are filed, cut from its draft (`run_records.SPEC_DRAFT`),\n# each whole.\nSPEC_QUESTIONS = "),
    ("\n\nSUPERVISOR_LOCK = ",
     """

    # ---------------------------------------------------------------- the supervisor ledger (434)
    #
    # The person's instructions about the queue, across changes or before a change exists (`hold B
    # until we've read A`, `land A alone first`, `refactor the deploy handling`): one append-only JSON
    # line a row, in the git common dir beside the train's state, so it never rides a change's branch.
    # A `line` row holds the person's words, of any length, read from `INSTRUCTION_FILE` alone, the
    # ids it names (none, maybe), an optional `rank` (1 at the top: a focus item; none: a standing
    # instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
    # unread). It still carries the keys an older reader needs: `until` (null now; a row from before
    # 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
    # `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
    # field; a `close` row ends one when the person says so. A line's state is read, never stored
    # (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
    # `start`, the hold and the landing decide the same whatever it holds. Its name and its readers
    # are `run_records`' (`SUPERVISOR_LEDGER`, `read_instructions()`, `instruction_state()`).
    SUPERVISOR_LOCK = """),
    ]
    for a, b in E:
        assert t.count(a) == 1, a[:50]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    D = {
    "holding.py": ("""So `factory.py` keeps every constant, regex and
    path this code reads (`run_records.py`'s copies of `HELD` and its regexes are pinned against
    `factory.py`'s globals), `depends_ids()`""", """So `factory.py` keeps every constant, regex and
    path this code reads but the hold record's own names and readers, which are `run_records.py`'s
    (`HELD` and its regexes, `held()`, `held_approves()`), read as `factory.run_records.<name>`,
    `depends_ids()`"""),
    "parking.py": ("""So `factory.py` keeps every
    constant, regex and path this code reads (`run_records.py`'s copies of `PARKED` and its regexes
    are pinned against `factory.py`'s globals), the clock""", """So `factory.py` keeps every
    constant, regex and path this code reads but the park record's own names and its reader, which are
    `run_records.py`'s (`PARKED` and its regexes, `read_park()`), read as `factory.run_records.<name>`,
    the clock"""),
    "run_state.py": ("""So `factory.py` keeps every constant, regex and path this code reads
    (`run_records.py`'s copies are pinned against `factory.py`'s globals), `cmd_verdicts` and the
    records it writes (`stop_text()`, `step_text()`, `read_step()`, which the board's copies follow),""",
    """So `factory.py` keeps every constant, regex and path this code reads
    but a record's, which are `run_records.py`'s, read as `factory.run_records.<name>` (`read_step()`
    among them), `cmd_verdicts` and the records it writes (`stop_text()`, `step_text()`),"""),
    }
    for name, (a, b) in D.items():
        q = S / name; s = q.read_text(encoding="utf-8")
        assert s.count(a) == 1, name
        q.write_text(s.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts; git grep -n -i "the pins\|pinned to it\|pinned by\|, pinned" -- plugins/factory/scripts | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7009:# copies, pinned by `tests/test_hand_gate.py`.
    plugins/factory/scripts/factory.py:7405:    `(stdout, stderr)`, or None when the wait ran out. A copy of `sdlc.py`'s, pinned by a test."""
    plugins/factory/scripts/factory.py:7435:    Windows (458). A copy of `sdlc.py`'s, pinned by a test."""
    plugins/factory/scripts/factory.py:7446:    pinned by a test."""
    plugins/factory/scripts/factory.py:7937:# `sdlc.py`'s scaffold rule, copied (never imported) and pinned by `tests/test_factory_agent.py`:
    plugins/factory/scripts/factory.py:11883:# The variable that stops `sdlc.py`'s own-script handoff: a copy of its `OWN_SCRIPT_ENV`, pinned.
    plugins/factory/scripts/factory.py:11889:# `preflight` are pinned (`_sdlc(..., pinned=True)`) to this factory's own version, never the
    plugins/factory/scripts/factory.py:11894:# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    plugins/factory/scripts/factory.py:11918:# cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    plugins/factory/scripts/factory.py:11953:    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None
    plugins/factory/scripts/factory.py:12606:# `Close` commits' `Sdlc-Fixes` and `Sdlc-Base` lines) with copies of its parsing, pinned to it by
    plugins/factory/scripts/factory.py:12836:# opened. `CREATED_RE` is a copy of autopilot's, pinned by a test.
    plugins/factory/scripts/factory.py:12840:# autopilot's `NNN_HEADING_RE`, pinned by a test.
    plugins/factory/scripts/factory.py:12874:    autopilot's `seed_text()`, pinned by a test."""
    plugins/factory/scripts/landing.py:75:# pinned by a test. A change's own, never an untracked file the landing has to place (246).
    plugins/factory/scripts/landing.py:224:    order, once each. A copy of `sdlc.py`'s `cases_failures()`, pinned by a test."""
    plugins/factory/scripts/landing.py:278:    a copy of `sdlc.py`'s `conflicts_resolved()`, pinned to it by `tests/test_land.py`."""
    plugins/factory/scripts/landing.py:343:    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    plugins/factory/scripts/landing.py:1058:# names, pinned by a test.
    plugins/factory/scripts/landing.py:1154:# `sdlc.py`'s, pinned by a test with the functions below.

### Call 52

Command:
    sed -n '218,224p;6906,6913p;7003,7010p' plugins/factory/scripts/factory.py; sed -n '614,620p' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"

    # Memory pressure, which a gate waits out before it takes a free slot (237 R6, R8): read every
    # `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    # kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
    # PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
    # more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    MEMORY_POLL = 5.0
        return key.replace("\\\\", "\\")


    # The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
    # it follows: the one mark a citation may write for this change's own worktree too (300).
    # `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.
    BARE_CLONE = "<path-to-clone>"

### Call 53

Command:
    cat > /tmp/b495/prose.py <<'EOF'
    import re, sys
    from pathlib import Path
    exec(open("/tmp/b495/move.py").read().split("def target_names")[0].replace("root = Path(sys.argv[1])", "root = Path('.')").replace('DRY = "--dry" in sys.argv', 'DRY=True'))
    files = [*Path("plugins/factory/scripts").glob("*.py"), *Path("scripts").glob("*.py"), Path("AGENTS.md"), Path("docs/REFERENCE.md"), Path("plugins/factory/README.md"), Path("docs/CONTRIBUTING.md")]
    pat = re.compile(r"(?:`factory\.(\w+)(?:\(\))?`|`factory\.py`'s `(\w+)(?:\(\))?`|(?:landing|parking|holding|autopilot)(?:\.py`'s `|\.)(\w+)(?:\(\))?`)")
    for f in files:
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in pat.finditer(line):
                name = next(g for g in m.groups() if g)
                if name in MOVED:
                    print(f"{f}:{i}: {m.group(0)}")
    EOF
    uv run --group dev python /tmp/b495/prose.py
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:6: `factory.AUTOPILOT_RUN_LOCK`
    plugins/factory/scripts/autopilot.py:821: `factory.unfenced_lines()`
    plugins/factory/scripts/landing.py:354: `factory.unwrapped()`
    plugins/factory/scripts/landing.py:428: `factory.unwrapped()`
    plugins/factory/scripts/landing.py:452: `factory.unwrapped()`
    plugins/factory/scripts/landing.py:2082: `factory.READY_WAITS`
    plugins/factory/scripts/landing.py:3375: `factory.TRAIN_LOG`
    plugins/factory/scripts/landing.py:4604: `factory.EJECTIONS`
    scripts/run_records.py:3224: autopilot.py`'s `review_debt()`
    scripts/run_records.py:3238: autopilot.py`'s `change_risk()`

### Call 54

Command:
    grep -n "^def _placeholders\|^def _login\|^def _marked\|^def _through_links\|^CLONE_MARK\|^def look_risk\|^def opening\|^def held\b\|^def read_owed\|^def question_lines\|^def unfenced_lines\|^def sub_lines\|^def read_unrun\|^def queue_order\|^def seed_entries\|^def read_hold\|^def instruction_state\|^def read_instructions\|^def reconsider_section\|^def reconsider_look\|^def newest_round" plugins/factory/scripts/*.py scripts/run_records.py
Exit: 0
Output:
    scripts/run_records.py:355:def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    scripts/run_records.py:451:def held(folder: Path) -> list[str] | None:
    scripts/run_records.py:512:def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    scripts/run_records.py:557:def instruction_state(
    scripts/run_records.py:619:def read_owed(text: str) -> dict | None:
    scripts/run_records.py:869:def newest_round(folder: Path) -> int:
    scripts/run_records.py:923:def look_risk(line: str, rest: list[str]) -> dict | None:
    scripts/run_records.py:940:def question_lines(line: str, lines: list[str]) -> tuple[list[str], int]:
    scripts/run_records.py:1120:def unfenced_lines(text: str) -> Iterator[str]:
    scripts/run_records.py:1312:def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
    scripts/run_records.py:1383:def read_unrun(text: str) -> dict[str, str]:
    scripts/run_records.py:2024:def reconsider_section(text: str) -> str | None:
    scripts/run_records.py:2035:def reconsider_look(text: str) -> str | None:
    scripts/run_records.py:2543:CLONE_MARK = "<path-to-clone>"
    scripts/run_records.py:2667:def _login() -> str | None:
    scripts/run_records.py:2703:def _marked(text: str, path: Path, mark: str) -> str:
    scripts/run_records.py:2716:def _through_links(text: str, main: Path) -> str:
    scripts/run_records.py:2911:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    scripts/run_records.py:2970:def read_hold(text: str) -> dict | None:
    scripts/run_records.py:3337:def seed_entries(text: str) -> list[tuple[str, str]]:

### Call 55

Command:
    sed -n '5,7p;821p' plugins/factory/scripts/autopilot.py; for n in 354 428 452 2082 3375 4604; do sed -n "${n}p" plugins/factory/scripts/landing.py; done; sed -n '3222,3225p;3236,3239p' scripts/run_records.py
Exit: 0
Output:
    `[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop, under
    `factory.AUTOPILOT_RUN_LOCK`; `--cancel`, which writes `AUTOPILOT_CANCEL`, read between steps; and
    `--summary`, read-only. This repo lists the file in `[review] sensitive` beside `landing.py`.
        holds a `- BUILT: D<n>` line for it, outside a code fence (`factory.unfenced_lines()`, 228 R8).
        line in one pair of backticks as the bare one (`factory.unwrapped()`), as a `- RECOVER:` does
        through `factory.unwrapped()`) never one of them; and the index after the last one taken.
        the bare one, as an `- ESCALATED:` line does (`factory.unwrapped()`), and is quoted as written
        (`factory.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
        """Append `row` to the train log (`factory.TRAIN_LOG`, 308 R4) in the git common dir: a
        """One row appended to the change's `runs/ejections.jsonl` (`factory.EJECTIONS`) as a train

    def review_debt(state: dict) -> dict:
        """`autopilot.py`'s `review_debt()`: the run's review debt, the sum over its calls of each
        kind's weight, every call counted once by its kind, change and id."""

    def change_risk(state: dict) -> dict:
        """`autopilot.py`'s `change_risk()`: the run's change risk over the changes it landed, each
        one's signal kinds' weights summed, each kind once (`impact` at its weight only for a major

### Call 56

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b, n in pairs:
            assert t.count(a) == n, (path, a, t.count(a))
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("plugins/factory/scripts/autopilot.py", [
     ("`factory.AUTOPILOT_RUN_LOCK`", "`run_records.AUTOPILOT_RUN_LOCK`", 1),
     ("`factory.unfenced_lines()`", "`run_records.unfenced_lines()`", 1)])
    sub("plugins/factory/scripts/landing.py", [
     ("`factory.unwrapped()`", "`run_records.unwrapped()`", 3),
     ("`factory.READY_WAITS`", "`run_records.READY_WAITS`", 1),
     ("`factory.TRAIN_LOG`", "`run_records.TRAIN_LOG`", 1),
     ("`factory.EJECTIONS`", "`run_records.EJECTIONS`", 1)])
    sub("scripts/run_records.py", [
     ('''    """`autopilot.py`'s `review_debt()`: the run's review debt,''', '''    """The run's review debt (245),''', 1),
     ('''    """`autopilot.py`'s `change_risk()`: the run's change risk''', '''    """The run's change risk (245)''', 1),
     ("    305). The record is", "    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is", 1)])
    EOF
    uv run --group dev ruff format scripts plugins/factory/scripts > /dev/null; uv run --group dev ruff check scripts plugins/factory/scripts --output-format concise | tail -3; sed -n '3222,3226p;3236,3240p' scripts/run_records.py; grep -n "305). A copy" -A2 scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:354:101: E501 Line too long (101 > 100)
    plugins/factory/scripts/landing.py:452:101: E501 Line too long (102 > 100)
    Found 4 errors.

    def review_debt(state: dict) -> dict:
        """The run's review debt (245), the sum over its calls of each
        kind's weight, every call counted once by its kind, change and id."""
        weights = state["config"]["debt_weights"]

    def change_risk(state: dict) -> dict:
        """The run's change risk (245) over the changes it landed, each
        one's signal kinds' weights summed, each kind once (`impact` at its weight only for a major
        impact), times `pushed` when its close pushed and `stacked` when its train held more."""
    2686:    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
    2687-    committed with the change, and a machine's layout never reaches its history."""
    2688-    text = _through_links(_marked(text, main, CLONE_MARK), main)

### Call 57

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts --output-format concise; sed -n '352,356p;450,454p' plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:6:101: E501 Line too long (102 > 100)
    plugins/factory/scripts/autopilot.py:821:101: E501 Line too long (103 > 100)
    plugins/factory/scripts/landing.py:354:101: E501 Line too long (101 > 100)
    plugins/factory/scripts/landing.py:452:101: E501 Line too long (102 > 100)
    Found 4 errors.
        path or group it covers, the way back with the lines under it, `read_recover()`). An item
        wrapped onto the lines indented under it (`item_lines()`) reads as written on one line, and a
        line in one pair of backticks as the bare one (`run_records.unwrapped()`), as a `- RECOVER:` does
        (368)."""
        path = folder / "decision.md"
        indented two spaces, so a numbered list of steps is shown and committed whole. An item with
        no way back on its line or under it doesn't read. A line in one pair of backticks reads as
        the bare one, as an `- ESCALATED:` line does (`run_records.unwrapped()`), and is quoted as written
        when it doesn't read (298 R1, R2). Read by the landing's `recover`, its preview and the
        commit's `How to recover:`."""

### Call 58

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("plugins/factory/scripts/landing.py", [
    ("""    wrapped onto the lines indented under it (`item_lines()`) reads as written on one line, and a
        line in one pair of backticks as the bare one (`run_records.unwrapped()`), as a `- RECOVER:` does
        (368).""", """    wrapped onto the lines indented under it (`item_lines()`) reads as written on one line, and a
        line in one pair of backticks as the bare one (`run_records.unwrapped()`), as a `- RECOVER:`
        does (368)."""),
    ("""    the bare one, as an `- ESCALATED:` line does (`run_records.unwrapped()`), and is quoted as written
        when it doesn't read""", """    the bare one, as an `- ESCALATED:` line does (`run_records.unwrapped()`), and is quoted as
        written when it doesn't read""")])
    p = Path("plugins/factory/scripts/autopilot.py"); t = p.read_text(encoding="utf-8")
    print(repr("\n".join(t.splitlines()[3:8]))); print(repr(t.splitlines()[819:822]))
    EOF
Exit: 0
Output:
    "WAIT and writes nothing; `--begin`, which fixes the run's bounds and the base branch's\n`[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop, under\n`run_records.AUTOPILOT_RUN_LOCK`; `--cancel`, whi
    ['    builder report of a later round (`build/round-<R>.md`, R past the round its `source` names)', '    holds a `- BUILT: D<n>` line for it, outside a code fence (`run_records.unfenced_lines()`, 228 R8).', '    `hold_causes()` passes the o

### Call 59

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ("`[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop, under\n`run_records.AUTOPILOT_RUN_LOCK`; `--cancel`, which writes `AUTOPILOT_CANCEL`, read between steps; and\n`--summary`, read-only.",
     "`[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop,\nunder `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`, which writes `AUTOPILOT_CANCEL`, read between\nsteps; and `--summary`, read-only."),
    ("    holds a `- BUILT: D<n>` line for it, outside a code fence (`run_records.unfenced_lines()`, 228 R8).",
     "    holds a `- BUILT: D<n>` line for it, outside a code fence (`run_records.unfenced_lines()`,\n    228 R8)."),
    ]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    p = Path("scripts/run_records.py"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ('''    """The run's review debt (245), the sum over its calls of each
        kind's weight, every call counted once by its kind, change and id."""''',
     '''    """The run's review debt (245), the sum over its calls of each kind's weight, every call
        counted once by its kind, change and id."""'''),
    ('''    """The run's change risk (245) over the changes it landed, each
        one's signal kinds' weights summed, each kind once (`impact` at its weight only for a major
        impact), times''', '''    """The run's change risk (245) over the changes it landed, each one's signal kinds' weights
        summed, each kind once (`impact` at its weight only for a major impact), times'''),
    ]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check scripts plugins/factory/scripts --output-format concise | tail -2; sed -n '3236,3241p' scripts/run_records.py
Exit: 0
Output:
    scripts/run_records.py:3239:101: E501 Line too long (156 > 100)
    Found 2 errors.

    def change_risk(state: dict) -> dict:
        """The run's change risk (245) over the changes it landed, each one's signal kinds' weights
        summed, each kind once (`impact` at its weight only for a major impact), times `pushed` when its close pushed and `stacked` when its train held more."""
        weights = state["config"]["risk_weights"]
        by_change = {}

### Call 60

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py"); t = p.read_text(encoding="utf-8")
    a = "    summed, each kind once (`impact` at its weight only for a major impact), times `pushed` when its close pushed and `stacked` when its train held more.\"\"\""
    b = "    summed, each kind once (`impact` at its weight only for a major impact), times `pushed` when\n    its close pushed and `stacked` when its train held more.\"\"\""
    assert t.count(a) == 1; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check scripts plugins/factory/scripts --output-format concise
Exit: 1
Output:
    plugins/factory/scripts/autopilot.py:7:101: E501 Line too long (104 > 100)
    Found 1 error.

### Call 61

Command:
    sed -n '4,9p' plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    WAIT and writes nothing; `--begin`, which fixes the run's bounds and the base branch's
    `[autopilot]` in `AUTOPILOT_STATE`, in the git common dir, never in a tree; `--run`, the loop,
    under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`, which writes `AUTOPILOT_CANCEL`, read between
    steps; and `--summary`, read-only. This repo lists the file in `[review] sensitive` beside `landing.py`.

    The loop is this script, never an agent. Each judgment goes to a fresh agent session with no

### Call 62

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py 2>&1 | grep -E "^FAILED|passed|failed" | head -60
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_park_and_readiness_live_in_parking - A...
    FAILED tests/test_modules.py::test_the_hold_lives_in_holding - AssertionError...
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[] - AssertionEr...
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: 2 of 2 commands refused for room\n]
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: 1 of 2\nreviews/land-2/test.md: 3 of 3: and more\n\nno separator\n]
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: old\nreviews/round-1/code.md: new\r\n]
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[]
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[not json\n[1]\n{"kind": "line", "id": "S1"}\n]
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"], "until": "said", "points": ["hold:8"]}\n{"kind": "line", "id": "S2", "at": "a"
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"], "until": "said", "points": []}\n{"kind": "line", "id": "S2", "at": "a", "by":
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "one\\n  two", "names": [], "until": null, "points": [], "rank": null, "check": null}\n{"kind": "li
    FAILED tests/test_modules.py::test_the_instruction_readers_are_the_factorys[{"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 1}\n{"kind": "set", "id": "S2", "at": "b", "by": "person", "check": "c"}\n]
    FAILED tests/test_modules.py::test_every_shared_name_is_the_factorys - Assert...
    FAILED tests/test_modules.py::test_the_park_records_names_stay_pinned - Asser...
    FAILED tests/test_modules.py::test_the_hold_records_names_stay_pinned - Asser...
    FAILED tests/test_modules.py::test_the_stall_records_names_stay_pinned - Asse...
    FAILED tests/test_modules.py::test_the_machine_records_names_stay_pinned - As...
    FAILED tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
    FAILED tests/test_modules.py::test_landed_tip_is_the_factorys - AssertionErro...
    25 failed, 153 passed in 26.07s

### Call 63

Command:
    grep -n "factory\.run_records\.\|factory_records_test" tests/test_modules.py | head -80; uv run --group dev pytest -q -n 1 tests/test_modules.py -k "lives_in" 2>&1 | grep -E "^E  " | head -20
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 64

Command:
    grep -n "factory\.run_records\.\|factory_records_test" tests/test_modules.py | head -80; uv run --group dev pytest -q -n 1 tests/test_modules.py -k "lives_in" 2>&1 | grep -E "^E  " | head -20
Exit: 0
Output:
    2755:    assert records.BEFORE_BUILD_TEXT == factory.run_records.BEFORE_BUILD_TEXT
    2756:    assert records.BEFORE_BUILD_ANSWERS == factory.run_records.BEFORE_BUILD_ANSWERS
    2778:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2786:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2796:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2816:            factory.run_records.unfenced_lines(text)
    E       AssertionError: landing.py lacks ['TRAIN_RUN_LOCK', 'TRAIN_STATE']
    E       assert not {'TRAIN_RUN_LOCK', 'TRAIN_STATE'}
    E       AssertionError: autopilot.py lacks ['change_risk', 'review_debt']
    E       assert not {'change_risk', 'review_debt'}
    E       AssertionError: parking.py lacks ['read_park']
    E       assert not {'read_park'}
    E       AssertionError: holding.py lacks ['held', 'held_approves']
    E       assert not {'held', 'held_approves'}
    E       AssertionError: landing.py lacks ['TRAIN_RUN_LOCK', 'TRAIN_STATE']
    E       assert not {'TRAIN_RUN_LOCK', 'TRAIN_STATE'}
    E       AssertionError: factory.py no longer defines ['STOPPED', 'read_step']
    E       assert not {'STOPPED', 'read_step'}
    E       AssertionError: holding.py lacks ['held', 'held_approves']
    E       assert not {'held', 'held_approves'}

### Call 65

Command:
    grep -n "^def gate_kind\|^def look_mark\|^def resolved_files\|^def shown_items\|^def _terms\|^def _whole\|^def capped_park\|^REPLY_RE\|^def landing\|^landing = \|^def frontmatter" scripts/run_records.py plugins/factory/scripts/*.py; grep -n "_comparable\|_shape(\|DECISIONS\b\|SUB_LINES\|INSTRUCTION_TEXTS\|_source_of(" tests/test_modules.py | grep -v "^.*def " | head -30
Exit: 0
Output:
    1979:        if not name.startswith("__") and _comparable(getattr(records, name))
    1984:    assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
    1986:        name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
    1999:        if not name.startswith("__") and _comparable(getattr(records, name))
    2014:        if not name.startswith("__") and _comparable(getattr(records, name))
    2029:        if not name.startswith("__") and _comparable(getattr(records, name))
    2061:        if not name.startswith("__") and _comparable(getattr(records, name))
    2067:        assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    2071:        assert _source_of(RECORDS_PY, name) == _source_of(FACTORY_PY, name), name
    2100:        assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name
    2105:DECISIONS = [
    2115:SUB_LINES = [
    2124:@pytest.mark.parametrize("lines", SUB_LINES)
    2132:@pytest.mark.parametrize("text", DECISIONS)
    2276:LOOK_DECISIONS = [
    2288:@pytest.mark.parametrize("text", LOOK_DECISIONS)
    2333:        assert _source_of(SDLC_PY, name) == _source_of(FACTORY_PY, name), name
    2341:    theirs = _source_of(LANDING_PY, "landed_tip").replace("factory.", "")
    2342:    assert _source_of(RECORDS_PY, "landed_tip") == theirs
    2343:    assert _source_of(RECORDS_PY, "frontmatter") == _source_of(FACTORY_PY, "frontmatter")

### Call 66

Command:
    cat > /tmp/b495/tm.py <<'EOF'
    import ast
    from pathlib import Path
    p = Path("tests/test_modules.py"); text = p.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    tree = ast.parse(text)
    GO = {"test_read_unrun_is_the_factorys", "INSTRUCTION_TEXTS", "test_the_instruction_readers_are_the_factorys",
          "_comparable", "_shape", "test_every_shared_name_is_the_factorys",
          "test_the_park_records_names_stay_pinned", "test_the_hold_records_names_stay_pinned",
          "test_the_stall_records_names_stay_pinned", "test_the_machine_records_names_stay_pinned",
          "test_the_ready_wait_records_names_stay_pinned", "DECISIONS", "SUB_LINES",
          "test_sub_lines_is_the_factorys", "test_reconsider_section_is_the_factorys",
          "test_both_park_readers_read_a_record_alike"}
    dead = set()
    for n in tree.body:
        names = [n.name] if hasattr(n, "name") else [t.id for t in getattr(n, "targets", []) if isinstance(t, ast.Name)]
        if not set(names) & GO:
            continue
        GO -= set(names)
        first = min([n.lineno, *[d.lineno for d in getattr(n, "decorator_list", [])]]) - 1
        while first > 0 and lines[first - 1].lstrip().startswith("#"):
            first -= 1
        dead.update(range(first, n.end_lineno))
    assert not GO, GO
    text = "".join(l for i, l in enumerate(lines) if i not in dead)
    R = [
    ('    "TRAIN_STATE",\n    "TRAIN_RUN_LOCK",\n    "TRAIN_CANCEL",', '    "TRAIN_CANCEL",'),
    ('    "review_debt",\n    "change_risk",\n    "hold_causes",', '    "hold_causes",'),
    ('"park_fields", "park_text", "read_park", "capped_park",', '"park_fields", "park_text", "capped_park",'),
    ('    "held", "held_record", "held_approves", "held_question",', '    "held_record", "held_question",'),
    ("# 171 R7: `verdicts` and the records it writes, which the board's copies follow, stay.",
     "# 171 R7: `verdicts` and the records it writes stay; their readers are `run_records.py`'s (495)."),
    ('    "step_text",\n    "read_step",\n    "_record_step",\n    "STOPPED",\n}', '    "step_text",\n    "_record_step",\n}'),
    ("""    and the records it writes, which the board's copies are pinned to, stay in `factory.py`.\"\"\"""",
     """    and the records it writes stay in `factory.py`.\"\"\""""),
    ]
    for which in ("park", "hold", "run's reading uses"):
        pass
    R += [
    ("""    \"\"\"293 R4: every constant, regex and path the park reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `run_records.py`'s copies; the module's
        one top-level assignment is its binding.\"\"\"""",
     """    \"\"\"293 R4: every constant, regex and path the park reads stays in `factory.py`, or, the
        park record's own, in `run_records.py` (495); the module's one top-level assignment is its
        binding.\"\"\""""),
    ("""    \"\"\"338 R4: every constant, regex and path the hold reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `run_records.py`'s copies; the module's
        one top-level assignment is its binding.\"\"\"""",
     """    \"\"\"338 R4: every constant, regex and path the hold reads stays in `factory.py`, or, the
        hold record's own, in `run_records.py` (495); the module's one top-level assignment is its
        binding.\"\"\""""),
    ("""    \"\"\"171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `run_records.py`'s copies; the module's
        one top-level assignment is its binding.\"\"\"""",
     """    \"\"\"171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
        record's, in `run_records.py` (495); the module's one top-level assignment is its binding.\"\"\""""),
    # the seed reader: the module's seed_entries() is the factory's own now
    ("""    on a folder's ids, tier and, where the draft has its heading, title; and both split
        `entry.md` alike (`seed_entries()`).\"\"\"""",
     """    on a folder's ids, tier and, where the draft has its heading, title.\"\"\""""),
    ("        assert records.seed_entries(entry) == factory.run_records.seed_entries(entry), lead\n", ""),
    ("        if draft is not None and factory.run_records.DRAFT_TITLE_RE.search(draft):",
     "        if draft is not None and records.DRAFT_TITLE_RE.search(draft):"),
    ("        factory.run_records.HAND_GATE,\n        factory.run_records.LAND_ACCEPT,",
     "        records.HAND_GATE,\n        records.LAND_ACCEPT,"),
    ("    ledger = tmp_path / factory.run_records.RECORDS_LEDGER\n", "    ledger = tmp_path / records.RECORDS_LEDGER\n"),
    ("""    for read in (records.read_park, factory.run_records.read_park):
            park = read(PARK_RECORDS[-1])
            assert (park["resource"], park["holder"]) == ("db[2J", "31mh"), read.__module__
            assert park["notes"] == ["busy[2J until noon"], read.__module__""",
     """    park = records.read_park(PARK_RECORDS[-1])
        assert (park["resource"], park["holder"]) == ("db[2J", "31mh")
        assert park["notes"] == ["busy[2J until noon"]"""),
    ("""    terminal, so neither reader keeps a C0 or C1 control character in its resource or holder,
        nor in its notes (318, 2026-12-07-34).\"\"\"
        records = _load("run_records_park_control", RECORDS_PY)
        factory = _load("factory_park_control", FACTORY_PY)
    """, """    terminal, so the reader keeps no C0 or C1 control character in its resource or holder, nor
        in its notes (318, 2026-12-07-34).\"\"\"
        records = _load("run_records_park_control", RECORDS_PY)
    """),
    ("""    \"\"\"465 R14: core's `reasons()` (with each look's risk and the reconsider kind),
        `shown_items()`, `look_risk()` and `question_lines()` read every shape as `factory.py`'s
        do; `approver_line()`""", """    \"\"\"465 R14: core's `reasons()` (with each look's risk and the reconsider kind) and
        `shown_items()` read every shape as `factory.py`'s do; `approver_line()`"""),
    ("""    for i, line in enumerate(lines):
            assert records.look_risk(line, lines[i + 1 :]) == factory.run_records.look_risk(
                line, lines[i + 1 :]
            )
            assert records.question_lines(line, lines[i + 1 :]) == factory.run_records.question_lines(
                line, lines[i + 1 :]
            )
    """, ""),
    ("""    assert records.look_mark("x", factory.run_records.LOOK_ACCEPTED) == "accepted\"""",
     """    assert records.look_mark("x", records.LOOK_ACCEPTED) == "accepted\""""),
    ("""    assert records.RECONSIDER_KEEP == factory.run_records.RECONSIDER_KEEP\n""", ""),
    ("""    \"\"\"245 R13: the board's budgets and dollars are autopilot's own: `run_records`' copies of
        `review_debt()` and `change_risk()` give what `autopilot.py`'s give on the same state, and
        `cost()` summed over the run's folder and its changes' is `run_usd()`.\"\"\"""",
     """    \"\"\"245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
        and its changes' is `run_usd()`.\"\"\""""),
    ("""    state = _band_states()[n]
        assert records.review_debt(state) == factory.run_records.review_debt(state)
        assert records.change_risk(state) == factory.run_records.change_risk(state)
        assert (records.AUTOPILOT_STATE, records.AUTOPILOT_RUN_LOCK, records.REPORTS) == (
            factory.run_records.AUTOPILOT_STATE, factory.run_records.AUTOPILOT_RUN_LOCK, factory.run_records.REPORTS,
        )  # fmt: skip
    """, """    state = _band_states()[n]
        assert records.review_debt(state)["spent"] >= 0 and records.change_risk(state) is not None
    """),
    ("""    \"\"\"291 R11: core's `HELD` is the factory's path, and both `held()` readers read a record
        alike, a missing one included.\"\"\"
        records = _load("run_records_held", RECORDS_PY)
        factory = _load("factory_held", FACTORY_PY)
        assert records.HELD == factory.run_records.HELD and records.HELD.as_posix() == "runs/held.md"
        assert records.held(tmp_path) is None and factory.run_records.held(tmp_path) is None
        (tmp_path / "runs").mkdir()
        (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        assert records.held(tmp_path) == factory.run_records.held(tmp_path)
        # 303 R9: what an unspent hold approves, read alike.
        assert records.held_approves(tmp_path) == factory.run_records.held_approves(tmp_path)
        want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
        assert factory.run_records.held_approves(tmp_path) == want, text""",
     """    \"\"\"291 R11: `HELD` is `runs/held.md`, and `held()` reads none with no record; 303 R9: what an
        unspent hold approves.\"\"\"
        records = _load("run_records_held", RECORDS_PY)
        assert records.HELD.as_posix() == "runs/held.md"
        assert records.held(tmp_path) is None and records.held_approves(tmp_path) is None
        (tmp_path / "runs").mkdir()
        (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        want = {2: None, 6: "build", 7: "spec"}.get(HELD_TEXTS.index(text))
        assert records.held_approves(tmp_path) == want, text"""),
    ("""    the person's own words as changed, with the records ledger and without; the prefix and the
        options are copies pinned to the factory's by name.\"\"\"""",
     """    the person's own words as changed, with the records ledger and without; the factory offers
        the answers the module reads as settled.\"\"\""""),
    ("""    assert records.BEFORE_BUILD_TEXT == factory.run_records.BEFORE_BUILD_TEXT
        assert records.BEFORE_BUILD_ANSWERS == factory.run_records.BEFORE_BUILD_ANSWERS""",
     """    assert tuple(option for option, _ in factory.BEFORE_BUILD_OPTIONS) == (
            records.BEFORE_BUILD_ANSWERS
        )"""),
    ("""    `patch_state()`, and with no ledger reads no patch round; and `unfenced_lines()` is the
        factory's on every fence case.\"\"\"""", """    `patch_state()`, and with no ledger reads no patch round.\"\"\""""),
    ("""
        cases = ["a\\n```\\nb\\n```\\nc", "~~~~\\nx\\n~~~\\ny\\n~~~~\\nz", "```text\\nnever closed", "``` `x`\\nk"]
        for text in cases:
            assert list(records.unfenced_lines(text)) == list(
                factory.run_records.unfenced_lines(text)
            ), text
    """, "\n"),
    ]
    for a, b in R:
        assert text.count(a) == 1, a[:80]
        text = text.replace(a, b)
    p.write_text(text, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/b495/tm.py && grep -n "factory\.run_records\." tests/test_modules.py
Exit: 0
Output:
    1633:    assert mine == Path(factory.run_records.__file__).resolve() == RECORDS_PY.resolve()
    2058:    assert records.LANDED == factory.run_records.LANDED
    2061:        (f"Draft back\n\n{factory.run_records.LANDED}: by=person\n", shipped, True),
    2062:        (f"Draft back\n\n{factory.run_records.LANDED}: by=auto", shipped, True),
    2064:        (f"Draft back\n\n{factory.run_records.LANDED}: by=person\n", built, False),
    2066:            f"Draft back\n\n{factory.run_records.LANDED}: by=person\n",
    2072:            records.landed_tip(body, intent) is factory.run_records.landed_tip(body, intent) is want
    2095:    assert factory.evidence.BARE_CLONE == factory.run_records.CLONE_MARK
    2438:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2455:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2481:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2489:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    2499:    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER

### Call 67

Command:
    uv run --group dev python - <<'EOF'
    import ast
    from pathlib import Path
    p = Path("tests/test_modules.py"); text = p.read_text(encoding="utf-8")
    tree = ast.parse(text); lines = text.splitlines(keepends=True)
    fn = next(n for n in tree.body if getattr(n, "name", "") == "test_landed_tip_is_the_factorys")
    new = '''def test_landed_tip_reads_a_put_back_tip() -> None:
        """487: a change a stopped train put back reads as landed by its tip: a body with a
        `Sdlc-Landed:` line over an intent at `stage: shipped`, the one rule core and the train read."""
        records = _load("run_records_landed", RECORDS_PY)
        landed = records.LANDED
        shipped, built = "---\\nid: 033\\nstage: shipped\\n---\\n", "---\\nstage: build\\n---\\n"
        for body, intent, want in [
            (f"Draft back\\n\\n{landed}: by=person\\n", shipped, True),
            (f"Draft back\\n\\n{landed}: by=auto", shipped, True),
            ("Draft back\\n\\nSdlc-Findings: 0\\n", shipped, False),  # shipped by hand
            (f"Draft back\\n\\n{landed}: by=person\\n", built, False),
            (f"Draft back\\n\\n{landed}: by=person\\n", "", False),  # no intent at the tip
        ]:
            assert records.landed_tip(body, intent) is want, (body, intent)
    '''
    text = "".join(lines[: fn.lineno - 1]) + new + "".join(lines[fn.end_lineno :])
    a = '''@pytest.mark.parametrize("n", range(3))
    def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:'''
    b = '''def test_the_bands_figures_are_autopilots(tmp_path) -> None:'''
    assert text.count(a) == 1; text = text.replace(a, b)
    a = '''    state = _band_states()[n]
        assert records.review_debt(state)["spent"] >= 0 and records.change_risk(state) is not None
    '''
    assert text.count(a) == 1; text = text.replace(a, "")
    p.write_text(text, encoding="utf-8", newline="\n")
    EOF
    grep -n "_band_states\|records = _load(\"run_records_band\"\|factory = _load(\"factory_band_theirs\"" tests/*.py
Exit: 0
Output:
    tests/test_modules.py:2086:def _band_states() -> list[dict]:
    tests/test_modules.py:2112:    records = _load("run_records_band", RECORDS_PY)
    tests/test_modules.py:2113:    factory = _load("factory_band_theirs", FACTORY_PY)

### Call 68

Command:
    uv run --group dev python - <<'EOF'
    import ast
    from pathlib import Path
    p = Path("tests/test_modules.py"); text = p.read_text(encoding="utf-8")
    tree = ast.parse(text); lines = text.splitlines(keepends=True)
    fn = next(n for n in tree.body if getattr(n, "name", "") == "_band_states")
    text = "".join(lines[: fn.lineno - 1]) + "".join(lines[fn.end_lineno :])
    p.write_text(text, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_modules.py >/dev/null; uv run --group dev ruff check tests/test_modules.py --output-format concise | tail -5
Exit: 0
Output:
    tests/test_modules.py:1980:101: E501 Line too long (146 > 100)
    Found 1 error.
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 69

Command:
    sed -n '1975,1983p' tests/test_modules.py
Exit: 0
Output:
    @pytest.mark.parametrize("text", LOOK_DECISIONS)
    def test_look_readers_are_the_factorys(tmp_path, text) -> None:
        """465 R14: core's `reasons()` (with each look's risk and the reconsider kind) and
        `shown_items()` read every shape as `factory.py`'s do; `approver_line()` is the factory's `is_reconsider()` for a blocking line; `look_mark()`
        reads the factory's look answers."""
        records = _load("run_records_looks", RECORDS_PY)
        factory = _load("factory_looks_theirs", FACTORY_PY)

### Call 70

Command:
    uv run --group dev ruff format tests/test_modules.py >/dev/null; uv run --group dev ruff check tests/test_modules.py --output-format concise | tail -5; uv run --group dev pytest -q -n 1 tests/test_modules.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -40
Exit: 0
Output:
    All checks passed!
    148 passed in 26.03s

### Call 71

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495 > /tmp/b495/check1.log 2>&1; echo "exit $?"; tail -5 /tmp/b495/check1.log; grep -E "^FAILED|^ERROR" /tmp/b495/check1.log | wc -l
Exit: 0
Output:
    exit 1
    FAILED tests/test_gate_queue.py::test_a_ticket_without_a_cause_still_reads[factory]
    FAILED tests/test_hand_gate.py::test_the_copies_are_the_factorys - AttributeE...
    FAILED tests/test_board.py::test_the_factory_parsing_is_a_pinned_copy - Attri...
    FAILED tests/test_board.py::test_the_step_record_is_a_pinned_copy - Attribute...
    59 failed, 7323 passed, 69 skipped in 417.99s (0:06:57)
          59

### Call 72

Command:
    grep -E "^FAILED|^ERROR" /tmp/b495/check1.log | sed 's/ - .*//' | sort | uniq | head -70; grep -E "^E  .*(AttributeError|NameError)" /tmp/b495/check1.log | sort | uniq -c | sort -rn | head -30
Exit: 0
Output:
    FAILED tests/test_machine.py::test_the_weight_copies_are_the_factorys[64]
    FAILED tests/test_metrics.py::test_sdlcs_copies_of_the_factorys_patterns_match_its_own
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_ticks_exactly_as_the_landing_does
      16 E           AttributeError: module 'factory_under_test' has no attribute 'TICKET_NAME'
      14 E       AttributeError: module 'factory_under_test' has no attribute 'read_ticket'
       5 E       AttributeError: module 'factory_under_test' has no attribute 'step_weight'
       4 E       AttributeError: module 'factory_under_test' has no attribute 'take_plan'
       4 E           AttributeError: module 'factory_under_test' has no attribute 'TICKET_KINDS'
       2 E       AttributeError: module 'factory_under_test' has no attribute 'gate_turns'
       2 E           AttributeError: module 'factory_under_test' has no attribute 'take_plan'
       1 E       AttributeError: module 'factory_under_test' has no attribute 'URGENT_AFTER'
       1 E       AttributeError: module 'factory_under_test' has no attribute 'queue_order'
       1 E           AttributeError: module 'factory_under_test' has no attribute 'read_ticket'
       1 E           AttributeError: module 'factory_under_test' has no attribute 'read_hold'
       1 E           AttributeError: module 'factory_patterns' has no attribute 'VERDICT_RE'
       1 E           AttributeError: module 'factory_hand_gate' has no attribute 'ATTEMPT_VERDICT_RE'
       1 E           AttributeError: module 'factory_board_pins' has no attribute 'VERDICT_RE'
       1 E           AttributeError: module 'factory_board_pins' has no attribute 'STEP_RE'
       1 E           AttributeError: module 'factory_board_pins' has no attribute 'MOVES_RE'
       1 E               AttributeError: module 'factory_under_test' has no attribute 'step_weight'

### Call 73

Command:
    sed -n '20,60p' tests/test_gate_queue.py; grep -n "factory\b\|RECORDS\|param" tests/test_gate_queue.py | sed -n '1,60p'
Exit: 0
Output:
    305:    monkeypatch.setattr(factory, "_short_of_memory", boom)
    306:    with pytest.raises(RuntimeError), factory.machine_slots(root, factory.machine_of(1), NAME):
    344:@pytest.mark.parametrize(
    360:    monkeypatch.setattr(factory, "machine_slots", slot)
    362:        monkeypatch.setattr(factory, "land_round", lambda folder: 1)
    363:        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
    364:        monkeypatch.setattr(factory, "_record_land", lambda *a: None)
    367:            factory.cmd_check(root, "008")
    369:            factory.cmd_gate(root, "008", how.startswith("land"), build=how == "land-build")
    401:    assert factory.gate_dependents(root, NAME) == 4
    402:    assert factory.gate_dependents(root, "010-waits") == 0
    412:    assert factory.gate_dependents(root, NAME) == 1
    422:    dead = common / factory.run_records.TICKET_NAME.format("1-deadbeef")
    424:    (common / factory.run_records.TICKET_LOCK.format("1-deadbeef")).write_text("", encoding="utf-8")
    425:    with factory.machine_slots(root, factory.machine_of(1), NAME) as (slot, waited):
    435:    with factory.machine_slots(root, factory.machine_of(1), NAME, "gate", "land") as (
    449:    monkeypatch.setattr(factory, "SLOT_WAIT", 2.0)
    450:    monkeypatch.setattr(factory, "MEMORY_POLL", 0.1)
    451:    monkeypatch.setattr(factory, "memory_pressure", lambda: True)
    456:            with factory.machine_slots(root, factory.machine_of(1), NAME, "gate", "land"):

### Call 74

Command:
    sed -n '1,12p;76,168p' tests/test_gate_queue.py
Exit: 0
Output:
        assert records.read_ticket(text) == factory.run_records.read_ticket(text)
        assert records.read_urgent(text) == factory.run_records.read_urgent(text)
        urgent = '{"changes": {"008-x": "2026-12-07T10:00:00Z", "9": "x"}}'
        assert records.read_urgent(urgent) == factory.run_records.read_urgent(urgent) == {"008-x", "9"}
        assert records.queue_order(TABLE, URGENT, NOW) == factory.run_records.queue_order(
            TABLE, URGENT, NOW
        )


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    @pytest.mark.parametrize(("extra", "turn"), [
        (', "turn": false', False), (', "turn": true', True), (', "turn": "no"', True),
        (', "turn": 0', True), ("", True),
    ])  # fmt: skip
    def test_a_ticket_needs_a_turn_unless_it_says_false(mod, extra, turn) -> None:
        """370 R1: a ticket needs a gate's turn unless it holds the JSON boolean `false`: a missing
        field, an older writer's or the hand gate's, and any other value need one."""
        text = f'{{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1{extra}}}'
        assert mod.read_ticket(text)["turn"] is turn

### Call 75

Command:
    grep -n "parametrize(\"mod\"\|for mod in\|RECORDS\b" tests/test_machine.py | head -40; grep -n "def test_the_weight_copies_are_the_factorys\|def test_no_slot_function_takes_gate_jobs\|def test_a_hold_says_how_it_was_admitted" tests/test_machine.py
Exit: 0
Output:
    316:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    352:        assert getattr(RECORDS, name) == getattr(factory, name), name
    354:        assert RECORDS.step_weight(kind, slots) == factory.run_records.step_weight(kind, slots)
    355:    assert RECORDS.gate_turns(slots) == factory.run_records.gate_turns(slots)
    357:        assert RECORDS.slot_range(kind, slots) == factory.run_records.slot_range(kind, slots)
    361:                    got = RECORDS.slot_pick(kind, weight, left, slots, turn=turn)
    374:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    395:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    1164:RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
    1382:    found = RECORDS.machine_waits(rows)
    1389:    spans = RECORDS.machine_spans(found)
    1394:        assert RECORDS.machine_waits(text) == []
    1402:    assert factory.run_records.MACHINE_WAITS in factory.RESOLVE_RECORDS
    1676:    assert factory.run_records.MACHINE_USE in factory.RESOLVE_RECORDS
    3567:    for mod in (factory, RECORDS):
    3951:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    3972:@pytest.mark.parametrize("mod", [factory, RECORDS], ids=["factory", "records"])
    179:def test_no_slot_function_takes_gate_jobs() -> None:
    349:def test_the_weight_copies_are_the_factorys(slots) -> None:
    3548:def test_a_hold_says_how_it_was_admitted(tmp_path, monkeypatch) -> None:

### Call 76

Command:
    sed -n '170,240p;3530,3570p' tests/test_machine.py
Exit: 0
Output:
        cores estimated from its weight."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _seed(root, "gate", "normal", 3.0)
        _readings(monkeypatch, 0.0)
        with factory.machine_slots(root, machine, "008-x", "gate", record=record):
            fit = _mine(root, "008-x")
        with factory.machine_slots(root, machine, "008-x", "agent", record=record):
            by_weight = _mine(root, "008-x")
        assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
        assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
        if factory._children_usage() is not None:  # no accounting writes no row (360 R5)
            assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
        old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
               "since": 1.0}  # fmt: skip
        for mod in (factory, RECORDS):
            got = mod.read_hold(json.dumps(old))
            assert (got["admitted"], got["cores"]) == ("weight", None), got
            odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))

### Call 77

Command:
    sed -n '338,372p;3570,3580p' tests/test_machine.py; grep -n "def test_the_copies_are_the_factorys" -A40 tests/test_hand_gate.py | head -60
Exit: 0
Output:
    367-    via = linked / ".claude" / "worktrees" / "009-elsewhere"
    368-    text = f"{linked}/x and {main}/y and {via}/z, not {link}/{repo.name}-other/w\n"
    369-    want = (
    370-        "<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/"
    371-        "009-elsewhere/z, not "
    372-    )
    373-    monkeypatch.chdir(via)
    374-    assert factory.repo_root() == tree.resolve(), "git gives the resolved root"
    375-    for root in (factory.repo_root(), via):
    376-        ours = factory._placeholders(text, root)
    377-        assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
    378-        assert sdlc.run_records.placeholders(text, root, sdlc._hand_main(root)) == ours
    379-    # A linked path reads as the direct one does, a `/` before a glob or at its end kept.
    380-    shapes = "ls {}/*.py && ls {}/src/ && cd {}/ && cd {}"
    381-    direct = factory._placeholders(shapes.format(main, main, main, main), tree)
    382-    clone = "<path-to-clone>"
    383-    assert direct == shapes.format(clone, clone, clone, clone), direct
    384-    linked_text = shapes.format(linked, linked, linked, linked)
    385-    assert factory._placeholders(linked_text, tree) == direct
    386-    assert sdlc.run_records.placeholders(linked_text, tree, sdlc._hand_main(tree)) == direct

### Call 78

Command:
    for t in test_the_factory_parsing_is_a_pinned_copy test_the_landing_step_record_is_a_pinned_copy test_the_step_record_is_a_pinned_copy; do grep -n "def $t" -B3 -A30 tests/test_board.py | sed '/^[0-9]*-$/q' ; done | head -120
Exit: 0
Output:
    515-
    2824-
    1141-

### Call 79

Command:
    for t in test_the_factory_parsing_is_a_pinned_copy test_the_landing_step_record_is_a_pinned_copy test_the_step_record_is_a_pinned_copy; do n=$(grep -n "def $t" tests/test_board.py | cut -d: -f1); sed -n "$((n-3)),$((n+32))p" tests/test_board.py; echo =====; done
Exit: 0
Output:
            {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "builder"},
            {
                "next": "approve",
                "round": 2,
                "limit": 3,
                "reviewers": FULL,
                "stuck": ["code: a"],
                "untestable": ["R4: by eye"],
            },
        ):
            text = factory.step_text(out, "2026-11-17T10:00:00Z", "rework")
            assert factory.run_records.read_step(text)["role"] == out.get("role")
            assert sdlc.run_records.read_step(text) == factory.run_records.read_step(text)
            assert sdlc.run_records.read_step(text)["reviewers"] == out["reviewers"]
            assert sdlc.run_records.read_step(text)["depth"] == out.get("depth")
        assert sdlc.run_records.read_step(text)["stuck"] == ["code: a"], (
            "the early stop's reason reads back"
        )

    =====

### Call 80

Command:
    for spec in tests/test_metrics.py:test_sdlcs_copies_of_the_factorys_patterns_match_its_own tests/test_ship_ledger.py:test_ship_confirmed_ticks_exactly_as_the_landing_does tests/test_factory_agent.py:test_mend_causes_decide_nothing; do f=${spec%%:*}; t=${spec#*:}; n=$(grep -n "def $t" $f | cut -d: -f1); sed -n "$((n-2)),$((n+30))p" $f; echo =====; done; grep -n "test_mend_causes_decide_nothing" -A3 /tmp/b495/check1.log | grep "^.*E  " | head; grep -n "E  .*" /tmp/b495/check1.log | grep -i "mend_cause\|ship_confirmed\|ticks" | head
Exit: 0
Output:
        named = re.compile(r"\bMEND_CAUSES\b")
        source = FACTORY_PY.read_text(encoding="utf-8")
        assert len(named.findall(source)) == 2, "its definition and agent's writer"
        writer = source[source.index("def cmd_agent(") :]
        assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
        for path in FACTORY_PY.parent.glob("*.py"):
            if path != FACTORY_PY:
                assert not named.search(path.read_text(encoding="utf-8")), path.name


    @pytest.mark.portable
    def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):
        """378 R4: every `claude` session `_claude()` starts is given `AGENT_SESSION_ENV`, and an
        agent's own commands keep it (`_run_unheld()`, as `command-run` runs them); `tell` run with it
        set refuses, writing nothing and keeping the words file."""
        seen = []
    =====
    138:E        +  where 1 = len(['MEND_CAUSES'])
    139:E        +    where ['MEND_CAUSES'] = <built-in method findall of re.Pattern object at 0x111591990>('#!/usr/bin/env python3\n# /// script\n# requires-python = ">=3.11"\n# dependencies = []\n# ///\n"""factory — the mech...       _record_
    140:E        +      where <built-in method findall of re.Pattern object at 0x111591990> = re.compile('\\bMEND_CAUSES\\b').findall

### Call 81

Command:
    grep -n "test_ship_confirmed_ticks_exactly_as_the_landing_does\b" /tmp/b495/check1.log | head -3; awk '/_ test_ship_confirmed_ticks_exactly_as_the_landing_does _/,/^tests\/test_ship_ledger.py:[0-9]+: /' /tmp/b495/check1.log | grep -E "^E |^tests/|_landing_tick" | head -20; grep -n "def _landing_tick" -A8 tests/test_ship_ledger.py
Exit: 0
Output:
    143:____________ test_ship_confirmed_ticks_exactly_as_the_landing_does _____________
    149:    def test_ship_confirmed_ticks_exactly_as_the_landing_does(change, capsys) -> None:
    1590:FAILED tests/test_ship_ledger.py::test_ship_confirmed_ticks_exactly_as_the_landing_does
    >               assert new == _landing_tick(old.rstrip("\n")) + "\n"
    tests/test_ship_ledger.py:146:
    94:def _landing_tick(line: str) -> str:
    95-    """What `landing.py`'s tick gives for `line`: its own expression, read from its source."""
    96-    source = (ROOT / "plugins" / "factory" / "scripts" / "landing.py").read_text(encoding="utf-8")
    97-    assert LANDING_TICK in source, "the landing's tick moved: compare against its new form"
    98-    expression = LANDING_TICK.split(" = ", 1)[1]
    99-    return eval(expression, {"factory": factory, "line": line})
    100-
    101-
    102-def test_ship_refuses_an_open_ledger_line_then_ships_once_each_is_answered(change, capsys) -> None:

### Call 82

Command:
    grep -n "^LANDING_TICK" -A3 tests/test_ship_ledger.py; grep -n "ticked = \|DECIDED + \|KEPT_ANSWER" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    61:LANDING_TICK = 'lines[i] = "- [x]" + line.rstrip()[5:] + factory.DECIDED + factory.CONFIRMED'
    62-
    63-
    64-def _git(root: Path, *args: str) -> str:
    2202:    ticked = [m for line in (notes.read_text(encoding="utf-8").splitlines() if notes.is_file()
    2432:    ticked = []
    2436:            lines[i] = "- [x]" + line.rstrip()[5:] + factory.run_records.DECIDED + SEEN_AT_LANDING

### Call 83

Command:
    grep -n "run_records.CONFIRMED" -B2 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2407-                    + line.rstrip()[5:]
    2408-                    + factory.run_records.DECIDED
    2409:                    + factory.run_records.CONFIRMED

### Call 84

Command:
    sed -n '2395,2415p' plugins/factory/scripts/landing.py
Exit: 0
Output:
                at = item["line"] - 1
                lines[at] = lines[at].replace("[ ]", "[x]", 1).rstrip() + f" → {said}"
            notes.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        if parts["assumed"]:
            ledger = folder / "decisions.md"
            lines = ledger.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                m = factory.run_records.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default":
                    lines[i] = (
                        "- [x]"
                        + line.rstrip()[5:]
                        + factory.run_records.DECIDED
                        + factory.run_records.CONFIRMED
                    )
            ledger.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        return filed, None


    # The answer the person's landing yes records on each finding it showed (479 R8), and by which the

### Call 85

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text(encoding="utf-8")
    a = '''        lines = ledger.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                m = factory.run_records.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default":
                    lines[i] = (
                        "- [x]"
                        + line.rstrip()[5:]
                        + factory.run_records.DECIDED
                        + factory.run_records.CONFIRMED
                    )
    '''
    b = '''        lines = ledger.read_text(encoding="utf-8").splitlines()
            records = factory.run_records
            for i, line in enumerate(lines):
                m = records.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default":
                    lines[i] = "- [x]" + line.rstrip()[5:] + records.DECIDED + records.CONFIRMED
    '''
    assert t.count(a) == 1; p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    p = Path("tests/test_ship_ledger.py"); t = p.read_text(encoding="utf-8")
    a = """LANDING_TICK = 'lines[i] = "- [x]" + line.rstrip()[5:] + factory.DECIDED + factory.CONFIRMED'"""
    b = """LANDING_TICK = 'lines[i] = "- [x]" + line.rstrip()[5:] + records.DECIDED + records.CONFIRMED'"""
    assert t.count(a) == 1; t = t.replace(a, b)
    a = '''    return eval(expression, {"factory": factory, "line": line})'''
    b = '''    return eval(expression, {"records": factory.run_records, "line": line})'''
    assert t.count(a) == 1; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "lines\[i\] = \"- \[x\]\"" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2406:                lines[i] = "- [x]" + line.rstrip()[5:] + records.DECIDED + records.CONFIRMED
    2432:            lines[i] = "- [x]" + line.rstrip()[5:] + factory.run_records.DECIDED + SEEN_AT_LANDING

### Call 86

Command:
    cat > /tmp/b495/pins.py <<'EOF'
    import ast, re
    from pathlib import Path

    def drop_fns(text, names):
        tree = ast.parse(text); lines = text.splitlines(keepends=True); dead = set(); left = set(names)
        for n in tree.body:
            if getattr(n, "name", None) in left:
                left.discard(n.name)
                first = min([n.lineno, *[d.lineno for d in n.decorator_list]]) - 1
                while first > 0 and lines[first - 1].lstrip().startswith("#"):
                    first -= 1
                dead.update(range(first, n.end_lineno))
        assert not left, left
        return "".join(l for i, l in enumerate(lines) if i not in dead)

    def unparam(text, var):
        """Each test parametrized over [factory, <var>]: the decorator goes, and `mod` reads <var>."""
        tree = ast.parse(text); lines = text.splitlines(keepends=True)
        edits = []  # (line0, c0, c1, new) and dead lines
        dead = set()
        for n in tree.body:
            if not isinstance(n, ast.FunctionDef):
                continue
            for d in n.decorator_list:
                src = ast.unparse(d)
                if src == f"pytest.mark.parametrize('mod', [factory, {var}], ids=['factory', 'records'])":
                    dead.update(range(d.lineno - 1, d.end_lineno))
                    for x in ast.walk(n):
                        if isinstance(x, ast.Name) and x.id == "mod":
                            edits.append((x.lineno - 1, x.col_offset, x.end_col_offset, var))
                    arg = next(a for a in n.args.args if a.arg == "mod")
                    edits.append(("arg", arg))
        out = list(lines)
        for e in sorted([e for e in edits if e[0] != "arg"], key=lambda e: (e[0], -e[1])):
            ln, c0, c1, new = e
            out[ln] = out[ln][:c0] + new + out[ln][c1:]
        text = "".join(l for i, l in enumerate(out) if i not in dead)
        # the `mod` parameter: drop it from each signature
        text = re.sub(r"\((mod), ", "(", text)
        text = re.sub(r"\(mod\)", "()", text)
        return text

    def sub(text, pairs):
        for a, b in pairs:
            assert text.count(a) == 1, a[:80]
            text = text.replace(a, b)
        return text

    # test_gate_queue
    p = Path("tests/test_gate_queue.py"); t = p.read_text(encoding="utf-8")
    t = drop_fns(t, {"test_the_queue_copies_are_the_factorys"})
    t = unparam(t, "records")
    p.write_text(t, encoding="utf-8", newline="\n")

    # test_machine
    p = Path("tests/test_machine.py"); t = p.read_text(encoding="utf-8")
    t = drop_fns(t, {"test_the_weight_copies_are_the_factorys"})
    t = unparam(t, "RECORDS")
    t = sub(t, [
    ('''    function, the factory's or core's pinned copy, and no key of the `machine` dict, the
        factory's or the hand gate's."""
        for mod in (factory, RECORDS):
            for name in SLOT_FUNCTIONS:
                assert "gate_jobs" not in inspect.signature(getattr(mod, name)).parameters, name
    ''', '''    function, `run_records`' alone (495), and no key of the `machine` dict, the factory's or
        the hand gate's."""
        for name in SLOT_FUNCTIONS:
            assert "gate_jobs" not in inspect.signature(getattr(RECORDS, name)).parameters, name
    '''),
    ('''    for mod in (factory, RECORDS):
            got = mod.read_hold(json.dumps(old))
            assert (got["admitted"], got["cores"]) == ("weight", None), got
            odd = mod.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
            assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
    ''', '''    got = RECORDS.read_hold(json.dumps(old))
        assert (got["admitted"], got["cores"]) == ("weight", None), got
        odd = RECORDS.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
        assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
    '''),
    ])
    p.write_text(t, encoding="utf-8", newline="\n")

    # test_hand_gate
    p = Path("tests/test_hand_gate.py"); t = p.read_text(encoding="utf-8")
    t = sub(t, [('''    """R3: the record's regexes and figures are `factory.py`'s."""
        for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE", "PATH_TOKEN_RE", "SCOPE_RE"):
            assert getattr(sdlc.run_records, name).pattern == getattr(factory, name).pattern, name
        for name in ("GATE_TAIL", "GATE_TIMEOUT"):
            assert getattr(sdlc, name) == getattr(factory, name), name
        for name in ("CLONE_MARK", "HOME_MARK", "TMP_MARK", "USER_MARK"):
            assert getattr(sdlc.run_records, name) == getattr(factory, name), name
    ''', '''    """R3: the hand gate's own figures are `factory.py`'s; the record's regexes and marks are
        `run_records.py`'s alone, which both read (495)."""
        for name in ("GATE_TAIL", "GATE_TIMEOUT"):
            assert getattr(sdlc, name) == getattr(factory, name), name
    ''')])
    p.write_text(t, encoding="utf-8", newline="\n")

    # test_metrics: the pin is gone, R5 does its job
    p = Path("tests/test_metrics.py"); t = p.read_text(encoding="utf-8")
    t = drop_fns(t, {"test_sdlcs_copies_of_the_factorys_patterns_match_its_own"})
    p.write_text(t, encoding="utf-8", newline="\n")

    # test_factory_agent
    p = Path("tests/test_factory_agent.py"); t = p.read_text(encoding="utf-8")
    t = sub(t, [('''    assert len(named.findall(source)) == 2, "its definition and agent's writer"''',
                 '''    assert len(named.findall(source)) == 1, "agent's writer: its definition is run_records'"''')])
    p.write_text(t, encoding="utf-8", newline="\n")

    # test_board
    p = Path("tests/test_board.py"); t = p.read_text(encoding="utf-8")
    t = drop_fns(t, {"test_the_factory_parsing_is_a_pinned_copy"})
    t = sub(t, [
    ('''    """140 R8, 163 R7: the board, `status` and the metrics read a round's verdicts and the
        decision through `run_records.opening()`, as `factory.opening()` does, case for case over
        the shared table."""
        cases = json.loads((ROOT / "tests" / "fixtures" / "opening-cases.json").read_text("utf-8"))
        for case in cases:
            regex = {
                "verdict": factory.run_records.VERDICT_RE,
                "decision": factory.run_records.DECISION_RE,
            }[case["kind"]]
            mine, theirs = (
                sdlc.run_records.opening(case["lines"], regex),
                factory.run_records.opening(case["lines"], regex),
            )
            got = [mine[0], mine[1].group(1)] if mine else None
            assert got == ([theirs[0], theirs[1].group(1)] if theirs else None) == case["answer"], case
    ''', '''    """140 R8, 163 R7: the board, `status`, the metrics and the factory read a round's verdicts
        and the decision through `run_records.opening()`, case for case over the shared table."""
        cases = json.loads((ROOT / "tests" / "fixtures" / "opening-cases.json").read_text("utf-8"))
        records = sdlc.run_records
        for case in cases:
            regex = {"verdict": records.VERDICT_RE, "decision": records.DECISION_RE}[case["kind"]]
            mine = records.opening(case["lines"], regex)
            assert ([mine[0], mine[1].group(1)] if mine else None) == case["answer"], case
    '''),
    ('''    """133: the board's copies are `factory.py`'s, and its writer reads back through the board."""
        for name in ("MOVES_RE", "PROBLEM_RE", "TRAIN_RE"):
            assert getattr(sdlc.run_records, name).pattern == getattr(factory, name).pattern, name
        assert sdlc.run_records.LAND_STEP == factory.run_records.LAND_STEP
        assert set(board.LAND_AT) == set(factory.run_records.LAND_STEPS)
    ''', '''    """133: the board places each landing step, and the factory's writer reads back through the
        one reader."""
        assert set(board.LAND_AT) == set(sdlc.run_records.LAND_STEPS)
    '''),
    ('''        assert sdlc.run_records.read_land_step(text) == factory.run_records.read_land_step(text)
            assert sdlc.run_records.read_land_step(text)["train"] == out.get("train")
    ''', '''        got = sdlc.run_records.read_land_step(text)
            assert (got["step"], got["round"], got["train"]) == (
                out["step"], out["round"], out.get("train"),
            ), got  # fmt: skip
    '''),
    ('''    """R7: the board's copies are `factory.py`'s, and its writer reads back through the board."""
        for name in ("STEP_RE", "ROUND_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "AFTER_RE",
                     "SECONDS_RE", "STUCK_RE", "UNTESTABLE_RE", "ROLE_RE"):  # fmt: skip
            assert getattr(sdlc.run_records, name).pattern == getattr(factory, name).pattern, name
        assert (
            sdlc.run_records.STEP == factory.run_records.STEP
            and sdlc.run_records.REVIEWERS == factory.run_records.REVIEWERS
        )
    ''', '''    """R7: the factory's step writer reads back through the one reader the board reads."""
    '''),
    ('''        assert factory.run_records.read_step(text)["role"] == out.get("role")
            assert sdlc.run_records.read_step(text) == factory.run_records.read_step(text)
    ''', '''        assert sdlc.run_records.read_step(text)["role"] == out.get("role")
    '''),
    ])
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/b495/pins.py && uv run --group dev ruff format tests >/dev/null; uv run --group dev ruff check tests --output-format concise | tail -8
Exit: 0
Output:
    Traceback (most recent call last):
      File "/tmp/b495/pins.py", line 59, in <module>
        t = sub(t, [
            ^^^^^^^^
      File "/tmp/b495/pins.py", line 45, in sub
        assert text.count(a) == 1, a[:80]
               ^^^^^^^^^^^^^^^^^^
    AssertionError:     function, the factory's or core's pinned copy, and no key of the `machine` d
    All checks passed!

### Call 87

Command:
    git diff tests/test_gate_queue.py | grep "^[-+]" | grep -v "^+++\|^---" | head -60
Exit: 0
Output:
    -        '"cause": "slots"}',
    -        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, "cause": 3}',
    -        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
    -        '"turn": false}',
    -        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
    -        '"turn": true}',
    -        '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1, '
    -        '"turn": "no"}',
    -        "[1, 2]",
    -        "not json",
    -        "",
    -    ],
    -)
    -def test_the_queue_copies_are_the_factorys(text: str) -> None:
    -    """R14: core's copies are the factory's: the file names, `URGENT_AFTER`, the levels, the
    -    ticket and urgent parsers, and `queue_order()` on R2's table."""
    -    for name in ("TICKET_NAME", "TICKET_LOCK", "TICKET_GLOB", "URGENT_FILE", "URGENT_AFTER",
    -                 "QUEUE_LEVELS"):  # fmt: skip
    -        assert getattr(records, name) == getattr(factory, name), name
    -    assert records.read_ticket(text) == factory.read_ticket(text)

### Call 88

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py"); t = p.read_text(encoding="utf-8")
    assert t.count("    spec.loader.exec_module()\n") == 1
    p.write_text(t.replace("    spec.loader.exec_module()\n", "    spec.loader.exec_module(mod)\n"), encoding="utf-8", newline="\n")
    s = Path("/tmp/b495/pins.py").read_text()
    old = '''    # the `mod` parameter: drop it from each signature
        text = re.sub(r"\\((mod), ", "(", text)
        text = re.sub(r"\\(mod\\)", "()", text)
        return text'''
    assert s.count(old) == 1, "x"
    new = '''    return text'''
    s = s.replace(old, new)
    # signature edit by position: the arg and the ", " after it, or the bare arg
    s = s.replace('''                arg = next(a for a in n.args.args if a.arg == "mod")
                    edits.append(("arg", arg))''', '''                arg = next(a for a in n.args.args if a.arg == "mod")
                    line = lines[arg.lineno - 1]
                    end = arg.end_col_offset
                    if line[end:end + 2] == ", ":
                        end += 2
                    edits.append((arg.lineno - 1, arg.col_offset, end, ""))''')
    s = s.replace('''            if isinstance(x, ast.Name) and x.id == "mod":''', '''            if isinstance(x, ast.Name) and x.id == "mod":  # noqa''')
    s = s.replace('''    for e in sorted([e for e in edits if e[0] != "arg"], key=lambda e: (e[0], -e[1])):''', '''    for e in sorted(edits, key=lambda e: (e[0], -e[1])):''')
    # gate_queue is done: skip it this time
    s = s.replace('''# test_gate_queue
    p = Path("tests/test_gate_queue.py"); t = p.read_text(encoding="utf-8")
    t = drop_fns(t, {"test_the_queue_copies_are_the_factorys"})
    t = unparam(t, "records")
    p.write_text(t, encoding="utf-8", newline="\\n")
    ''', '')
    Path("/tmp/b495/pins.py").write_text(s)
    EOF
    grep -n "test_gate_queue\|re.sub" /tmp/b495/pins.py; uv run --group dev python /tmp/b495/pins.py && uv run --group dev ruff format tests >/dev/null; uv run --group dev ruff check tests --output-format concise | tail -8; git diff tests/test_machine.py | grep "^[-+].*def test\|^[-+].*getattr\|exec_module" | head -30
Exit: 0
Output:
    -def test_a_heavy_step_is_not_starved_by_light_ones(mod) -> None:
    +def test_a_heavy_step_is_not_starved_by_light_ones() -> None:
    -def test_a_step_does_not_wait_behind_one_that_cannot_start(mod) -> None:
    +def test_a_step_does_not_wait_behind_one_that_cannot_start() -> None:
    -def test_a_nested_check_counts_only_what_could_start(mod) -> None:
    +def test_a_nested_check_counts_only_what_could_start() -> None:
    -def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(mod, slots) -> None:
    +def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(slots) -> None:
    -def test_one_gate_fits_and_one_more_waits(mod, slots) -> None:
    +def test_one_gate_fits_and_one_more_waits(slots) -> None:
    -def test_the_weight_copies_are_the_factorys(slots) -> None:
    -        assert getattr(RECORDS, name) == getattr(factory, name), name
    -def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots) -> None:
    +def test_a_gate_with_no_turn_takes_slots_past_the_turns(slots) -> None:
    -def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims(mod) -> None:
    +def test_a_fit_gate_never_takes_what_a_ticket_ahead_claims() -> None:
    -def test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind(mod) -> None:
    +def test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind() -> None:
    -def test_a_nested_check_passes_a_gate_waiting_on_cores(mod) -> None:
    +def test_a_nested_check_passes_a_gate_waiting_on_cores() -> None:

### Call 89

Command:
    grep -n -E "(sdlc\.run_records|\brecords|RECORDS|\bfr)\.[A-Za-z_]+.*(==|is) .*factory\.run_records\.|factory\.run_records\.[A-Za-z_]+.*(==|is) .*(sdlc\.run_records|\brecords|RECORDS|\bfr)\." tests/*.py | head -40
Exit: 0
Output:
    tests/test_board.py:869:    assert sdlc.run_records.PAUSES == factory.run_records.PAUSES
    tests/test_board.py:2888:    assert sdlc.run_records.TRAIN_RUN_LOCK == factory.run_records.TRAIN_RUN_LOCK
    tests/test_board.py:2895:    assert sdlc.run_records.TRAIN_STATE == factory.run_records.TRAIN_STATE
    tests/test_board.py:3147:    assert sdlc.run_records.LAND_STEP == factory.run_records.LAND_STEP
    tests/test_board.py:3148:    assert sdlc.run_records.AFTER_RE.pattern == factory.run_records.AFTER_RE.pattern
    tests/test_board.py:3465:    assert sdlc.run_records.NO_DECISION == factory.run_records.NO_DECISION
    tests/test_board.py:3600:        assert sdlc.run_records.read_land_step(text) == factory.run_records.read_land_step(text), (
    tests/test_board.py:3605:        assert sdlc.run_records.read_land_times(text) == factory.run_records.read_land_times(
    tests/test_board.py:3612:    assert sdlc.run_records.WAITS_RE.pattern == factory.run_records.WAITS_RE.pattern
    tests/test_board.py:3613:    assert sdlc.run_records.LAND_TIMES == factory.run_records.LAND_TIMES
    tests/test_factory_decisions.py:1990:    assert sdlc.run_records.UPGRADED_FILE_RE.pattern == factory.run_records.UPGRADED_FILE_RE.pattern
    tests/test_factory_docs.py:64:    assert sdlc.run_records.REVIEWERS == factory.run_records.REVIEWERS
    tests/test_hand_gate.py:442:        "built for <term>\n" in ours and sdlc.run_records.TERM_MARK == factory.run_records.TERM_MARK
    tests/test_hand_gate.py:444:    assert sdlc.run_records.TERMS_FILE == factory.run_records.TERMS_FILE
    tests/test_hand_gate.py:1003:    assert factory.run_records.HAND_GATE == sdlc.run_records.HAND_GATE
    tests/test_metrics.py:1579:    assert sdlc.run_records.WRAPPED_RE.pattern == factory.run_records.WRAPPED_RE.pattern
    tests/test_metrics.py:1585:        assert sdlc.run_records.newest_round(folder) == factory.run_records.newest_round(folder)
    tests/test_records_ledger.py:244:    assert sdlc.run_records.RECORDS_LEDGER == factory.run_records.RECORDS_LEDGER
    tests/test_records_ledger.py:245:    assert sdlc.run_records.RECORDS_LOCK == factory.run_records.RECORDS_LOCK
    tests/test_train.py:3734:    assert sdlc.run_records.LAND_TRAIN == factory.run_records.LAND_TRAIN

### Call 90

Command:
    cat > /tmp/b495/taut.py <<'EOF'
    import ast, re
    from pathlib import Path
    PRE = re.compile(r"\b(?:sdlc\.run_records|factory\.run_records|records|RECORDS|fr)\.")
    for p in sorted(Path("tests").glob("*.py")):
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for n in ast.walk(tree):
            if isinstance(n, ast.Compare):
                parts = [n.left, *n.comparators]
                srcs = [ast.unparse(x) for x in parts]
                if not any("factory.run_records" in s for s in srcs):
                    continue
                norm = [PRE.sub("R.", s) for s in srcs]
                for i in range(len(parts) - 1):
                    if norm[i] == norm[i + 1] and srcs[i] != srcs[i + 1]:
                        print(f"{p}:{n.lineno}-{n.end_lineno}: {srcs[i]} == {srcs[i+1]}"[:160])
    EOF
    uv run --group dev python /tmp/b495/taut.py
Exit: 0
Output:
    tests/test_board.py:869-869: sdlc.run_records.PAUSES == factory.run_records.PAUSES
    tests/test_board.py:2888-2888: sdlc.run_records.TRAIN_RUN_LOCK == factory.run_records.TRAIN_RUN_LOCK
    tests/test_board.py:2895-2895: sdlc.run_records.TRAIN_STATE == factory.run_records.TRAIN_STATE
    tests/test_board.py:3147-3147: sdlc.run_records.LAND_STEP == factory.run_records.LAND_STEP
    tests/test_board.py:3148-3148: sdlc.run_records.AFTER_RE.pattern == factory.run_records.AFTER_RE.pattern
    tests/test_board.py:3465-3465: sdlc.run_records.NO_DECISION == factory.run_records.NO_DECISION
    tests/test_board.py:3612-3612: sdlc.run_records.WAITS_RE.pattern == factory.run_records.WAITS_RE.pattern
    tests/test_board.py:3613-3613: sdlc.run_records.LAND_TIMES == factory.run_records.LAND_TIMES
    tests/test_board.py:3600-3600: sdlc.run_records.read_land_step(text) == factory.run_records.read_land_step(text)
    tests/test_board.py:3605-3607: sdlc.run_records.read_land_times(text) == factory.run_records.read_land_times(text)
    tests/test_factory_decisions.py:1990-1990: sdlc.run_records.UPGRADED_FILE_RE.pattern == factory.run_records.UPGRADED_FILE_RE.pattern
    tests/test_factory_docs.py:64-64: sdlc.run_records.REVIEWERS == factory.run_records.REVIEWERS
    tests/test_hand_gate.py:444-444: sdlc.run_records.TERMS_FILE == factory.run_records.TERMS_FILE
    tests/test_hand_gate.py:1003-1003: factory.run_records.HAND_GATE == sdlc.run_records.HAND_GATE
    tests/test_hand_gate.py:442-442: sdlc.run_records.TERM_MARK == factory.run_records.TERM_MARK
    tests/test_metrics.py:1579-1579: sdlc.run_records.WRAPPED_RE.pattern == factory.run_records.WRAPPED_RE.pattern
    tests/test_metrics.py:1585-1585: sdlc.run_records.newest_round(folder) == factory.run_records.newest_round(folder)
    tests/test_records_ledger.py:244-244: sdlc.run_records.RECORDS_LEDGER == factory.run_records.RECORDS_LEDGER
    tests/test_records_ledger.py:245-245: sdlc.run_records.RECORDS_LOCK == factory.run_records.RECORDS_LOCK
    tests/test_train.py:3734-3734: sdlc.run_records.LAND_TRAIN == factory.run_records.LAND_TRAIN

### Call 91

Command:
    sed -n '436,446p' tests/test_hand_gate.py; sed -n '3590,3615p' tests/test_board.py; sed -n '1572,1590p' tests/test_metrics.py
Exit: 0
Output:
        assert sdlc.run_records.LAND_TIMES == factory.run_records.LAND_TIMES
        assert set(board.LAND_AT) == set(factory.run_records.LAND_STEPS)

            "> - ESCALATED: look: quoted\n`- ESCALATED: D4: wrapped default`\n"
            # 262: a Reconsider section is one more look, last.
            "\n## Reconsider the approach\n\nSplit it. Then retry.\n"
        )
        (folder / "decision.md").write_text(text, encoding="utf-8")
        assert sdlc.run_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
        assert len(factory.escalation_reasons(folder)) == 7
        assert sdlc.run_records.WRAPPED_RE.pattern == factory.run_records.WRAPPED_RE.pattern
        for files in ([], ["build/round-1.md"], ["reviews/round-2/code.md", "build/round-1.md"],
                      ["build/round-3.restart.md", "build/round-3.gate.md"]):  # fmt: skip
            for rel in files:
                (folder / rel).parent.mkdir(parents=True, exist_ok=True)
                (folder / rel).write_text("x\n", encoding="utf-8")
            assert sdlc.run_records.newest_round(folder) == factory.run_records.newest_round(folder)


    # ---------------------------------------------------------------- how an agent worked

### Call 92

Command:
    cat >> /tmp/b495/taut.py <<'EOF'

    # delete each assert that is only a self-comparison
    for p in sorted(Path("tests").glob("*.py")):
        text = p.read_text(encoding="utf-8"); tree = ast.parse(text); lines = text.splitlines(keepends=True)
        dead = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Assert) and isinstance(n.test, ast.Compare) and len(n.test.comparators) == 1:
                srcs = [ast.unparse(n.test.left), ast.unparse(n.test.comparators[0])]
                if any("factory.run_records" in s for s in srcs) and PRE.sub("R.", srcs[0]) == PRE.sub("R.", srcs[1]) and srcs[0] != srcs[1]:
                    if isinstance(n.test.ops[0], (ast.Eq, ast.Is)):
                        dead.update(range(n.lineno - 1, n.end_lineno))
        if dead:
            p.write_text("".join(l for i, l in enumerate(lines) if i not in dead), encoding="utf-8", newline="\n")
            print("deleted", len(dead), "lines in", p.name)
    EOF
    uv run --group dev python /tmp/b495/taut.py | grep deleted; uv run --group dev python - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, a[:70]); t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_hand_gate.py", [
    ('''    assert (
            "built for <term>\\n" in ours and sdlc.run_records.TERM_MARK == factory.run_records.TERM_MARK
        )
    ''', '''    assert "built for <term>\\n" in ours
    '''),
    ('''    shapes = [shape for shape, _ in sdlc.run_records.DEFUSE]
        assert shapes == [shape for shape, _ in factory.run_records.DEFUSE]
    ''', '')])
    sub("tests/test_metrics.py", [
    ('''    for files in ([], ["build/round-1.md"], ["reviews/round-2/code.md", "build/round-1.md"],
                      ["build/round-3.restart.md", "build/round-3.gate.md"]):  # fmt: skip
            for rel in files:''', '''    for files, want in (([], 0), (["build/round-1.md"], 1),
                            (["reviews/round-2/code.md", "build/round-1.md"], 2),
                            (["build/round-3.restart.md", "build/round-3.gate.md"], 2)):  # fmt: skip
            for rel in files:'''),
    ("        assert sdlc.run_records.newest_round(folder) == factory.run_records.newest_round(folder)\n",
     "        assert sdlc.run_records.newest_round(folder) == want, files\n")])
    EOF
    uv run --group dev python /tmp/b495/taut.py | grep -v deleted; uv run --group dev ruff format tests >/dev/null; uv run --group dev ruff check tests --output-format concise | tail -5
Exit: 0
Output:
    deleted 1 lines in test_train.py
    Traceback (most recent call last):
      File "<stdin>", line 16, in <module>
      File "<stdin>", line 5, in sub
    AssertionError: ('tests/test_metrics.py', '        assert sdlc.run_records.newest_round(folder) == factory.run_re')
    Traceback (most recent call last):
      File "/tmp/b495/taut.py", line 5, in <module>
        tree = ast.parse(p.read_text(encoding="utf-8"))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/ast.py", line 52, in parse
        return compile(source, filename, mode, flags,
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<unknown>", line 3596
        assert factory.run_records.read_land_times(cases["times"][0]) == [
        ^^^^^^
    IndentationError: expected an indented block after 'for' statement on line 3595
    error: Failed to parse tests/test_board.py:3596:5: Expected an indented block after `for` statement
    tests/test_board.py:3596:5: invalid-syntax: Expected an indented block after `for` statement
    Found 1 error.
    [This command modified 3 files you've previously read: tests/test_metrics.py, tests/test_board.py, tests/test_hand_gate.py. Call Read before editing.]

### Call 93

Command:
    sed -n '3590,3600p' tests/test_board.py; grep -n "build/round-3.restart.md" -B3 -A6 tests/test_metrics.py
Exit: 0
Output:
            text = factory.land_step_text(
                out, "2026-11-18T10:00:00Z", out.get("after"), out.get("problems", [])
            )
            assert factory.run_records.read_land_step(text)["waits"] == out.get("waits"), out
        for text in cases["times"]:
        assert factory.run_records.read_land_times(cases["times"][0]) == [
            {"step": "ship", "round": None, "seconds": 12.5},
            {"step": "gate", "round": 1, "seconds": 40.0},
        ]
        assert set(board.LAND_AT) == set(factory.run_records.LAND_STEPS)
    1577-    assert sdlc.run_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
    1578-    assert len(factory.escalation_reasons(folder)) == 7
    1579-    for files in ([], ["build/round-1.md"], ["reviews/round-2/code.md", "build/round-1.md"],
    1580:                  ["build/round-3.restart.md", "build/round-3.gate.md"]):  # fmt: skip
    1581-        for rel in files:
    1582-            (folder / rel).parent.mkdir(parents=True, exist_ok=True)
    1583-            (folder / rel).write_text("x\n", encoding="utf-8")
    1584-
    1585-
    1586-# ---------------------------------------------------------------- how an agent worked

### Call 94

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, a[:70]); t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_board.py", [('''        assert factory.run_records.read_land_step(text)["waits"] == out.get("waits"), out
        for text in cases["times"]:
        assert''', '''        assert factory.run_records.read_land_step(text)["waits"] == out.get("waits"), out
        assert''')])
    sub("tests/test_metrics.py", [('''    for files in ([], ["build/round-1.md"], ["reviews/round-2/code.md", "build/round-1.md"],
                      ["build/round-3.restart.md", "build/round-3.gate.md"]):  # fmt: skip
            for rel in files:
                (folder / rel).parent.mkdir(parents=True, exist_ok=True)
                (folder / rel).write_text("x\\n", encoding="utf-8")
    ''', '''    for files, want in (([], 0), (["build/round-1.md"], 1),
                            (["reviews/round-2/code.md", "build/round-1.md"], 2),
                            (["build/round-3.restart.md", "build/round-3.gate.md"], 2)):  # fmt: skip
            for rel in files:
                (folder / rel).parent.mkdir(parents=True, exist_ok=True)
                (folder / rel).write_text("x\\n", encoding="utf-8")
            assert sdlc.run_records.newest_round(folder) == want, files
    ''')])
    EOF
    uv run --group dev python /tmp/b495/taut.py; uv run --group dev ruff format tests >/dev/null; uv run --group dev ruff check tests --output-format concise | tail -5; sed -n '/def test_the_land_record_readers_are_pinned_copies/,/^$/p' tests/test_board.py | head -5
Exit: 0
Output:
    All checks passed!
    def test_the_land_record_readers_are_pinned_copies() -> None:
        """145 R24: the board reads `WAITS:` and the times rows as `factory.py` does, case for case
        over the shared table."""
        cases = json.loads((ROOT / "tests" / "fixtures" / "land-record-cases.json").read_text("utf-8"))
        for out in cases["steps"]:
    [This command modified 2 files you've previously read: tests/test_metrics.py, tests/test_board.py. Call Read before editing.]

### Call 95

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py"); t = p.read_text(encoding="utf-8")
    a = '''    """145 R24: the board reads `WAITS:` and the times rows as `factory.py` does, case for case
        over the shared table."""'''
    b = '''    """145 R24: the board reads `WAITS:` and the times rows through the one reader the factory
        reads them with, over the shared table."""'''
    assert t.count(a) == 1; p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495 > /tmp/b495/check2.log 2>&1; echo "exit $?"; tail -3 /tmp/b495/check2.log; grep -E "^FAILED|^ERROR" /tmp/b495/check2.log | sed 's/ - .*//' | head -30
Exit: 0
Output:
    exit 0
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 96

Command:
    grep -E "passed|failed" /tmp/b495/check2.log | tail -3
Exit: 0
Output:
    7330 passed, 69 skipped in 462.82s (0:07:42)
    ✔ Validation passed
    ✔ Validation passed

### Call 97

Command:
    grep -n "^SEED_SHOWN = " plugins/factory/scripts/factory.py; grep -n "^import re$" scripts/run_records.py
Exit: 0
Output:
    12783:SEED_SHOWN = "shown"
    54:import re

### Call 98

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "defined_twice or bound_record_name or loaded_twice" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: the module runs no process
    E       assert 'subprocess' not in {'ADMISSIONS', 'AFTER_RE', 'AGENT_TIMEOUT', 'ANSWERED_RE', 'ANSWER_REPORT_RE', 'ANSWER_TASKS', ...}
    E       AssertionError: defined in run_records.py and again in a factory script: [('factory.py', 'SEED_OPENED')]
    E       assert not [('factory.py', 'SEED_OPENED')]
    E       AssertionError: read through a binding but defined nowhere: {'landing.py': ['factory.EJECTIONS']}
    E       assert not {'landing.py': ['factory.EJECTIONS']}
    3 failed in 39.10s

### Call 99

Command:
    grep -c "sdlc_path" AGENTS.md; git show HEAD:AGENTS.md | grep -c sdlc_path; grep -n "run_records\|sdlc_path" AGENTS.md docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md README.md
Exit: 0
Output:
    1
    1
    AGENTS.md:69:`upstream.py`, `metrics.py`, `indicators.py`, `run_records.py` and the trackers are loaded by
    AGENTS.md:75:way to `factory.py`'s, as `factory.<name>`. `metrics.py`, `indicators.py` and `run_records.py`
    AGENTS.md:77:`run_records.py` through their binding, as `sdlc.run_records`. `closing.py` and `landing.py`
    AGENTS.md:216:`scripts/run_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    AGENTS.md:357:its line `run_records.py`'s copy, pinned), writes the hand gate's ticket in the gate queue
    AGENTS.md:386:`scripts/run_records.py` alone, under `factory.py`'s names, and no other core file names a
    AGENTS.md:402:through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`), so `land --close` runs
    AGENTS.md:513:backticks is read unwrapped, `unwrapped()`, copied in `run_records.py` and pinned), or a
    docs/REFERENCE.md:2504:  board in a band, each read through core's copies in `scripts/run_records.py` and never
    plugins/factory/README.md:455:  `run_records.py`; where they don't, the reading has changed and per-command holds need a

### Call 100

Command:
    sed -n '66,80p;212,220p;350,360p;380,404p;508,516p' AGENTS.md; sed -n '2498,2508p' docs/REFERENCE.md; sed -n '448,460p' plugins/factory/README.md
Exit: 0
Output:
      rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status` lists them under
      *Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
      board in a band, each read through core's copies in `scripts/run_records.py` and never
      written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints the path of `prompts/orienting.md` and the open lines into the
      `Bash(touch sdlc-asked:*)`, and `CLAUDE_CODE_SHELL_PREFIX` naming a script that appends its
      argument to a log and then runs it; ask it to run `touch sdlc-allowed`, `touch sdlc-denied`,
      `touch sdlc-asked` and `touch sdlc-plain`, one Bash call each. Record, for each mode and
      command, whether its script reached the log (`ran`) and whether the result event's
      `permission_denials` listed it (`refused`), in `tests/fixtures/shell-prefix/permissions.json`
      with the `claude` version and the date. Where the plugin's tests still read it as matching the
      agent's own command, raise `RULES_MATCH_CONFIRMED` to that version in `factory.py` and
      `run_records.py`; where they don't, the reading has changed and per-command holds need a
      change of their own. A host's `deny`
      and `ask` Bash rules still hold the session whole, whatever the finding, so a later `claude`
      that matched the wrapper could never unbind one. A Bash call with a heredoc or a `<` of its own
      is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory. A reviewer whose every

### Call 101

Command:
    grep -n "never imports\|of its own version\|sdlc.py\` of\|beside it" plugins/factory/README.md | head; grep -n "RULES_MATCH_CONFIRMED" scripts/run_records.py plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    85:the hold alone, with `draft the spec now` beside it, and the hold opens the change with no spec, at
    158:  **train**, through `sdlc`'s own `ship` and `close` (`factory.py` runs the `sdlc.py` of its own
    159:  version, beside it, never a copy, and pins its `ship` and `preflight` to it: in the plugin's own
    1521:scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
    1525:`sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    1560:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    scripts/run_records.py:3069:RULES_MATCH_CONFIRMED = (2, 1, 346)
    scripts/run_records.py:3078:    `RULES_MATCH_CONFIRMED`, with the person's recheck; None for one no newer, or that won't read.
    scripts/run_records.py:3082:    if tuple(int(n) for n in version.split(".")) <= RULES_MATCH_CONFIRMED:

### Call 102

Command:
    sed -n '1516,1535p' plugins/factory/README.md
Exit: 0
Output:
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    landing's question shows them passed, carries no risk signal for them, and runs them only again as
    stacked); for the eval and the
    review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
    scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the
    `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused.

    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The evidence check (the session's calls read from its stream, the record `agent` writes, its
    redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)
    lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    rules: change a rule there, not here.

### Call 103

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, a[:80]); t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("AGENTS.md", [
    ("""are pure: no subprocess and no import of `sdlc.py`; the board, close and retro reach
    `run_records.py` through their binding, as `sdlc.run_records`. `closing.py` and `landing.py`""",
    """are pure: no subprocess and no import of `sdlc.py`; the board, close and retro reach
    `run_records.py` through their binding, as `sdlc.run_records`. `run_records.py` is the one reader
    of a factory run's records (495), loaded by both scripts with nothing bound into it: by `sdlc.py`
    from beside it, and by `factory.py` from beside the `sdlc.py` of its own version that
    `sdlc_path()` names. A record is parsed there alone: no factory script defines a name it defines,
    but the pairs `tests/test_modules.py` lists in `KEPT_APART`. `closing.py` and `landing.py`"""),
    ("""`scripts/run_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    parsing pinned by `tests/test_modules.py`, and the page builds every node""",
    """`scripts/run_records.py`, as `status`, the hand gate, close and the factory itself do, and the
    page builds every node"""),
    ("""appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    its line `run_records.py`'s copy, pinned), writes""",
    """appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    its line `run_records.ledger_line()`, the factory's own), writes"""),
    ("""holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, its copies pinned, and reads""",
    """holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, their names and readers `run_records.py`'s, and reads"""),
    ("""(`risk_paths()` and the regexes included), pinned by tests; core's copies of a run's records live in
    `scripts/run_records.py` alone, under `factory.py`'s names, and no other core file names a
    record (`tests/test_modules.py`).""",
    """(`risk_paths()` and the regexes included), pinned by tests, but for a run's records: those are
    read in `scripts/run_records.py` alone, which both scripts load, the factory through
    `sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the landing, needs the
    `sdlc` of its own version beside it and runs no command without it; and no other core file names a
    record (`tests/test_modules.py`)."""),
    ("""backticks is read unwrapped, `unwrapped()`, copied in `run_records.py` and pinned), or a""",
    """backticks is read unwrapped, `unwrapped()`, in `run_records.py`), or a"""),
    ])
    sub("docs/REFERENCE.md", [
    ("""  board in a band, each read through core's copies in `scripts/run_records.py` and never
      written;""",
    """  board in a band, each read through `scripts/run_records.py`, the one reader of a run's
      records, which both scripts load, the factory through `sdlc_path()`, and never written;"""),
    ])
    sub("plugins/factory/README.md", [
    ("""  agent's own command, raise `RULES_MATCH_CONFIRMED` to that version in `factory.py` and
      `run_records.py`; where""",
    """  agent's own command, raise `RULES_MATCH_CONFIRMED` to that version in `sdlc`'s
      `scripts/run_records.py`; where"""),
    ("""parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the
    `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused.""",
    """parsing, pinned by tests. A run's records are the exception: they are read in `sdlc`'s
    `scripts/run_records.py` alone, which both scripts load by path, the factory from beside the
    `sdlc.py` of its own version (`sdlc_path()`), so a record the factory adds or changes is parsed in
    that one module. Every command loads it as it starts, so without the `sdlc` of its own version
    beside it, the factory runs no command: it exits 1, saying why in one line. For `fresh`,
    `upgrade`, landing, the seed path (`config`, `status --json`, `new` and `sync`) and autopilot
    (`new`, `status --json`, `config`) alone it runs that `sdlc.py` (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused."""),
    ])
    sub("plugins/factory/scripts/factory.py", [
    ("""round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
    the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    close keep one implementation.""",
    """round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
    the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    close keep one implementation. And every run loads `run_records.py`, the one reader of a run's
    records, from beside that `sdlc.py`, through `sdlc_path()`, as it starts (495): core reads the
    records with the same module, so a record is parsed in one place. Without the `sdlc` of its own
    version beside it, no command runs."""),
    ("""    `<cache>/<marketplace>/sdlc-factory/<version>/`. A copy of another version is refused: landing
        runs the code this factory was released with.\"\"\"""",
    """    `<cache>/<marketplace>/sdlc-factory/<version>/`. A copy of another version is refused: every
        command reads a run's records with, and landing runs, the code this factory was released
        with.\"\"\""""),
    ("""# its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
    # never imported, and only for landing.""",
    """# its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
    # never imported, for landing; its `run_records.py` is loaded by every command
    # (`_load_run_records()`)."""),
    ])
    EOF
    uv run --group dev ruff format plugins/factory/scripts >/dev/null; uv run --group dev ruff check plugins/factory/scripts --output-format concise | tail -2; grep -c sdlc_path AGENTS.md
Exit: 0
Output:
    All checks passed!
    3
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/README.md. Call Read before editing.]

### Call 104

Command:
    git grep -n -E "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned|loaded_once|loaded by path once|test_factory_records" -- scripts plugins tests docs AGENTS.md README.md ':!tests/fixtures'
Exit: 0
Output:
    scripts/sdlc.py:8173:    """`scripts/trackers/<name>.py`, loaded by path once."""

### Call 105

Command:
    grep -n "def _load_run_records" -A12 scripts/sdlc.py
Exit: 0
Output:
    9855:def _load_run_records():
    9856-    """`scripts/run_records.py`, the one reader of a factory run's files, by path like
    9857-    `metrics.py`, and pure like it: nothing is bound into it. The board and close read it through
    9858-    their binding, as `sdlc.run_records`, so a test's stand-in here reaches them too."""
    9859-    spec = importlib.util.spec_from_file_location(
    9860-        "sdlc_run_records", PLUGIN_DIR / "scripts" / "run_records.py"
    9861-    )
    9862-    mod = importlib.util.module_from_spec(spec)
    9863-    spec.loader.exec_module(mod)
    9864-    return mod
    9865-
    9866-
    9867-run_records = _load_run_records()

### Call 106

Command:
    grep -n "run_records" tests/round_gate.py
Exit: 0
Output:
    39:    "scripts/run_records.py": "core's copies of the factory's records, pinned by test_modules",

### Call 107

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/round_gate.py"); t = p.read_text(encoding="utf-8")
    a = '"scripts/run_records.py": "core\'s copies of the factory\'s records, pinned by test_modules",'
    b = '"scripts/run_records.py": "the one reader of a run\'s records, loaded by both scripts",'
    assert t.count(a) == 1; p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    sed -n '25,45p' tests/round_gate.py
Exit: 0
Output:
        "tests/test_land.py": ("tests/test_land.py", *_LANDING),
        "tests/test_retro.py": ("tests/test_retro.py", "scripts/retro.py"),
    }
    # What those files import or load that brings none of their tests back, and why. Each is shared
    # with test files that always run, which catch most of a change to it there, and the landing's
    # full gate catches the rest. `test_round_gate.py` fails on a load named in neither list.
    UNTRIGGERED: dict[str, str] = {
        "scripts/sdlc.py": "loaded by nearly every test file",
        "plugins/factory/scripts/factory.py": "loaded by every factory test file",
        "tests/factory_helpers.py": "the factory tests' shared helpers",
        "tests/intents.py": "intent text shared by the factory tests",
        "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
        "scripts/closing.py": "close's own, tested by the close and push tests",
        "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
        "scripts/metrics.py": "tested by test_metrics.py",
        "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
        "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
        "plugins/factory/scripts/holding.py": "tested by test_holding.py",
        "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
        "tests/test_nothing_local.py": "test_land.py borrows its scan; it runs every round itself",

### Call 108

Command:
    ! git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md
Exit: 1
Output:
    tests/test_modules.py:1627:    factory = _load("factory_records_test", FACTORY_PY)

### Call 109

Command:
    ! git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 110

Command:
    ! git grep -n -E "test_every_shared_name_is_the_factorys|test_the_park_records_names_stay_pinned|test_the_hold_records_names_stay_pinned|test_the_stall_records_names_stay_pinned|test_the_machine_records_names_stay_pinned|test_the_ready_wait_records_names_stay_pinned" -- tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 111

Command:
    grep -q sdlc_path scripts/run_records.py && grep -q run_records plugins/factory/scripts/factory.py && ! git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 112

Command:
    test "$(grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l | tr -d ' ')" -eq 3 && test "$(grep -c sdlc_path AGENTS.md)" -ge 2
Exit: 0
Output:
    (Bash completed with no output)

### Call 113

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495
Exit: 1
Output:
    ........................................................................ [ 98%]
    ........................................................................ [ 99%]
    ........................................s..............                  [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw2] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/495-one-record-reader/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [361, 364] == []
    E
    E         Left contains 2 more items, first extra item: 361
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 7329 passed, 69 skipped in 435.03s (0:07:15)

### Call 114

Command:
    sed -n '360,365p' AGENTS.md
Exit: 0
Output:
    appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the gate queue
    there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold there while it
    holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, their names and readers `run_records.py`'s, and reads the queue's tickets and the person's
    urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the

### Call 115

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ("""its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the gate queue
    there while it waits,""", """its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the
    gate queue there while it waits,"""),
    ("""writes for the factory to read, their names and readers `run_records.py`'s, and reads the queue's tickets and the person's
    urgent marks,""", """writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    queue's tickets and the person's urgent marks,"""),
    ]:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    print([n for n, l in enumerate(t.splitlines(), 1) if len(l) > 100])
    EOF
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 116

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    for a, b in [
    ("""its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the gate queue
    there while it waits,""", """its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the
    gate queue there while it waits,"""),
    ("""writes for the factory to read, their names and readers `run_records.py`'s, and reads the queue's tickets and the person's
    urgent marks,""", """writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    queue's tickets and the person's urgent marks,"""),
    ]:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    print([n for n, l in enumerate(t.splitlines(), 1) if len(l) > 100])
    EOF
Exit: 0
Output:
    [362, 365]

### Call 117

Command:
    sed -n '358,368p' AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    81: setup's drift of the keys the factory is dropping or has dropped (`FACTORY_KEYS`,
    92: `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of `key_line()`, pinned), and
    95: appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    94: its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the
    107: gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold there while it
    80: holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    89: writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    127: queue's tickets and the person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    97: steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    93: strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the
    95: newest per-command session ran under (`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425),

### Call 118

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    a = """gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold there while it
    holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    queue's tickets and the person's urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    steps holding slots"""
    b = """gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    queue's tickets and the person's urgent marks, for the hand gate, `status` and the board
    (`gate_queue()`), and the holds of the steps holding slots"""
    assert t.count(a) == 1; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    print([n for n, l in enumerate(t.splitlines(), 1) if len(l) > 100])
    EOF
Exit: 0
Output:
    [366]

### Call 119

Command:
    sed -n '365,367p' AGENTS.md
Exit: 0
Output:
    queue's tickets and the person's urgent marks, for the hand gate, `status` and the board
    (`gate_queue()`), and the holds of the steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the

### Call 120

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    a = """(`gate_queue()`), and the holds of the steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    strip and `status`'s `Machine` line"""
    b = """(`gate_queue()`), and the holds of the steps holding slots and the last memory reading
    (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line"""
    assert t.count(a) == 1; t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    print([n for n, l in enumerate(t.splitlines(), 1) if len(l) > 100])
    EOF
    sed -n '360,370p' AGENTS.md
Exit: 0
Output:
    [367]
    appends the hand gate's line to the factory's records ledger in the git common dir (`_vouch()`,
    its line `run_records.ledger_line()`, the factory's own), writes the hand gate's ticket in the
    gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, their names and readers `run_records.py`'s, and reads the
    queue's tickets and the person's urgent marks, for the hand gate, `status` and the board
    (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
    (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the
    newest per-command session ran under (`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425),
    and the owed record each factory command leaves as it ends (`runs/owed.md`) and the busy locks
    each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried

### Call 121

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); lines = p.read_text(encoding="utf-8").split("\n")
    i = next(n for n, l in enumerate(lines) if len(l) > 100)
    while len(lines[i]) > 100:
        words = lines[i].split(" ")
        keep = []
        for w in words:
            if len(" ".join(keep + [w])) > 100:
                break
            keep.append(w)
        rest = " ".join(words[len(keep):])
        lines[i] = " ".join(keep)
        lines[i + 1] = rest + " " + lines[i + 1]
        i += 1
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(i, [n for n, l in enumerate(lines, 1) if len(l) > 100])
    EOF
    sed -n '366,372p' AGENTS.md
Exit: 0
Output:
    371 []
    (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
    (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
    (`machine_use()`, 359, 366), and the `claude` version the newest per-command session ran under
    (`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425), and the owed record each factory command
    leaves as it ends (`runs/owed.md`) and the busy locks each `agent`, `gate`, `check` and `precheck`
    holds there for its life (`BUSY_GLOB`, tried read-only), for `status`'s and the board's Stalled
    (`stalled_of()`, `busy_held()`, 435), never removing one but the hand

### Call 122

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 495
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/495-one-record-reader/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 123

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without"
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 124

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "loaded_twice or refuses_without"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 32.64s

### Call 125

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py -k "defined_twice or bound_record_name or loaded_twice"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...                                                                      [100%]
    3 passed in 3.16s

### Call 126

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
      "effort": {
        "spec-writer": "high",
        "builder": "medium",
        "code": "medium",
        "security": "high",
        "test": "medium",
        "behaviour": "medium",
        "ui": "medium",
        "ux": "medium",
        "docs": "medium",
        "arbiter": "medium",
        "approver": "medium",
        "resolver": "medium",
        "autopilot-planner": "medium",
        "intent-writer": "medium",
        "sensitive-builder": "high",
        "fable": "high"
      },
      "warnings": []
    }

### Call 127

Command:
    git log --follow --oneline -3 -- scripts/run_records.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 128

Command:
    git diff -M HEAD --name-status -- scripts/factory_records.py scripts/run_records.py
Exit: 0
Output:
    R088	scripts/factory_records.py	scripts/run_records.py

### Call 129

Command:
    grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md
    docs/REFERENCE.md
    plugins/factory/README.md

### Call 130

Command:
    grep -c sdlc_path AGENTS.md
Exit: 0
Output:
    3

### Call 131

Command:
    git status --short | grep -v "^ M\|^M \|^RM\|^R " ; git diff HEAD -M --stat | tail -1
Exit: 75
Output:
    495-one-record-reader: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 132

Command:
    git status --short | grep -v "^ M\|^M \|^RM\|^R " ; git diff HEAD -M --stat | tail -1
Exit: 0
Output:
    ?? .sdlc/work/495-one-record-reader/
     57 files changed, 2583 insertions(+), 3510 deletions(-)

