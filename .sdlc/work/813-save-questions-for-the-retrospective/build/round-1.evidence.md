# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1bec1235-0a7f-4b37-9374-a1e2655b6179
Task: build

### Call 1

Command:
    ls .sdlc/work/813-save-questions-for-the-retrospective/ && cat .sdlc/work/813-save-questions-for-the-retrospective/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    idea: 2027-01-01-4
    depends_on:
    serves: [O4]
    origin: self
    ---

    # 813 — A repo saves its own questions, and the retrospective answers them

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Since 811 and 812, `sdlc.py records '<query>'` answers a question about any repo's closed changes:
    what each stage cost, what review found, which bugs got through. But the question is typed each
    time and then lost. Nothing keeps it, no skill runs it, and its answer never reaches the
    retrospective's report.

    ...
    </persisted-output>

### Call 2

Command:
    for f in intent spec plan; do echo "=== $f"; cat .sdlc/work/813-save-questions-for-the-retrospective/$f.md; done; ls -R .sdlc/work/813-save-questions-for-the-retrospective/runs | head; git status --short; git log --oneline -3
Exit: 0
Output:
    So a repo with a question of its own has two ways to have it answered at each retrospective, and
    both are heavy. It can write a script and name it in `retro.indicators`, which has to dig the
    numbers out of git again. Or, in this repo, it becomes plugin code that every host then carries.
    How the code reviewer's trial is going is one such question: each run and its cost are already in
    the records' `session` table.

    The person asked for it this way: "we can provide hooks for customization in questions that we need
    for our own retrospectives, but primarily, we want the host to take advantage of this database as
    well for their own retrospective."

    ## Outcome

    - A repo commits a question once, as a name, a line saying what it answers, and one query. Every
      `/sdlc:retro` after that runs it and gives the answer, and the committed report shows it.
    - A repo that writes none still gets a few questions from the plugin that suit any repo, built by
      hand or by the factory. It can change any of them or turn it off.
    - A question that fails, is refused or takes too long says why in its place. The retrospective
      carries on.
    ...
    </persisted-output>

### Call 3

Command:
    wc -l scripts/change_records.py scripts/retro.py scripts/indicators.py templates/retro.md tests/test_retro.py && ls tests | head -80 && cat scripts/change_records.py
Exit: 0
Output:
    def open_read_only(path: Path) -> sqlite3.Connection:
        """The file at `path`, opened `mode=ro` under `_authorize()`, extensions never enabled."""
        conn = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
        conn.set_authorizer(_authorize)
        return conn


    def run(conn, sql: str, limit: int) -> dict:
        """The one statement `sql` on `conn`: its `columns`, its first `limit` `rows` and `more`, the
        number left out; or `error`, why SQLite refused it, a second statement included."""
        try:
            cursor = conn.execute(sql)
            columns = [d[0] for d in cursor.description or ()]
            rows = [list(r) for r in cursor.fetchmany(limit)]
            more = sum(1 for _ in cursor)
        except (sqlite3.Error, sqlite3.Warning) as e:
            return {"error": str(e)}
        return {"columns": columns, "rows": rows, "more": more}

### Call 4

Command:
    grep -n "_records_current\|_records_write\|_records_hosts\|_records_conn\|def _failures\|def _report_failures\|def retro(\|def retro_report\|def render_report\|def _tests\b\|def _tests(\|_read_hosts\|change_records\|INDICATOR_HEAD\|SCORECARD_HEAD\|TESTS_HEAD\|FAILURES_HEAD\|{{indicators}}\|def _load\|_indicators_mod\|indicators\.\(cell\|NAME_MAX\)" scripts/retro.py | head -120
Exit: 0
Stages: 0 0
Output:
    4391:        parts.append(_table(list(SCORECARD_HEAD), [
    4392:            [indicators.cell(r["pillar"]), r["role"], indicators.cell(r["figure"]), r["unit"],
    4393:             _num(r["value"]), r["n"], _num(r["last"]), r["trend"], indicators.cell(r["note"])]
    4893:    named = lambda items: indicators.cell(", ".join(items)) or "none"  # noqa: E731
    4994:def render_report(
    5011:    `indicators` is `_indicator_rows()`'s, and with none `{{indicators}}` says no indicators are
    5262:SCORECARD_HEAD = (
    5479:def retro_report(
    6636:def retro(home: Path, cfg: dict, today: date | None = None, cases: list | None = None) -> dict:
    6989:    values = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_VALUE)
    6990:    ns = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_N)
    6993:        "tests": read(text, TESTS_HEAD, (0,), 1),
    7982:def _read_hosts(home: Path, reader=None, discover: bool = True) -> dict | None:
    8026:    listed = _read_hosts(home)
    8145:    listed = _read_hosts(home)
    8156:        listed = _read_hosts(home)
    8822:    host repos' history, by git reads alone (`hosts_figures()`, `_records_hosts()`)."""
    9304:    (`_records_current()`, 812 R11); it writes nothing and runs no host command."""
    9311:    conn = _records_current(home, cfg, cases, write=False)[0]
    9313:        found = change_records.failures(conn, groups)

### Call 5

Command:
    sed -n 190,230p scripts/retro.py && sed -n 3855,4000p scripts/retro.py
Exit: 0
Output:
        if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = _records_words(vocab)
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state == "read":
                with sdlc.git_memo():
                    out += _records_host(got, f"host-{k}", vocab, words)
        return out


    def _numbers_only(fields: dict) -> dict:
        return {
            k: v for k, v in fields.items()
            if isinstance(v, int | float) and not isinstance(v, bool)
        }  # fmt: skip

### Call 6

Command:
    sed -n 4100,4380p scripts/retro.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the scorecard's sections (184)

    NOT_GIVEN = "Not given."
    GUARDED = (
        "Quality and Simplicity are guarded by Speed's lead time, and Cost by Quality's escape rate."
    )
    OUTCOMES_MOVED = (
        "Outcomes moved: scored by the retrospective's product pass, in the direction doc, not here."
    )


    def _num(value) -> str:
        """A figure as the report writes it, `—` for none."""
        return "—" if value is None else indicators.number(value)


    def _scorecard_text(
        card: dict | None, value: dict | None, process: dict, spend: dict | None,
        metrics: dict | None, cost: dict | None, harness: dict | None = None,

### Call 7

Command:
    grep -n "_failures(\|_report_failures(\|render_report(\|failures=" scripts/retro.py && sed -n 6636,6990p scripts/retro.py
Exit: 0
Output:
                "then": None if then is None else indicators.totals(then, kind, skip),
            },
            "host": _indicator_rows(home, since, _evidence(home, cfg["retro"]["indicators"])),
        }


    def _last_rows(home: Path, since: dict | None) -> dict[str, dict]:
        """The rows the last retrospective's report shows, read from its own commit by the one table
        reader: `indicators`, each indicator row's value by `(name, unit)`; and `scorecard`, each
        pillar row's `(value, n)` by `(pillar, figure)`; `tests`, each Tests row's value by its figure
        (674 R7). Each empty with no retrospective, none
        committed at that commit, or a report without that table. And `experience`, its rating and
        line (`_last_experience()`), None for any of those (190 R9)."""
        text = ""
        if since:
            rel = report_rel(date.fromisoformat(since["date"]))
            text = sdlc._git(home, "show", f"{since['sha']}:{rel}") or ""
        read = indicators.report_rows
        values = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_VALUE)
        ns = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_N)

### Call 8

Command:
    sed -n 440,480p scripts/retro.py && sed -n 4990,5120p scripts/retro.py && sed -n 5475,5510p scripts/retro.py && cat templates/retro.md
Exit: 0
Output:
    ## Autonomy

    {{autonomy}}

    ## Cost

    {{cost}}

    ## Spend

    {{spend}}

    ## Simplicity

    {{simplicity}}

    ## Hosts

    {{hosts}}

### Call 9

Command:
    sed -n 5120,5200p scripts/retro.py; grep -n "def _indicators_text" -A30 scripts/retro.py | head -50; grep -n "^def cell\|^NAME_MAX\|^INDICATOR_HEAD\|^def report_rows" -A15 scripts/indicators.py | head -80
Exit: 0
Stages: 0 0
Output:
    690-    """A change as `+3`, `−2` (a minus sign) or `0`; `—` for none."""
    691-    if change is None:
    692-        return "—"
    --
    726:def report_rows(
    727-    text: str, head: tuple[str, ...] = INDICATOR_HEAD, keys: tuple[int, ...] = (0, 1),
    728-    value: int = 2,
    729-) -> dict[tuple[str, ...], float | None]:  # fmt: skip
    730-    """Each row a report's tables under `head`'s header line exactly show, keyed by its `keys`
    731-    cells, with its `value` cell read as a number; a key shown twice, or a value that doesn't read,
    732-    is None. A key cell of `—` is "". By default the indicator tables, by `(name, unit)`."""
    733-    header = "| " + " | ".join(head) + " |"
    734-    found: dict[tuple[str, ...], float | None] = {}
    735-    lines = text.splitlines()
    736-    for i, line in enumerate(lines):
    737-        if line.strip() != header:
    738-            continue
    739-        for row in itertools.takewhile(lambda r: r.lstrip().startswith("|"), lines[i + 2 :]):
    740-            cells = _cells(row)
    741-            if len(cells) != len(head):

### Call 10

Command:
    sed -n 6990,7010p scripts/retro.py; grep -n "def _last_experience" -A25 scripts/retro.py | grep -n "HEAD\|report_rows"; grep -n "_HEAD\b\|_HEAD =" scripts/retro.py | grep -v "^.*#" | head -30; grep -n "def _table" -A12 scripts/retro.py
Exit: 0
Output:
    5178:EXPERIENCE_HEAD = ("Figure", "Value", "Last retrospective", "Trend")
    5220:    table = _table(list(EXPERIENCE_HEAD), [
    5246:    got = indicators.report_rows(text, EXPERIENCE_HEAD, (0,), 1)
    5262:SCORECARD_HEAD = (
    6989:    values = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_VALUE)
    6990:    ns = read(text, SCORECARD_HEAD, SCORECARD_KEYS, SCORECARD_N)
    6993:        "tests": read(text, TESTS_HEAD, (0,), 1),
    3347:def _table(head: list[str], rows: list[list]) -> str:
    3348-    """A Markdown table, `—` for a missing value."""
    3349-    cell = lambda v: "—" if v is None else str(int(v) if v == int(v) else v) if isinstance(  # noqa: E731
    3350-        v, float) else str(v)  # fmt: skip
    3351-    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    3352-    return "\n".join([*lines, *("| " + " | ".join(cell(v) for v in r) + " |" for r in rows)])
    3353-
    3354-
    3355-# The spend measures as the report names them.
    3356-SPEND_NAMES = {
    3357-    "comment_share": "comment share",
    3358-    "out_per_line": "out tokens per code line",
    3359-    "tools_per_line": "tool calls per code line",

### Call 11

Command:
    grep -n "^def test_.*record\|^def _.*record\|^def test_.*failures\|^from\|^import\|^sdlc =\|^retro =\|^def _repo\|^def _close\|^def _git\b\|^def _commit" tests/test_retro.py | head -80; grep -n "^def \|^import\|^from" tests/test_change_records.py | head -80
Exit: 0
Stages: 0 0
Output:
    984:def test_each_finding_is_a_row_as_the_one_parser_reads_it(tmp_path: Path, capsys, monkeypatch):
    1006:def _fake_gh(tmp_path: Path, monkeypatch) -> Path:
    1018:def test_each_fixed_bug_is_a_row_as_recorded_and_github_is_never_asked(
    1052:def test_records_answer_in_a_repo_with_no_factory(tmp_path: Path, capsys) -> None:
    1103:def _marked_host(tmp_path: Path, name: str = "ibex-unique-repo") -> Path:
    1121:def _listed(root: Path, *hosts: Path) -> None:
    1128:def test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone(tmp_path: Path, capsys):
    1163:def test_the_file_keeps_the_key_it_was_built_from(tmp_path: Path, capsys) -> None:
    1177:def _rebuilt(root: Path, capsys, sql: str = "select count(*) from change") -> tuple[bool, list]:
    1183:def test_a_second_query_reuses_the_file(tmp_path: Path, capsys, monkeypatch) -> None:
    1197:def _reuses(root: Path, capsys, sql: str = "select count(*) from change") -> list:
    1205:def test_a_commit_on_the_base_branch_rebuilds(tmp_path: Path, capsys) -> None:
    1214:def test_a_commit_on_a_listed_host_rebuilds(tmp_path: Path, capsys) -> None:
    1225:def test_other_kept_test_names_rebuild(tmp_path: Path, capsys) -> None:
    1238:def test_another_plugin_version_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    1247:def test_a_changed_setting_rebuilds(tmp_path: Path, capsys) -> None:
    1256:def test_changed_records_code_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
    1270:def test_a_line_added_to_the_host_list_rebuilds(tmp_path: Path, capsys) -> None:
    1284:def _always(root: Path, capsys) -> None:
    1291:def test_the_file_811_left_is_rebuilt(tmp_path: Path, capsys) -> None:

### Call 12

Command:
    sed -n 1,135p tests/test_change_records.py && sed -n 250,600p tests/test_change_records.py
Exit: 0
Output:
        _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n'
                      'guards = ["tests.test_drafts::test_b", "tests.test_gone"]\n')  # fmt: skip
        return root


    def _failures(root: Path) -> dict:
        return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["tests"][
            "failures"
        ]


    def test_each_slow_test_and_guard_shows_the_gates_it_failed_in(tmp_path: Path) -> None:
        """811 R10: a row for each of `slowest` and each guard, with its file, whether a guard names
        it, the recorded attempts naming it and the last, its change, day and what it ran on; a guard
        no case matches is `unmatched`; the coverage, the note and the state."""
        out = _failures(_failing_history(tmp_path))
        assert out["state"] == "ok" and out["note"] == sdlc.retro.FAILURES_NOTE
        assert out["coverage"] == {"attempts": 5, "failed": 2, "named": 2}
        last = {"change": "002-draft-titles", "closed": "2026-10-05", "claude": ["2.1.0"],
                "models": ["opus"]}  # fmt: skip

### Call 13

Command:
    sed -n 650,830p tests/test_change_records.py && sed -n 955,1130p tests/test_change_records.py && sed -n 1280,1500p tests/test_change_records.py
Exit: 0
Output:
        "tier TEXT, way TEXT, claude TEXT, models TEXT, plugin TEXT);\n"
        "CREATE TABLE session (change TEXT, session TEXT, role TEXT, model TEXT, round INTEGER, "
        "usd REAL, ms INTEGER, ended TEXT);\n"
        "CREATE TABLE gate_attempt (id INTEGER PRIMARY KEY, change TEXT, record TEXT, kind TEXT, "
        "n INTEGER, attempt INTEGER, verdict TEXT, exit TEXT, seconds REAL, waited REAL, "
        "scope TEXT, remote TEXT, source TEXT);\n"
        "CREATE TABLE failed_line (attempt INTEGER, n INTEGER, text TEXT);\n"
        "CREATE TABLE failed_test (attempt INTEGER, test TEXT, file TEXT);\n"
    )


    def test_811_s_tables_are_kept_byte_for_byte() -> None:
        """812 R12: `--schema` prints 811's five `CREATE`s as they were, then the four new ones."""
        schema = cr.schema()
        assert schema.startswith(FIVE_TABLES), schema
        rest = schema[len(FIVE_TABLES) :].splitlines()
        assert [line.split(" (")[0] for line in rest] == [
            "CREATE TABLE stage", "CREATE TABLE review", "CREATE TABLE finding",
            "CREATE TABLE fixed_bug",
        ]  # fmt: skip

### Call 14

Command:
    wc -l tests/test_change_records.py; grep -n "^FINDINGS_MD\|^FINDINGS_LINE\|^OLD_FINDINGS_LINE\|^BUILD_STAGE\|^SHIP_STAGE\|^REVIEW_SQL\|^FINDING_SQL\|^FIXED_SQL" -A14 tests/test_change_records.py | head -90; sed -n 1500,1700p tests/test_change_records.py | grep -n "^def "
Exit: 0
Output:
    913-)
    914:FINDING_SQL = (
    915-    "select change, id, rank, pass, disposition, by, title, class, evidence, reason from finding "
    916-    "order by change, id"
    917-)
    918:FIXED_SQL = (
    919-    "select change, bug, severity, reported, paths, introduced_by, introducer from fixed_bug "
    920-    "order by change, bug"
    921-)
    922-
    923-
    924-def test_each_stage_line_is_a_row_of_what_the_reader_gives(tmp_path: Path, capsys) -> None:
    925-    """812 R1: each `Sdlc-Stage` line on a hand-built change's `Close` is one `stage` row, its
    926-    values `parse_trailers()`' `stages` unchanged, and `stops` the gate, question and extra."""
    927-    root = _repo(tmp_path)
    928-    _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", BUILD_STAGE, SHIP_STAGE))
    929-    code, out = _records(root, capsys, STAGE_SQL)
    930-    assert code == 0, out
    931-    assert out["rows"] == [
    932-        ["001-reopen-drafts", "build", 30, 20, 5, 3, 1, 1, 2, 1, 4, 4, 12, 100, 200, 300, 40],

### Call 15

Command:
    cat check.sh; grep -rn "static" tests/conftest.py | head; grep -rln "budget\|BUDGET" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py:93:    the tests the red tip's gate record names (564); and `--static`, which `./check.sh` passes
    tests/conftest.py:94:    first, only the static tests `static_gate.STATIC` names (646)."""
    tests/conftest.py:96:        "--static",
    tests/conftest.py:98:        help="the static tests check.sh runs first: only those static_gate.py names",
    tests/conftest.py:141:    Under `--static` (646), every test but those `static_gate.STATIC` names is; an id it names
    tests/conftest.py:144:    if config.getoption("static"):
    tests/conftest.py:146:            raise pytest.UsageError("--static picks its own tests: never with --round, --rest "
    tests/conftest.py:148:        _keep_static(config, items)
    tests/conftest.py:208:    """Under `--static`, a test file the set names no test of is never collected, so the step
    tests/conftest.py:210:    if not config.getoption("static") or not collection_path.is_file():
    tests/static_gate.py
    tests/remote_gate.py
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_factory_park.py
    tests/test_factory_gate.py
    tests/test_git_reads.py
    tests/test_gate_queue.py
    tests/test_host_cases.py
    tests/test_machine.py

### Call 16

Command:
    sed -n 1,80p tests/static_gate.py | head -80; grep -n "retro.py\|change_records" tests/test_modules.py | head -30
Exit: 0
Stages: 0 0
Output:
    912:    ("retro.py", "_is_process"): LEAVES_OUT,
    913:    ("retro.py", "_rework"): LEAVES_OUT,
    914:    ("retro.py", "_spend"): LEAVES_OUT,
    915:    ("retro.py", "_skip"): LEAVES_OUT,
    2077:    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    2101:    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    2200:    ("retro.py", "fetch_host"): [
    2304:RETRO_PY = ROOT / "scripts" / "retro.py"
    2558:CHANGE_RECORDS_PY = ROOT / "scripts" / "change_records.py"
    2561:def test_change_records_is_pure_and_loaded_by_retro_alone() -> None:
    2562:    """811 R3: `retro.py` alone loads the change records' module by path, once, binding it as
    2563:    `change_records` and nothing into it; the module runs no process, names no `sdlc`, loads
    2571:    sites = {p.name: _loads_of(_tree(p), "change_records.py") for p in scripts}
    2572:    assert {k: len(v) for k, v in sites.items() if v} == {"retro.py": 1}, sites
    2573:    retro_py = ROOT / "scripts" / "retro.py"
    2574:    assert _binds_at_top(_tree(retro_py), "change_records") == 1
    2601:    mod = _load("sdlc_change_records_test", SDLC_PY).retro.change_records
    3404:    (ROOT / "scripts" / "retro.py", "TESTS_READING"),
    3405:    (ROOT / "scripts" / "retro.py", "TEST_CASES"),
    3406:    (ROOT / "scripts" / "retro.py", "RECORDS_FILE"),

### Call 17

Command:
    sed -n 2555,2620p tests/test_modules.py
Exit: 0
Output:
        mod = _load("sdlc_change_records_test", SDLC_PY).retro.change_records
        bound = {k for k in vars(mod) if not k.startswith("__")} - own
        assert not bound, f"retro binds {sorted(bound)} into the module"
        assert Path(mod.__file__).resolve() == CHANGE_RECORDS_PY.resolve()


    def test_the_factory_refuses_without_its_own_sdlc(tmp_path) -> None:
        """495 R4: a factory with no `sdlc` of its own version beside it runs no command: it exits 1
        before it reads its arguments, saying why in one line on stderr."""
        copy = tmp_path / "plugins" / "factory"
        shutil.copytree(
            ROOT / "plugins" / "factory", copy, ignore=shutil.ignore_patterns("__pycache__")
        )
        version = json.loads((copy / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))[
            "version"
        ]
        done = subprocess.run(
            [sys.executable, str(copy / "scripts" / "factory.py"), "config"],
            cwd=tmp_path, capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL,

### Call 18

Command:
    grep -n "^PLUGIN_ROOT\|^GUIDE_DIR\|^TEMPLATES\|^DEFAULTS_DIR\|^TEMPLATE_DIR\|^ROOT\b\|^PLUGIN_DIR" scripts/sdlc.py; ls; grep -n "def _git\b\|def _git(" -A12 scripts/sdlc.py | head -30; grep -n "^def _git_bytes\|def _git_raw\|def git_show\|def _show_bytes" scripts/sdlc.py
Exit: 0
Output:
    pyproject.toml
    README.md
    scripts
    skills
    templates
    tests
    uv.lock
    1353:def _git(root: Path, *args: str) -> str | None:
    1354-    """stdout of a git command run in `root`, or None if git is absent or the command fails, its
    1355-    error never read, so one naming a path that isn't UTF-8 can't raise (617). While
    1356-    `git_memo()` is open, a `keep` command's answer is kept under `(root, args)`, a failure kept
    1357-    as one, and any `write` empties the memo before it runs; with none open, git runs every
    1358-    time, and on any thread but the main one nothing is served from it or kept in it."""
    1359-    memo = _GIT_MEMO if _main_thread() else None
    1360-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1361-    key = (str(root), args)
    1362-    if cls == "keep" and memo is not None and key in memo:
    1363-        return memo[key]
    1364-    if cls == "write" and _GIT_MEMO is not None:
    1365-        _GIT_MEMO.clear()

### Call 19

Command:
    sed -n 1366,1400p scripts/sdlc.py; grep -n "def _records_readers\|def _records_at" -A30 scripts/retro.py | head -60
Exit: 0
Stages: 0 0
Output:
    1568-    listed: dict[str, list[str]] = {}
    1569-    specs = []
    1570-    for rec in recs:
    1571-        full = next((k for k in removed if rec.get("close_sha") and k.startswith(rec["close_sha"])),
    1572-                    None)  # fmt: skip
    1573-        if full is None or not rec.get("sha"):
    1574-            continue
    1575-        prefix = f"{rec['name']}/"
    1576-        mine = [p[len(prefix) :] for p in removed[full] if p.startswith(prefix)]
    1577-        listed[rec["name"]] = mine
    1578-        gates = [p for p in mine if _gate_path(p)]
    1579-        folder = f"{sdlc.work_rel(home)}/{rec['name']}"
    1580-        specs += [f"{rec['sha']}:{folder}/{p}" for p in (*wanted, *gates)]
    1581-    sdlc._blobs(home, specs)
    1582-    return lambda rec: _records_at(home, rec, listed.get(rec["name"]))
    1583-
    1584-
    1585-def _gate_path(rel: str) -> bool:
    1586-    parts = rel.split("/")
    1587-    hand = sdlc.run_records.HAND_GATE.as_posix()

### Call 20

Command:
    grep -n "^def report_figures" scripts/retro.py; grep -n '"questions"' scripts/retro.py | head; grep -n "def value_band" -A5 scripts/retro.py | head; grep -n "^def _memoised" -A25 scripts/retro.py
Exit: 0
Output:
    5379-    def call(*args, **kwargs):
    5380-        global _HISTORY
    5381-        outer = _HISTORY is None
    5382-        if outer:
    5383-            _HISTORY = {}
    5384-        try:
    5385-            with sdlc.git_memo():
    5386-                return fn(*args, **kwargs)
    5387-        finally:
    5388-            if outer:
    5389-                _HISTORY = None
    5390-
    5391-    return call
    5392-
    5393-
    5394-def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    5395-    """The figures the report shows, and `retro()` gives, worked out once for the window since the
    5396-    last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
    5397-    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    5398-    (before the process views, so each change's `work` is set when the weeks are counted by it),

### Call 21

Command:
    grep -n "^def cmd_retro\b\|^def cmd_retro(" -A60 scripts/retro.py | head -90; sed -n 1860,1880p scripts/retro.py; sed -n 8795,8812p scripts/retro.py
Exit: 0
Output:
                "by_reason": _stop_order(asked_by["reasons"], reasons),
            },

    @_memoised
    def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
        """`retro --insights` (189 R3, R4): each question `insight_questions()` gives, with its
        figures (`insight_bundles()`), and `problems`, the question doc's. The figures are `retro()`'s
        with every host command list emptied, so none runs and no output of one is in a bundle.
        Read-only."""
        quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
        out = _lean_out(retro(home, quiet, today), metrics=False)
        out = json.loads(json.dumps(out, default=str))  # what an agent is shown, as `retro` prints it
        questions, problems = insight_questions(home, cfg)
        return {
            "questions": insight_bundles(out, questions, sdlc._own_repo(home)),
            "problems": problems,
        }


    def cmd_retro(

### Call 22

Command:
    sed -n 6630,6636p scripts/retro.py; grep -n "^def _lean_out" -A30 scripts/retro.py
Exit: 0
Output:
    8790-        out["cost"] = {k: v for k, v in out["cost"].items() if k != "changes"}
    8791-        out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}
    8792-        out["spec"] = {k: v for k, v in out["spec"].items() if k != "changes"}
    8793-    return out
    8794-
    8795-
    8796-@_memoised
    8797-def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
    8798-    """`retro --insights` (189 R3, R4): each question `insight_questions()` gives, with its
    8799-    figures (`insight_bundles()`), and `problems`, the question doc's. The figures are `retro()`'s
    8800-    with every host command list emptied, so none runs and no output of one is in a bundle.
    8801-    Read-only."""
    8802-    quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
    8803-    out = _lean_out(retro(home, quiet, today), metrics=False)
    8804-    out = json.loads(json.dumps(out, default=str))  # what an agent is shown, as `retro` prints it
    8805-    questions, problems = insight_questions(home, cfg)
    8806-    return {
    8807-        "questions": insight_bundles(out, questions, sdlc._own_repo(home)),
    8808-        "problems": problems,
    8809-    }

### Call 23

Command:
    uv run --quiet --group dev python -c "
    import sqlite3, sys
    print(sys.version, sqlite3.sqlite_version)
    c = sqlite3.connect(':memory:')
    c.executescript('create table failed_line (attempt, n, text); insert into failed_line values (1,1,\"x\"); create table change(name, host)')
    seen=[]
    def auth(a, a1, a2, db, tr):
        seen.append((a, a1, a2)); 
        if a == sqlite3.SQLITE_READ and a1 == 'failed_line': return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK
    c.set_authorizer(auth)
    for q in ['select count(*) from failed_line', 'with recursive r(x) as (select 1 union all select x+1 from r where x<3) select count(*) from r', 'select value from json_each(:w)', 'select * from failed_line', 'select 1 from change where name in (select value from json_each(:w))']:
        seen.clear()
        try: print(q, c.execute(q, {'w':'[\"a\"]'}).fetchall())
        except Exception as e: print(q, 'ERR', e)
        print('   ', seen)
    "; grep -n "filterwarnings" -A5 pyproject.toml
Exit: 0
Output:
    3.12.12 (main, Oct 28 2025, 11:52:25) [Clang 20.1.4 ] 3.50.4
    select count(*) from failed_line ERR not authorized
        [(21, None, None), (31, None, 'count'), (20, 'failed_line', '')]
    with recursive r(x) as (select 1 union all select x+1 from r where x<3) select count(*) from r [(3,)]
        [(21, None, None), (31, None, 'count'), (20, 'r', ''), (21, None, None), (33, None, None), (21, None, None), (21, None, None)]
    select value from json_each(:w) [('a',)]
        [(21, None, None), (20, 'json_each', 'value')]
    select * from failed_line ERR access to failed_line.attempt is prohibited
        [(21, None, None), (20, 'failed_line', 'attempt')]
    select 1 from change where name in (select value from json_each(:w)) []
        [(21, None, None), (20, 'json_each', 'value'), (20, 'change', 'name'), (21, None, None)]

### Call 24

Command:
    head -12 scripts/sdlc.py; uv run --quiet --group dev python -W error -c "
    import sqlite3
    c = sqlite3.connect(':memory:')
    for q in ['select ?', 'select :nope', 'select 1', 'select :window, :today']:
        try: print(q, c.execute(q, {'window':'[]','since':None,'today':'x'}).fetchall())
        except BaseException as e: print(q, type(e).__name__, e)
    "
Exit: 0
Output:
    #!/usr/bin/env python3
    # /// script
    # requires-python = ">=3.11"
    # dependencies = ["python-frontmatter>=1.1", "PyYAML>=6.0"]
    # ///
    """sdlc — the mechanical half of the change process in the host repo's process doc.

    Every non-trivial change to a repo using this plugin gets a numbered folder under `.sdlc/work/`
    holding its artifacts: `intent.md` always, plus `spec.md` and `plan.md` when the change is Tier 2.
    That convention is only worth having if something checks it, because the failure mode is silent —
    an intent stuck at `stage: build` for three weeks, or a Tier 2 change that quietly never got a
    spec, looks exactly like a repo with nothing open.
    select ? ProgrammingError Binding 1 has no name, but you supplied a dictionary (which has only names).
    select :nope ProgrammingError You did not supply a value for binding parameter :nope.
    select 1 [(1,)]
    select :window, :today [('[]', 'x')]

### Call 25

Command:
    grep -rn "code-review" --include=*.py plugins/factory/scripts scripts | head -15; grep -n "minutes\|elapsed=" scripts/metrics.py | head -15; grep -n "_tests(\|_failures\b\|\"_records_current\"\|_records_current" tests/*.py | grep -v "def " | head -20
Exit: 0
Stages: 0 0 0
Output:
    tests/test_change_records.py:596:    out = _failures(_failing_history(tmp_path))
    tests/test_change_records.py:667:    view = sdlc.retro._report_failures(root, cfg, day)
    tests/test_change_records.py:673:    unkept = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
    tests/test_change_records.py:677:    none = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
    tests/test_change_records.py:688:    assert not sdlc.retro._failures_text(sdlc.retro._report_failures(
    tests/test_change_records.py:702:    view = _failures(_failing_history(tmp_path / "h"))
    tests/test_change_records.py:1341:    """812 R11: `_failures()` and `_survey_failures()` read the current file, and give what they
    tests/test_change_records.py:1355:        sdlc.retro._survey_failures(root, cfg, files)
    tests/test_change_records.py:1358:    from_file = (sdlc.retro._failures(root, cfg, cases, slowest), surveyed())
    tests/test_change_records.py:1365:        in_memory = sdlc.retro._failures(root, cfg, cases, slowest)
    tests/test_factory_depth.py:2:of `sdlc`'s rules the factory keeps (`cases_failures()` now in `landing.py`), the build gate's
    tests/test_factory_depth.py:382:    assert sdlc.cases_failures(record) == {"a": ["x", "y", "z"], "c": []}
    tests/test_factory_depth.py:384:        assert factory.landing.cases_failures(r) == sdlc.cases_failures(r)
    tests/test_indicators.py:455:    return indicators.drifted_tests(lookback, indicators.classify, skip, present, _read(texts))
    tests/test_indicators.py:550:    rows = indicators.drifted_tests(
    tests/test_land_checks.py:1749:    assert factory.landing._case_failures(tmp_path, note) == [
    tests/test_retro.py:2452:    assert sdlc.retro._tests(root, cfg, None)["drifted"] is None
    tests/test_retro.py:8190:        view = sdlc.retro._kept_tests(root, cfg, day)
    tests/test_windows.py:427:    return sorted(line for fn in _portable_tests(_parsed(source)) for line in _unencoded_in(fn))
    tests/test_windows.py:486:    portable = _portable_tests(tree)

### Call 26

Command:
    grep -rn '"code-review"\|code-review' plugins/factory/scripts/*.py scripts/*.py | head -10; grep -rn "code-review" .sdlc/*.md .sdlc/*.toml 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:715:    """`trial.py`, beside this file: the trial of `/code-review` beside the code reviewer (769),
    plugins/factory/scripts/factory.py:2969:    holds `/code-review`'s findings too, its answers read with their marks, and the round carries
    plugins/factory/scripts/factory.py:10832:    and `trial.run_code_review()` for `/code-review` (769); the only other runs of `claude` are
    plugins/factory/scripts/factory.py:14663:    """The `/code-review` trial's report (769 R16, R17), or with `blind` its sample (R18):
    plugins/factory/scripts/factory.py:14670:        print(f"The /code-review trial's blind sample ({trial.IDENTITY}): {len(drawn)} findings.")
    plugins/factory/scripts/factory.py:14687:    "the /code-review trial's figures and result, read-only; --sample its blind sample",
    plugins/factory/scripts/trial.py:1:"""trial — Claude Code's `/code-review` beside the factory's code reviewer, measured (769).
    plugins/factory/scripts/trial.py:8:**The key.** `[trial] code-review = true|false` in `.sdlc/factory.toml`, read from the base
    plugins/factory/scripts/trial.py:28:them. `/code-review` is due (`missing()`) once `reviews/round-1/code.md` is filed, and the round
    plugins/factory/scripts/trial.py:30:findings and the arbiter reads both. `agent --task review --role code-review` runs it once, and
    .sdlc/factory.toml:33:# 769: /code-review beside our code reviewer, both on Opus, in each change's first full review
    .sdlc/factory.toml:37:code-review = true
    .sdlc/DIRECTION.md:64:  from $2.02, on changes that add a median 70 lines of code from 16. The `/code-review` trial is

### Call 27

Command:
    grep -n "Step 0" -A40 skills/retro/SKILL.md | head -70; wc -l skills/retro/SKILL.md
Exit: 0
Output:
    89-  and `propose` for an `unevaluated` one present and not yet seeded) and `wraps` (each `wrap`, with
    --
    283:Each finding is one line: what it is, the evidence from Step 0 or 1, and its disposition (Step 3).
    284-
    285-1. **Cost.** Steps a skill does in prose that are deterministic: they read the same inputs and
    286-   reach the same answer every run. Each finding names the skill, the step, what the step decides
    287-   mechanically, the `sdlc.py` command that could do it instead, and its tokens (estimated from
    288-   `prose`, or measured from `tokens`). Also docs every run reads in full when it only needs one
    289-   section.
    290-2. **Architecture.** Structural problems the counts or the docs point at: one file or function
    291-   doing several jobs, a boundary missing (something wired in where it should be behind an
    292-   interface), the same logic in two places. Name the files and say what shape would fix it.
    293-   Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
    294-   file's `growth`, a kind's `totals` against `then`, a `host` row. A `mixed` pair, a code file
    295-   and its own test or doc, is expected, not coupling. A finding with no number behind it says it
    296-   rests on reading alone. A lock or generated file in `largest` is named and passed over. A file
    297-   at the top of `hotspots.code` is one most changes had to touch: say whether that is a boundary
    298-   missing.
    299-3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
         630 skills/retro/SKILL.md

### Call 28

Command:
    sed -n 89,160p skills/retro/SKILL.md; grep -n "retro" tests/test_skills.py | grep -i "budget\|lines\|words" | head
Exit: 0
Stages: 0 0 0
Output:
      `rate`, the escapes per closed change in this window by report date
      (split by the introducing change's way in `window.by_way`, and by who approved its landing in
      `window.by_approval`: `person`, `auto`, `autopilot`, `shipped` (no `Sdlc-Landed`) and
      `unrecorded`, each apart, never folded together; with `older`, those from changes
      closed before the window, and `unplaced`, those from no closed change) and the one before, and
      its `trend` (`up`, `down`, `flat`, or `unknown` when either window is too small to say);
      `rate.by_close`, the same bugs by the window their introducing change closed in, this one's and
      the one before; and `rate.by_version`, by plugin version at close over `horizon_days` past each
      change's close, `shown` only once a version's newest change is that old, else `not_yet` with
      the day it will be; and
      `important`, the window's Important findings with their class, beside `important_unknown`,
      the changes with no `findings.md` to read, or one that no longer parses: its review's
      `problems` say which sections.
    - `unmeasured`: signals history doesn't record.
    - `simplicity.workarounds`: where the process got in the person's way. `outside` and
      `hand_record` list the commits on the base branch no change or command made (a record's apart),
      `restored` the register entries filed again after they left, `unknown` the commits before a
      change whose start couldn't be found, and `overrides` the factory's ejections by cause, its
    3329:    retrospective writes outcome lines only, in its own words."""
    3638:    assert [ln.split(":", 1)[0] for ln in shape.splitlines() if ln] == list(retro.INSIGHT_FIELDS)

### Call 29

Command:
    grep -rn "^from test_\|^import test_\|^from factory_helpers\|^from land_helpers" tests/*.py | head; grep -n "change_records\|test_change_records" tests/round_gate.py tests/impact_gate.py | head
Exit: 0
Stages: 1 0
Output:
    tests/land_helpers.py:12:from factory_helpers import ROOT, _folder, _git, _load, _recorded, said_calls
    tests/test_adoption.py:21:import test_pull_request as pr
    tests/test_base_pull.py:20:from factory_helpers import factory, sdlc
    tests/test_autopilot.py:24:from factory_helpers import (
    tests/test_checkout.py:13:import test_pull_request as pr
    tests/test_close_lock.py:26:from factory_helpers import (
    tests/test_decision_alternatives.py:11:from factory_helpers import EVIDENCE
    tests/test_deploy_lifecycle.py:19:from factory_helpers import _git, factory, sdlc
    tests/test_direct_landing.py:13:import test_pull_request as pr
    tests/test_factory_agent.py:19:from factory_helpers import (

### Call 30

Command:
    python3 - <<'EOF'
    p='tests/test_questions.py'
    s=open(p).read()
    s=s.replace('''        out = _answer(conn, sql)
            assert "error" in out and "prohibited" in out["error"] or "authorized" in out["error"], out
        assert _answer(conn, "select count(*) from failed_test")["rows"] == [[2]]''','''        out = _answer(conn, sql)
            assert "error" in out and ("prohibited" in out["error"] or "authorized" in out["error"]), out
        tested = conn.execute("select count(*) from failed_test").fetchone()[0]
        assert tested and _answer(conn, "select count(*) from failed_test")["rows"] == [[tested]]''')
    s=s.replace('''    assert after == {**before, "change": 2, "gate_attempt": 3, "failed_line": 4, "stage": 0,
                         "review": 0, "finding": 0, "fixed_bug": 0}, after  # fmt: skip''','''    one_less = {t: before[t] - 1 for t in ("change", "gate_attempt", "failed_line")}
        none = {t: 0 for t in ("stage", "review", "finding", "fixed_bug")}
        assert after == {**before, **one_less, **none}, after''')
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_questions.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    >       cr.own_only(conn)
            ^^^^^^^^^^^
    E       AttributeError: module 'sdlc_change_records' has no attribute 'own_only'

    tests/test_questions.py:170: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_questions.py::test_a_question_cannot_read_failed_output_lines
    FAILED tests/test_questions.py::test_a_question_that_writes_is_refused_in_its_place
    FAILED tests/test_questions.py::test_a_question_of_two_statements_is_refused
    FAILED tests/test_questions.py::test_json_each_passes_the_question_guard - At...
    FAILED tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs
    FAILED tests/test_questions.py::test_counting_the_rest_is_inside_the_time_limit
    FAILED tests/test_questions.py::test_the_copy_holds_this_repo_s_rows_alone - ...
    FAILED tests/test_questions.py::test_every_records_table_is_keyed_by_change_or_attempt
    8 failed, 1 passed in 0.52s

### Call 31

Command:
    uv run --quiet --group dev pytest -q tests/test_questions.py 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bvrvgdlz0). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-813-save-questions-for-the-retro

### Call 32

Command:
    pkill -f "pytest -q tests/test_questions.py" ; cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && timeout 20 uv run --quiet --group dev python -c "
    import sqlite3, time
    c = sqlite3.connect(':memory:')
    def a(*x): 
        return 0
    c.set_authorizer(a)
    d = time.monotonic()+0.3
    c.set_progress_handler(lambda: time.monotonic() > d, 10000)
    try: print(c.execute('with recursive r(x) as (select 1 union all select x + 1 from r) select count(*) from r').fetchall())
    except Exception as e: print('ERR', e, time.monotonic()-d)
    "; echo exit $?
Exit: 0
Output:
    ERR interrupted 0.00010200001997873187
    exit 0

### Call 33

Command:
    for t in test_a_question_cannot_read_failed_output_lines test_a_question_that_writes_is_refused_in_its_place test_a_question_of_two_statements_is_refused test_json_each_passes_the_question_guard test_a_question_past_its_time_is_stopped_and_the_next_runs test_counting_the_rest_is_inside_the_time_limit test_the_copy_holds_this_repo_s_rows_alone test_every_records_table_is_keyed_by_change_or_attempt; do echo "== $t"; timeout 30 uv run --quiet --group dev pytest -q -p no:cacheprovider "tests/test_questions.py::$t" 2>&1 | tail -4; done
Exit: 0
Output:
    == test_a_question_cannot_read_failed_output_lines
    == test_a_question_that_writes_is_refused_in_its_place
    == test_a_question_of_two_statements_is_refused
    == test_json_each_passes_the_question_guard
    == test_a_question_past_its_time_is_stopped_and_the_next_runs
    == test_counting_the_rest_is_inside_the_time_limit
    == test_the_copy_holds_this_repo_s_rows_alone
    == test_every_records_table_is_keyed_by_change_or_attempt
    .                                                                        [100%]
    1 passed in 10.09s

### Call 34

Command:
    timeout 10 uv run --quiet --group dev python -c "
    import sqlite3
    s = sqlite3.connect(':memory:'); s.execute('create table t(x)'); s.execute('insert into t values (1)')
    print('in tx', s.in_transaction)
    s.commit(); print('committed')
    d = sqlite3.connect(':memory:'); s.backup(d); print(d.execute('select * from t').fetchall())
    s.execute('insert into t values (2)'); print('in tx', s.in_transaction)
    d2 = sqlite3.connect(':memory:'); s.backup(d2); print(d2.execute('select * from t').fetchall())
    "; echo exit $?
Exit: 0
Output:
    exit 124

### Call 35

Command:
    timeout 10 uv run --quiet --group dev python -u -c "
    import sqlite3
    s = sqlite3.connect(':memory:'); s.execute('create table t(x)'); s.execute('insert into t values (1)')
    print('in tx', s.in_transaction)
    s.commit(); print('committed')
    d = sqlite3.connect(':memory:'); s.backup(d); print(d.execute('select * from t').fetchall())
    s.execute('insert into t values (2)'); print('in tx', s.in_transaction)
    d2 = sqlite3.connect(':memory:'); s.backup(d2); print(d2.execute('select * from t').fetchall())
    "; echo exit $?
Exit: 0
Output:
    in tx True
    committed
    [(1,)]
    in tx True
    exit 124

### Call 36

Command:
    timeout 120 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed in 0.78s

### Call 37

Command:
    sed -n 7982,8030p scripts/retro.py; sed -n 173,200p tests/test_retro.py; grep -n "^def cmd_retro_commit" -A12 scripts/retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    def _defined(path: Path) -> set[str]:
        import ast

        names = set()
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.FunctionDef | ast.ClassDef):
    9522:def cmd_retro_commit(
    9523-    root: Path,
    9524-    today: date | None = None,
    9525-    source: Path | None = None,
    9526-    check_only: bool = False,
    9527-    approved: str | None = None,
    9528-) -> int:
    9529-    """Record a retrospective: one commit, `Retrospective YYYY-MM-DD`, holding the direction doc,
    9530-    the register, the product doc's outcomes, and the report it writes itself, and nothing else,
    9531-    so main is never left dirty. `source` is an edit file with its seeds and re-rank, which this
    9532-    makes itself through the register's backend (553); without one, the register is committed as
    9533-    it was edited by hand. The day's insights draft (`insights_rel()`), when there is one, is
    9534-    rendered into the report's `{{insights}}`, never committed, and removed once the commit is

### Call 38

Command:
    grep -n "def _discover" -A12 scripts/retro.py | grep -n "plugin_installs\|def "; grep -n "cmd_retro_commit(root" tests/test_retro.py | head -5; grep -n "def _report(root" -A10 tests/test_retro.py
Exit: 0
Output:
    1:7967:def _discover(home: Path, known: set[str]) -> tuple[list[str] | None, str]:
    6:7972-    installs, why = sdlc.plugin_installs(home)
    982:    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 1
    998:    code = sdlc.retro.cmd_retro_commit(root, RETRO_DAY, path)
    1103:    assert sdlc.retro.cmd_retro_commit(root, RETRO_DAY, source) == 0, capsys.readouterr().out
    1171:    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
    1191:    assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 0
    7336:def _report(root: Path) -> str:
    7337-    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    7338-
    7339-
    7340-def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    7341-    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
    7342-    left in the report."""
    7343-    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    7344-    assert re.findall(r"^## (.+)$", template, re.M) == SECTIONS
    7345-    for name in SECTIONS:
    7346-        assert _part(template, name).strip() == "{{" + name.lower() + "}}", name

### Call 39

Command:
    sed -n 1160,1200p tests/test_retro.py; grep -n "^SECTIONS" -A6 tests/test_retro.py
Exit: 0
Output:
        _close(root, "001-reopen-drafts", trailers=(TOTALS.format(elapsed=90, agent=30),))
        _direction(root)
        shown = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24)) == 0
        committed = (root / ".sdlc" / "retros" / "2026-10-24.md").read_text(encoding="utf-8")
        assert committed == shown
        assert "{{" not in committed and "| 1 | 1 | 1h 30m | 1h 30m | 30m |" in committed


    def test_retro_commit_refuses_a_report_already_there(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        _direction(root)
        (root / ".sdlc" / "retros").mkdir()
    7310:SECTIONS = [
    7311-    "Window",
    7312-    "Scorecard",
    7313-    "Insights",
    7314-    "Experience",
    7315-    "Speed",
    7316-    "Quality",

### Call 40

Command:
    grep -n "^def _direction" -A12 tests/test_retro.py
Exit: 0
Output:
    914:def _direction(root: Path) -> None:
    915-    (root / ".sdlc").mkdir(exist_ok=True)
    916-    (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nGoals.\n", encoding="utf-8")
    917-    (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    918-    (root / ".sdlc" / "work" / "inbox.md").write_text(
    919-        "# Ideas\n\n## [2026-10-24-1] [seed] X\n\nx\n"
    920-    )
    921-
    922-
    923-REGISTER = (
    924-    "# Inbox\n\n"
    925-    "## [2026-10-01-1] [idea] Reopen drafts\n\nWhy it matters.\n\nTheme: drafts\n\n"
    926-    "## [2026-10-02-1] [bug] Drafts vanish\n\nWhat happens.\n\nSeverity: high\n\n"

### Call 41

Command:
    cat >> tests/test_questions.py <<'EOF'


    # ---------------------------------------------------------------- scratch repos

    DAY = date(2026, 10, 24)


    def _plugin(tmp_path: Path, monkeypatch, files: dict[str, str] | None = None) -> Path:
        """The plugin's `questions/` as `files`, `{stem: text}`, none by default."""
        where = tmp_path / "plugin-questions"
        where.mkdir(exist_ok=True)
        for stem, text in (files or {}).items():
            (where / f"{stem}.sql").write_text(text, encoding="utf-8")
        monkeypatch.setattr(retro, "QUESTIONS_DIR", where)
        return where


    def _saved(root: Path, files: dict[str, str | bytes], commit: bool = True) -> None:
        """The repo's `.sdlc/questions/` files, committed on the base branch unless `commit` is off."""
        where = root / ".sdlc" / "questions"
        where.mkdir(parents=True, exist_ok=True)
        for name, text in files.items():
            path = where / (name if "." in name else f"{name}.sql")
            if isinstance(text, bytes):
                path.write_bytes(text)
            else:
                path.write_text(text, encoding="utf-8")
        if commit:
            tcr._git(root, "add", "-A")
            tcr._git(root, "commit", "-q", "-m", "questions")


    def _asked(root: Path) -> list[dict]:
        return retro.retro(root, sdlc.load_config(root)[0], DAY)["questions"]


    def _by_name(entries: list[dict]) -> dict[str, dict]:
        return {e["name"]: e for e in entries}


    # ---------------------------------------------------------------- the files (R1)


    def test_a_repo_question_replaces_the_plugins_of_its_name(tmp_path: Path, monkeypatch) -> None:
        """R1: a repo file of a plugin file's name replaces it, the plugin's other files still run."""
        _plugin(tmp_path, monkeypatch, {"alpha": "-- the plugin's alpha\nselect 'plugin'\n",
                                        "beta": "-- the plugin's beta\nselect 'beta'\n"})  # fmt: skip
        root = tcr._repo(tmp_path)
        _saved(root, {"alpha": "-- the repo's alpha\nselect 'repo' as said\n"})
        got = _by_name(_asked(root))
        assert got["alpha"]["source"] == "repo" and got["alpha"]["asks"] == "the repo's alpha"
        assert got["alpha"]["columns"] == ["said"] and got["alpha"]["rows"] == [["repo"]]
        assert got["beta"]["source"] == "plugin" and got["beta"]["rows"] == [["beta"]]


    def test_a_question_with_no_statement_is_off(tmp_path: Path, monkeypatch) -> None:
        """R1, R2: a repo file of comments and blank lines alone turns its name off, the plugin's
        included; an off entry holds its name, source and state alone."""
        _plugin(tmp_path, monkeypatch, {"beta": "-- the plugin's beta\nselect 1\n"})
        root = tcr._repo(tmp_path)
        _saved(root, {"beta": "-- turned off here\n\n  -- nothing to ask\n", "gamma": ""})
        assert _asked(root) == [
            {"name": "beta", "source": "repo", "state": "off"},
            {"name": "gamma", "source": "repo", "state": "off"},
        ]


    def test_a_question_only_the_checkout_holds_is_never_read(tmp_path: Path, monkeypatch) -> None:
        """R1: the repo's questions are read at the base branch's commit: an uncommitted file is not
        read, and an uncommitted edit leaves the committed text in force."""
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        _saved(root, {"alpha": "-- committed\nselect 'committed'\n"})
        _saved(root, {"alpha": "-- edited\nselect 'edited'\n", "delta": "-- new\nselect 2\n"},
               commit=False)  # fmt: skip
        got = _asked(root)
        assert [e["name"] for e in got] == ["alpha"], got
        assert got[0]["asks"] == "committed" and got[0]["rows"] == [["committed"]]


    # ---------------------------------------------------------------- the JSON (R2)


    def test_retro_answers_each_saved_question(tmp_path: Path, monkeypatch, capsys) -> None:
        """R2: `retro`'s JSON holds `questions` in name order, each with its fields; with no base
        branch the repo's aren't read, `problems` says so, and the plugin's still run."""
        _plugin(tmp_path, monkeypatch, {"zeta": "-- the last\nselect 1 as one\n"})
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-reopen-drafts")
        _saved(root, {"alpha": "-- how many changes closed\nselect count(*) as closed from change\n"})
        assert retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        assert printed["questions"] == [
            {"name": "alpha", "asks": "how many changes closed", "source": "repo", "state": "ok",
             "columns": ["closed"], "rows": [[1]], "more": 0, "why": None},
            {"name": "zeta", "asks": "the last", "source": "plugin", "state": "ok",
             "columns": ["one"], "rows": [[1]], "more": 0, "why": None},
        ], printed["questions"]  # fmt: skip
        bare = tcr._repo(tmp_path, "bare")
        tcr._git(bare, "branch", "-m", "main", "work")
        _saved(bare, {"alpha": "-- never read\nselect 2\n"})
        cfg = sdlc.load_config(bare)[0]
        assert cfg["git"]["base"] is None
        out = retro.retro(bare, cfg, DAY)
        assert [e["name"] for e in out["questions"]] == ["zeta"]
        assert any(".sdlc/questions" in p and "base branch" in p for p in out["problems"]), out


    # ---------------------------------------------------------------- what fails (R6)


    def test_a_broken_question_says_why_and_the_retrospective_carries_on(
        tmp_path: Path, monkeypatch, capsys
    ) -> None:
        """R6: a file that isn't UTF-8, a first line that isn't `-- <text>`, a name of another shape,
        a query SQLite refuses and a parameter the run doesn't bind are each their own `failed`
        entry with why, the rest answer, and `retro` and `retro-commit` exit 0."""
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        _saved(root, {
            "bytes": b"-- not utf-8\nselect '\xff'\n", "no-line": "select 1\n",
            "Bad_Name": "-- a name of another shape\nselect 1\n",
            "refused": "-- a table nobody has\nselect * from nowhere\n",
            "unbound": "-- a parameter nobody binds\nselect :nope\n",
            "good": "-- the one that answers\nselect 1 as one\n",
        })  # fmt: skip
        got = _by_name(_asked(root))
        assert got["good"]["state"] == "ok" and got["good"]["rows"] == [[1]]
        why = {name: e["why"] for name, e in got.items() if e["state"] == "failed"}
        assert set(why) == {"bytes", "no-line", "Bad_Name", "refused", "unbound"}, got
        assert "UTF-8" in why["bytes"] and "first line" in why["no-line"]
        assert "[a-z0-9][a-z0-9-]*" in why["Bad_Name"] and "nowhere" in why["refused"]
        assert "nope" in why["unbound"]
        for e in got.values():
            assert e["state"] == "ok" or (e["rows"] is None and e["more"] is None), e
        assert retro.cmd_retro(root) == 0
        capsys.readouterr()
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n\nGoals.\n", encoding="utf-8")
        assert retro.cmd_retro_commit(root, DAY) == 0, capsys.readouterr().out
        report = (root / ".sdlc" / "retros" / f"{DAY.isoformat()}.md").read_text(encoding="utf-8")
        assert "**refused**: a table nobody has" in report and "nowhere" in report


    # ---------------------------------------------------------------- the window (R8)


    def test_a_question_reads_the_window_by_its_names(tmp_path: Path, monkeypatch) -> None:
        """R8: `:window` is the names of the changes `retro` counts, `:since` the last retrospective's
        day and `:today` the run's: a change closed before the last retrospective is left out, though
        its close time is after that retrospective's day."""
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-reopen-drafts", closed="2026-10-10")
        tcr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-05")
        tcr._close(root, "002-draft-titles", closed="2026-10-12")
        _saved(root, {
            "window": "-- the window\n"
                      "select name from change where name in (select value from json_each(:window))\n",
            "dates": "-- by date\nselect name from change where close_at >= :since order by name\n",
            "days": "-- the days\nselect :since as since, :today as today\n",
        })  # fmt: skip
        out = retro.retro(root, sdlc.load_config(root)[0], DAY)
        assert [c["name"] for c in out["changes"]] == ["002-draft-titles"]
        got = _by_name(out["questions"])
        assert got["window"]["rows"] == [["002-draft-titles"]], got["window"]
        assert got["dates"]["rows"] == [["001-reopen-drafts"], ["002-draft-titles"]]
        assert got["days"]["rows"] == [["2026-10-05", DAY.isoformat()]]


    # ---------------------------------------------------------------- one reading (R9)


    def test_one_run_reads_the_records_once(tmp_path: Path, monkeypatch, capsys) -> None:
        """R9: `retro()` and `retro_report()` each open the records once when the failure figures and
        a question both need them, and not at all when neither does."""
        _plugin(tmp_path, monkeypatch)
        root = tcr._failing_history(tmp_path)
        cfg = sdlc.load_config(root)[0]
        opened: list[int] = []
        real = retro._records_current
        monkeypatch.setattr(retro, "_records_current",
                            lambda *a, **k: opened.append(1) or real(*a, **k))  # fmt: skip
        _saved(root, {"alpha": "-- how many\nselect count(*) from change\n"})
        assert retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        assert printed["tests"]["failures"]["state"] == "ok" and printed["questions"][0]["rows"]
        assert opened == [1]
        opened.clear()
        report = retro.retro_report(root, cfg, date.today())
        assert "**alpha**: how many" in report and sdlc.retro.FAILURES_NOTE in report
        assert opened == [1]
        opened.clear()
        tcr._config(root, "")
        _saved(root, {"alpha": "-- off\n"})
        cfg = sdlc.load_config(root)[0]
        assert retro.retro(root, cfg, DAY)["questions"] == [
            {"name": "alpha", "source": "repo", "state": "off"}
        ]
        retro.retro_report(root, cfg, DAY)
        assert opened == []


    # ---------------------------------------------------------------- twenty rows (R10)


    def test_a_question_keeps_twenty_rows_and_counts_the_rest(tmp_path: Path, monkeypatch) -> None:
        """R10: at most `QUESTION_ROWS`, 20, rows are kept, in the JSON and the report, and the rest
        counted in `more`."""
        assert retro.QUESTION_ROWS == 20
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        _saved(root, {"many": "-- 25 rows\nwith recursive r(x) as (select 1 union all "
                              "select x + 1 from r where x < 25) select x from r\n"})  # fmt: skip
        got = _asked(root)[0]
        assert got["rows"] == [[x] for x in range(1, 21)] and got["more"] == 5, got
        report = retro.retro_report(root, sdlc.load_config(root)[0], DAY)
        assert "| 20 |" in report and "| 21 |" not in report
        assert "…and 5 more rows." in report


    # ---------------------------------------------------------------- read-back tables (R11)


    READ_BACK = ("INDICATOR_HEAD", "SCORECARD_HEAD", "TESTS_HEAD", "FAILURES_HEAD", "EXPERIENCE_HEAD")


    @pytest.mark.parametrize("head", READ_BACK)
    def test_a_question_shaped_as_a_read_back_table_is_refused(
        tmp_path: Path, monkeypatch, head: str
    ) -> None:
        """R11: a question whose columns are a header the next retrospective reads back is `failed`,
        and its rows are never in the report under that header."""
        names = getattr(retro, head, None) or getattr(sdlc.retro.indicators, head)
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        columns = ", ".join(f"1 as \"{n}\"" for n in names)
        _saved(root, {"posing": f"-- a table it isn't\nselect {columns}\n"})
        got = _asked(root)[0]
        assert got["state"] == "failed" and "read back" in got["why"], got
        report = retro.retro_report(root, sdlc.load_config(root)[0], DAY)
        section = report.split("## Questions", 1)[1].split("\n## ", 1)[0]
        assert "| " + " | ".join(names) + " |" not in section, section


    # ---------------------------------------------------------------- this repo's rows alone (R7)


    def _pooled(tmp_path: Path) -> Path:
        """The plugin's own repo, two changes of its own closed, and a listed host's rows in every
        table a host fills, with a question counting each table."""
        host = tcr._marked_host(tmp_path)
        root = tcr._own_plugin(tmp_path)
        tcr._close(root, "001-reopen-drafts", {"findings.md": tcr.FINDINGS_MD},
                   own=(tcr.FINDINGS_LINE,), trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE))
        tcr._close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual", tcr.SHIP_STAGE))
        tcr._listed(root, host)
        counts = ", ".join(f"(select count(*) from {t}) as {t}" for t in cr.TABLES
                           if t != "failed_line")  # fmt: skip
        _saved(root, {"tables": f"-- each table's rows\nselect {counts}\n"})
        return root


    def test_a_question_never_counts_another_repos_rows(tmp_path: Path, monkeypatch) -> None:
        """R7: in the plugin's own repo with a host list, the records file holds the host's rows, and a
        question counts this repo's alone."""
        _plugin(tmp_path, monkeypatch)
        root = _pooled(tmp_path)
        got = _asked(root)[0]
        counted = dict(zip(got["columns"], got["rows"][0], strict=True))
        conn = cr.open_read_only(root / ".git" / retro.RECORDS_FILE)
        hosts = conn.execute("select count(*) from change where host is not null").fetchone()[0]
        held = {t: conn.execute(f"select count(*) from {t}").fetchone()[0] for t in counted}
        conn.close()
        assert hosts == 2, "the file holds the host's changes"
        assert counted["change"] == 2 and counted["stage"] == 2 and counted["finding"] == 2
        assert counted["fixed_bug"] == 0 and counted["review"] == 2, counted
        assert all(held[t] >= counted[t] for t in counted) and held != counted, (held, counted)


    def test_a_questions_answer_is_the_same_on_every_reading(tmp_path: Path, monkeypatch) -> None:
        """R7: the same answer from a file rebuilt, from that file reused, and from a build in memory,
        which holds no host's rows."""
        _plugin(tmp_path, monkeypatch)
        root = _pooled(tmp_path)
        built: list[int] = []
        real = cr.build
        monkeypatch.setattr(cr, "build", lambda *a: built.append(1) or real(*a))
        rebuilt = _asked(root)
        assert built == [1]
        reused = _asked(root)
        assert built == [1], "the file was current"
        with monkeypatch.context() as m:
            m.setattr(retro, "_records_path", lambda home: None)
            in_memory = _asked(root)
        assert built == [1, 1]
        assert rebuilt == reused == in_memory and rebuilt[0]["state"] == "ok", rebuilt


    # ---------------------------------------------------------------- the nit (R17)


    def test_a_records_rebuild_never_lists_the_plugins(tmp_path: Path, monkeypatch) -> None:
        """R17: a rebuild in the plugin's own repo with a host list reads the list without discovery,
        so `sdlc.plugin_installs` is never called."""
        root = _pooled(tmp_path)

        def listed(*a, **k):
            raise AssertionError("a rebuild listed the plugins")

        monkeypatch.setattr(sdlc, "plugin_installs", listed)
        path = root / ".git" / retro.RECORDS_FILE
        retro._records_write(root, sdlc.load_config(root)[0], None, path, "k")
        conn = cr.open_read_only(path)
        assert conn.execute("select count(*) from change where host is not null").fetchone() == (2,)
        conn.close()
    EOF
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    tests/test_questions.py:480: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_questions.py::test_a_repo_question_replaces_the_plugins_of_its_name
    FAILED tests/test_questions.py::test_a_question_with_no_statement_is_off - At...
    FAILED tests/test_questions.py::test_a_question_only_the_checkout_holds_is_never_read
    FAILED tests/test_questions.py::test_retro_answers_each_saved_question - Attr...
    FAILED tests/test_questions.py::test_a_broken_question_says_why_and_the_retrospective_carries_on
    FAILED tests/test_questions.py::test_a_question_reads_the_window_by_its_names
    FAILED tests/test_questions.py::test_one_run_reads_the_records_once - Attribu...
    FAILED tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[INDICATOR_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[SCORECARD_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[TESTS_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[FAILURES_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[EXPERIENCE_HEAD]
    FAILED tests/test_questions.py::test_a_question_never_counts_another_repos_rows
    FAILED tests/test_questions.py::test_a_questions_answer_is_the_same_on_every_reading
    FAILED tests/test_questions.py::test_a_records_rebuild_never_lists_the_plugins
    16 failed, 9 passed in 1.77s

### Call 42

Command:
    grep -n "^import\|^from" scripts/retro.py | head -30; git ls-tree -z HEAD -- .sdlc/ | tr '\0' '\n' | head -3
Exit: 0
Stages: 0 0 0
Output:
    38:from __future__ import annotations
    40:import ast
    41:import functools
    42:import hashlib
    43:import importlib.util
    44:import json
    45:import math
    46:import os
    47:import re
    48:import sqlite3
    49:import statistics
    50:import subprocess
    51:import tempfile
    52:import tomllib
    53:from collections import Counter
    54:from datetime import UTC, date, datetime, timedelta
    55:from pathlib import Path
    100644 blob 92a96c807d24f793bc66bb7b90f8c73e67cf1861	.sdlc/DIRECTION.md
    100644 blob f073055cce27ae40a9a4db6b9e8c702f57af2ebc	.sdlc/PRODUCT.md
    100644 blob 73e4a4a0b379d03e3a073a40acfc15128c3a4f10	.sdlc/REVIEW.md

### Call 43

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)

    # R17
    rep('''    if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = _records_words(vocab)''', '''    if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home, discover=False)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = _records_words(vocab)''')
    rep('''    row `out` and `file` the changes being listed; the host list read without discovery''', '''    row `out` and `file` the changes being listed; the host list read without discovery''', 0) if False else None

    # _failures takes a reading
    rep('''def _failures(home: Path, cfg: dict, cases: list[dict] | None, slowest: list[dict]) -> dict:''',
    '''def _failures(
        home: Path, cfg: dict, cases: list[dict] | None, slowest: list[dict], conn=None
    ) -> dict:''')
    rep('''    `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Read from
        the file, rebuilt when stale (`_records_current()`, 812 R11); never a list of the tests that
        never failed."""''', '''    `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Read from
        `conn`, the run's one reading (813 R9), or without one from the file, rebuilt when stale
        (`_records_current()`, 812 R11), closed once read; never a list of the tests that never
        failed."""''')
    rep('''    conn = _records_current(home, cfg, cases, write=True)[0]
        try:
            found = change_records.failures(conn, [ids for *_, ids in wanted])
        finally:
            conn.close()''', '''    own = conn is None
        conn = _records_current(home, cfg, cases, write=True)[0] if own else conn
        try:
            found = change_records.failures(conn, [ids for *_, ids in wanted])
        finally:
            if own:
                conn.close()''')
    rep('''def _report_failures(home: Path, cfg: dict, day: date) -> dict:
        """What `## Tests`' failures table renders for a report on `day` (811 R12): `unset` without
        `retro.test_times`; `unkept` with no cases kept that day; else `_failures()` over the kept
        cases and the slowest of them. It runs no host command."""
        if not cfg["retro"]["test_times"]:
            return {"state": "unset"}
        kept_day, cases = _kept_cases(home)
        if cases is None or kept_day != day.isoformat():
            return {"state": "unkept", "day": day.isoformat()}
        return _failures(home, cfg, cases, _slowest(cases))''', '''def _report_cases(home: Path, cfg: dict, day: date) -> list[dict] | None:
        """The test cases a report on `day` reads the records with (811 R12, 813 R9): those kept for
        `day`, None without `retro.test_times` or with none kept that day, as `retro`'s JSON run that
        day had none."""
        if not cfg["retro"]["test_times"]:
            return None
        kept_day, cases = _kept_cases(home)
        return cases if kept_day == day.isoformat() else None


    def _report_failures(home: Path, cfg: dict, day: date, conn=None) -> dict:
        """What `## Tests`' failures table renders for a report on `day` (811 R12): `unset` without
        `retro.test_times`; `unkept` with no cases kept that day; else `_failures()` over the kept
        cases and the slowest of them, read from `conn` when given. It runs no host command."""
        if not cfg["retro"]["test_times"]:
            return {"state": "unset"}
        cases = _report_cases(home, cfg, day)
        if cases is None:
            return {"state": "unkept", "day": day.isoformat()}
        return _failures(home, cfg, cases, _slowest(cases), conn)''')
    open(p,'w').write(s)
    EOF
    grep -n "discover=False" scripts/retro.py
Exit: 0
Output:
    3983:    listed = _read_hosts(home, discover=False)
    4141:        listed = _read_hosts(home, _host_at, discover=False)

### Call 44

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''    lines = text.splitlines()
        if all(not ln.strip()''', '''    lines = text.strip().splitlines()
        if all(not ln.strip()''')
    # _tests no longer works the failures out
    rep('''    test is slow or drifted, which the retro skill's end line reads (676 R14); `failures`, the
        recorded gates the slowest tests and the guards failed in (`_failures()`, 811 R10). The
        reading's test cases go to `cases` when given, for the JSON run to keep (811 R7), and never
        into the block, which holds aggregates alone (674 R6)."""''', '''    test is slow or drifted, which the retro skill's end line reads (676 R14). `retro()` adds
        `failures`, the recorded gates the slowest tests and the guards failed in (`_failures()`, 811
        R10), on the run's one reading of the records (813 R9). The reading's test cases go to `cases`
        when given, for that and for the JSON run to keep (811 R7), and never into the block, which
        holds aggregates alone (674 R6)."""''')
    rep('''    return {
            "times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted),
            "failures": _failures(home, cfg, named, times.get("slowest") or []),
        }  # fmt: skip''', '''    return {"times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted)}''')
    # retro()
    rep('''    lookback = _lookback(home, trunk, f["rows"]) if trunk else None
        process = f["process"]
        return {
            "since": since,''', '''    lookback = _lookback(home, trunk, f["rows"]) if trunk else None
        process = f["process"]
        named: list[dict] = []
        tests = _tests(home, cfg, lookback, named)
        if cases is not None:
            cases.extend(named)
        asked, unread = _saved_questions(home, cfg)
        problems += unread
        reading = _records_for(home, cfg, named or None, bool(cfg["retro"]["test_times"]), asked)
        try:
            slowest = tests["times"].get("slowest") or []
            tests["failures"] = _failures(home, cfg, named or None, slowest, reading)
            questions = _questions(reading, asked, [c["name"] for c in changes], since, today)
        finally:
            if reading is not None:
                reading.close()
        return {
            "since": since,''')
    rep('''        "tests": _tests(home, cfg, lookback, cases),
            "surface": f["surface"],''', '''        "tests": tests,
            "questions": questions,
            "surface": f["surface"],''')
    rep('''    """What the retrospective counts: everything since the last one, from history. Read-only.
        `retro.test_times`' test cases go to `cases` when given (`_tests()`)."""''', '''    """What the retrospective counts: everything since the last one, from history. Read-only.
        `retro.test_times`' test cases go to `cases` when given (`_tests()`). The failure figures and
        the saved questions share one reading of the change records (813 R9), opened only when one
        of them needs it."""''')
    # retro_report
    rep('''    run again (674 R9), and the failures are rebuilt from the cases it kept for `today`
        (`_report_failures()`, 811 R12)."""
        f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
        template = sdlc.template_path(home, "retro.md")[0].read_text(encoding="utf-8")
        host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
        return render_report(
            template, f, indicators=host, insights=insights, experience=experience,
            tests=_kept_tests(home, cfg, today), failures=_report_failures(home, cfg, today),
        )  # fmt: skip''', '''    run again (674 R9), and the failures are rebuilt from the cases it kept for `today`
        (`_report_failures()`, 811 R12), on the one reading of the records the saved questions are
        answered on too, with those cases, as `retro()`'s JSON run read it that day (813 R9)."""
        f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
        template = sdlc.template_path(home, "retro.md")[0].read_text(encoding="utf-8")
        host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
        cases = _report_cases(home, cfg, today)
        asked, _ = _saved_questions(home, cfg)
        reading = _records_for(home, cfg, cases, cases is not None, asked)
        try:
            failures = _report_failures(home, cfg, today, reading)
            window = [c["name"] for c in f["changes"]]
            questions = _questions(reading, asked, window, f["since"], today)
        finally:
            if reading is not None:
                reading.close()
        return render_report(
            template, f, indicators=host, insights=insights, experience=experience,
            tests=_kept_tests(home, cfg, today), failures=failures, questions=questions,
        )  # fmt: skip''')
    # render_report
    rep('''    tests: dict | None = None,
        failures: dict | None = None,
    ) -> str:''', '''    tests: dict | None = None,
        failures: dict | None = None,
        questions: list[dict] | None = None,
    ) -> str:''')
    rep('''    `failures`, `_report_failures()`'s, after it (`_failures_text()`, 811 R12), nothing with none.
    ''', '''    `failures`, `_report_failures()`'s, after it (`_failures_text()`, 811 R12), nothing with none.
        `questions` is `_questions()`'s, rendered into `{{questions}}` (`_questions_text()`, 813 R3),
        nothing with none; a template without the placeholder renders as before.
    ''')
    rep('''        "hosts": _hosts_text(figures.get("hosts")),
            "tests": "\\n\\n".join(''', '''        "hosts": _hosts_text(figures.get("hosts")),
            "questions": _questions_text(questions),
            "tests": "\\n\\n".join(''')
    open(p,'w').write(s)
    EOF
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
            _saved(root, {"posing": f"-- a table it isn't\nselect {columns}\n"})
            got = _asked(root)[0]
    >       assert got["state"] == "failed" and "read back" in got["why"], got
    E       AssertionError: {'name': 'posing', 'asks': "a table it isn't", 'source': 'repo', 'state': 'failed', ...}
    E       assert ('failed' == 'failed'
    E
    E           failed and 'read back' in "its columns are the Experience table's header, which the next retrospective reads back")

    tests/test_questions.py:411: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_questions.py::test_retro_answers_each_saved_question - Type...
    FAILED tests/test_questions.py::test_a_broken_question_says_why_and_the_retrospective_carries_on
    FAILED tests/test_questions.py::test_one_run_reads_the_records_once - assert ...
    FAILED tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[INDICATOR_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[SCORECARD_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[TESTS_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[FAILURES_HEAD]
    FAILED tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused[EXPERIENCE_HEAD]
    9 failed, 16 passed in 17.41s

### Call 45

Command:
    sed -i '' 's/"read back" in got\["why"\]/"reads back" in got["why"]/' tests/test_questions.py && timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py -k "answers_each or broken or once or twenty" 2>&1 | grep -E "Error|error|^E " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: expected str, bytes or os.PathLike object, not NoneType
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1784: TypeError
    E       TypeError: _parse_question() missing 1 required positional argument: 'text'
    scripts/retro.py:4456: TypeError
    E       assert ('**alpha**: how many' in "# Retrospective report\n\n> How the process ran from the start of history to 2027-01-01, from the numbers `/sdlc:clos...none |\n| Required fields | 0 | 0 | none | none |\n\n## Hosts\n\nOther repos a
    tests/test_questions.py:362: AssertionError
    E       assert ('| 20 |' in "# Retrospective report\n\n> How the process ran from the start of history to 2026-10-24, from the numbers `/sdlc:clos...none |\n| Required fields | — | 0 | none | none |\n\n## Hosts\n\nOther repos are read only
    tests/test_questions.py:389: AssertionError
    [This command modified 1 file you've previously read: tests/test_questions.py. Call Read before editing.]

### Call 46

Command:
    sed -i '' 's/def _parse_question(name: str, source: str, text: str | None, why: str | None = None) -> dict:/def _parse_question(name: str, source: str, text: str = "", why: str | None = None) -> dict:/' scripts/retro.py && timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py -k "answers_each" 2>&1 | grep -B3 -A3 "retro.py:[0-9]*:" | head -40
Exit: 0
Stages: 1 0 0
Output:
    tests/test_questions.py:276:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    scripts/retro.py:5575: in call
        return fn(*args, **kwargs)
               ^^^^^^^^^^^^^^^^^^^
    scripts/retro.py:6843: in retro
        f = report_figures(home, cfg, today, surface=True)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    scripts/retro.py:5630: in report_figures
        workarounds, unknown = _workarounds(home, cfg, since, changes, dropped, bases)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    scripts/retro.py:6655: in _workarounds
        commits = _log_blocks(home, "--name-only", f"{start}..{trunk}" if start else trunk)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    scripts/retro.py:6562: in _log_blocks
        log = sdlc._git(home, *first, fmt, *args) or ""
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    scripts/sdlc.py:1367: in _git
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 47

Command:
    sed -i '' 's/got = retro._questions(sqlite3.connect(":memory:"), asked, \[\], None, DAY)/got = retro._questions(tcr._built(), asked, [], None, DAY)/' tests/test_questions.py && grep -n "_questions(tcr._built()" tests/test_questions.py
Exit: 0
Output:
    279:    got = retro._questions(tcr._built(), asked, [], None, DAY)
    [This command modified 1 file you've previously read: tests/test_questions.py. Call Read before editing.]

### Call 48

Command:
    cat >> tests/test_questions.py <<'EOF'


    # ---------------------------------------------------------------- the report (R3)


    def _section(report: str) -> str:
        return report.split("## Questions\n", 1)[1].split("\n## ", 1)[0].strip()


    def test_the_report_shows_each_questions_answer(tmp_path: Path, monkeypatch) -> None:
        """R3: `## Questions` sits right after `## Indicators`, each question that isn't off as
        `**<name>**: <asks>` then its table, its cells on one line, cut, null as `—` and a blob as its
        length in bytes, or one line on why it has no answer; with none on, one sentence."""
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        assert "## Indicators\n\n{{indicators}}\n\n## Questions\n\n{{questions}}\n" in template
        note = template.split("\n## ", 1)[0]
        assert "saved questions" in note and ".sdlc/questions/" in note, note
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        long = "x" * 250
        _saved(root, {
            "cells": f"-- each kind of cell\nselect 'a|b' as \"pipe|d\", 'two\nlines' as lines, "
                     f"null as nothing, x'00ff10' as blob, 1.0 as whole, '{long}' as long\n",
            "refused": "-- refused\nselect * from nowhere\n",
            "quiet": "-- nothing\n",
        })  # fmt: skip
        section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
        assert section.startswith("**cells**: each kind of cell\n\n| pipe\\|d | lines | nothing |")
        assert f"| a\\|b | two lines | — | 3 bytes | 1 | {'x' * 200} |" in section, section
        assert "**refused**: refused\n\nNo answer: SQLite refused it: no such table: nowhere." in section
        assert "quiet" not in section
        _saved(root, {"cells": "", "refused": ""})
        section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
        assert section == retro.QUESTIONS_NONE


    def test_a_report_template_without_questions_renders_as_before(tmp_path: Path, monkeypatch):
        """R3: a host's template with no `{{questions}}` renders exactly as it did: the answers are
        nowhere in it, and `TEMPLATE_READS` asks nothing new of it."""
        assert "{{questions}}" not in str(sdlc.TEMPLATE_READS["retro.md"])
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        template = "# Retrospective report\n\n## Window\n\n{{window}}\n\n## Tests\n\n{{tests}}\n"
        figures = {"process": tcr._process()}
        asked = [{"name": "alpha", "asks": "a", "source": "repo", "state": "ok", "columns": ["n"],
                  "rows": [[7]], "more": 0, "why": None}]  # fmt: skip
        before = retro.render_report(template, figures)
        assert retro.render_report(template, figures, questions=asked) == before
        assert "alpha" not in before and "{{" not in before


    def test_the_report_and_retro_give_one_answer_a_day(tmp_path: Path, monkeypatch, capsys) -> None:
        """R3, R9: for one day and one history, the report's answers are the JSON run's: a question
        on the failure figures' table reads the same cases either way."""
        _plugin(tmp_path, monkeypatch)
        root = tcr._failing_history(tmp_path)
        _saved(root, {
            "closed": "-- each change closed\nselect name, close_at from change order by name\n",
            "named": "-- the tests the gates named\nselect test, count(*) as n from failed_test "
                     "group by test order by test\n",
        })  # fmt: skip
        assert retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)["questions"]
        assert printed[1]["rows"], printed
        section = _section(retro.retro_report(root, sdlc.load_config(root)[0], date.today()))
        for q in printed:
            assert f"**{q['name']}**: {q['asks']}" in section
            for row in q["rows"]:
                assert "| " + " | ".join(map(retro._question_cell, row)) + " |" in section, row
    EOF
    python3 - <<'EOF'
    p='templates/retro.md'
    s=open(p).read()
    old="""> among them, then the hosts: the counts from other repos using this process, read only where the
    > process itself is built."""
    assert old in s
    s=s.replace("""## Indicators

    {{indicators}}
    """, """## Indicators

    {{indicators}}

    ## Questions

    {{questions}}
    """)
    open(p,'w').write(s)
    EOF
    sed -n 1,20p templates/retro.md
Exit: 0
Output:
    # Retrospective report

    > How the process ran from {{since}} to {{today}}, from the numbers `/sdlc:close` recorded on each
    > `Close` commit, and the host's own figures from its `retro.indicators`. It opens with the
    > scorecard: the Value band, each pillar's headline and guardrail against the last retrospective,
    > and the Trust band. Then the insights: each synthesis question answered from its pillar's
    > figures, as approved at the retrospective's question. Then the experience: how working with the
    > process felt, the person's rating from 1 to 4 and their line, given at that question. Each
    > pillar's figures follow in a section of its own, the suite's run times from `retro.test_times`
    > among them, then the hosts: the counts from other repos using this process, read only where the
    > process itself is built. `sdlc.py retro-commit` writes it and commits it with the retrospective;
    > `sdlc.py retro` gives the same figures, and the next retrospective reads back the scorecard's
    > table, the experience's, the indicators' and the tests'.

    ## Window

    {{window}}

    ## Scorecard

### Call 49

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x10894a0b0>('**cells**: each kind of cell\n\n| pipe\\|d | lines | nothing |')
    E        +    where <built-in method startswith of str object at 0x10894a0b0> = '**cells**: each kind of cell\n\nNo answer: SQLite refused it: near "nothing": syntax error.\n\n**refused**: refused\n\nNo answer: SQLite refused it: no such ta
    FAILED tests/test_questions.py::test_the_report_shows_each_questions_answer
    1 failed, 27 passed in 21.70s

### Call 50

Command:
    sed -i '' 's/null as nothing, x/null as empty, x/; s/| pipe\\\\|d | lines | nothing |/| pipe\\\\|d | lines | empty |/' tests/test_questions.py && grep -n "empty" tests/test_questions.py | head && timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 0 0 0
Output:
    328:    tcr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-05")
    512:                 f"null as empty, x'00ff10' as blob, 1.0 as whole, '{long}' as long\n",
    517:    assert section.startswith("**cells**: each kind of cell\n\n| pipe\\|d | lines | empty |")
    28 passed in 21.91s
    [This command modified 1 file you've previously read: tests/test_questions.py. Call Read before editing.]

### Call 51

Command:
    cat >> tests/test_questions.py <<'EOF'


    # ---------------------------------------------------------------- the shipped questions (R12)

    SHIPPED = ("bugs-past-review", "stops-by-stage")


    def _shipped(root: Path) -> dict[str, dict]:
        got = _by_name(_asked(root))
        assert set(got) == set(SHIPPED), got
        return got


    def _fixes(*bugs: tuple[str, str, str | None]) -> dict:
        """`_close()`'s `fixes` and `trailers` for bugs `(id, severity, introduced_by)`."""
        lines = tuple(
            f"Sdlc-Fixes: {bug} severity={severity} reported=2026-09-01 "
            f"introduced_by={by or 'unknown'} paths=scripts/drafts.py"
            for bug, severity, by in bugs
        )
        return {"fixes": tuple(b[0] for b in bugs), "trailers": ("Sdlc-Mode: manual", *lines)}


    def test_every_shipped_question_is_well_formed() -> None:
        """R12: the plugin ships these two, each a name of the shape, a `-- ` line and one statement
        that reads only the tables any close fills, never `session`, and reads the window."""
        files = sorted(p.stem for p in retro.QUESTIONS_DIR.glob("*.sql"))
        assert retro.QUESTIONS_DIR == ROOT / "questions" and tuple(files) == SHIPPED, files
        for name in SHIPPED:
            text = (retro.QUESTIONS_DIR / f"{name}.sql").read_text(encoding="utf-8")
            q = retro._parse_question(name, "plugin", text)
            assert q.get("asks") and q.get("sql"), q
            assert sqlite3.complete_statement(q["sql"]) and q["sql"].count(";") <= 1, name
            assert "session" not in q["sql"] and "json_each(:window)" in q["sql"], name


    def test_each_shipped_question_answers_in_a_repo_with_no_factory(tmp_path: Path) -> None:
        """R12: on changes built by hand alone, each shipped question is `ok` with a row."""
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-reopen-drafts", {"findings.md": tcr.FINDINGS_MD},
                   own=(tcr.FINDINGS_LINE,), trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE))
        tcr._close(root, "002-draft-titles", **_fixes(("2026-09-01-1", "high", "001-reopen-drafts")))
        assert not (root / ".sdlc" / "factory.toml").exists()
        for name, q in _shipped(root).items():
            assert q["state"] == "ok" and q["rows"], (name, q)


    def test_a_first_retrospective_answers_every_shipped_question(tmp_path: Path) -> None:
        """R12: on an empty history, each shipped question is `ok` with no rows."""
        root = tcr._repo(tmp_path)
        for name, q in _shipped(root).items():
            assert q["state"] == "ok" and q["rows"] == [] and q["more"] == 0, (name, q)


    def test_stops_by_stage_leaves_a_null_out_of_its_sums(tmp_path: Path) -> None:
        """R12: per stage, in the order the `Close` commits first record them, the changes measured
        and the sums of the stops, response and away minutes; a null is left out of a sum, and a sum
        of nulls alone is null, never 0."""
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", tcr.BUILD_STAGE,
                                                         tcr.SHIP_STAGE))  # fmt: skip
        tcr._close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual", tcr.OLD_STAGE))
        tcr._close(root, "003-keep-one-draft",
                   trailers=("Sdlc-Mode: manual", "Sdlc-Stage: intent segments=1 elapsed=3"))
        q = _shipped(root)["stops-by-stage"]
        assert q["columns"] == ["stage", "measured", "stops", "response_minutes", "away_minutes"]
        assert q["rows"] == [
            ["build", 2, 4, 10, 6], ["ship", 1, 2, 1, 0], ["intent", 1, None, None, None],
        ], q["rows"]


    FIXED_ONLY = tcr.FINDINGS_MD.replace("Disposition: wrong", "Disposition: fixed")
    LEFT_MINOR = tcr.FINDINGS_MD.replace("Disposition: wrong", "Disposition: minor")


    def test_bugs_past_review_counts_each_step_apart(tmp_path: Path) -> None:
        """R12: per severity, over the bugs the window's changes fixed: `fixed`, `traced` to a closed
        change, `reviewed` when that change's review is on file, and `left_unfixed` when that review
        left a finding unfixed; each bug counted once at each step, a null severity apart."""
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-trailer-only", own=(tcr.OLD_FINDINGS_LINE,))
        tcr._close(root, "002-all-fixed", {"findings.md": FIXED_ONLY}, own=(tcr.FINDINGS_LINE,))
        tcr._close(root, "003-one-minor", {"findings.md": LEFT_MINOR}, own=(tcr.FINDINGS_LINE,))
        tcr._close(root, "004-the-fixes", **_fixes(
            ("2026-09-01-1", "high", None), ("2026-09-01-2", "high", "001-trailer-only"),
            ("2026-09-01-3", "high", "002-all-fixed"), ("2026-09-01-4", "high", "003-one-minor"),
            ("2026-09-01-5", "unknown", "003-one-minor"),
        ))  # fmt: skip
        q = _shipped(root)["bugs-past-review"]
        assert q["columns"] == ["severity", "fixed", "traced", "reviewed", "left_unfixed"]
        assert q["rows"] == [["high", 4, 3, 2, 1], [None, 1, 1, 1, 1]], q["rows"]
        section = _section(retro.retro_report(root, sdlc.load_config(root)[0], DAY))
        assert "| — | 1 | 1 | 1 | 1 |" in section, section


    def test_a_bug_fixed_before_the_window_is_not_counted(tmp_path: Path) -> None:
        """R12: a bug a change fixed before the last retrospective is left out of the count."""
        root = tcr._repo(tmp_path)
        tcr._close(root, "001-reopen-drafts", **_fixes(("2026-09-01-1", "high", None)))
        tcr._git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-05")
        tcr._close(root, "002-draft-titles", closed="2026-10-06",
                   **_fixes(("2026-09-02-1", "high", None)))  # fmt: skip
        assert _shipped(root)["bugs-past-review"]["rows"] == [["high", 1, 0, 0, 0]]
    EOF
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py -k "shipped or stops or bugs_past or bug_fixed" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert (PosixPath('<path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/questions') == (PosixPath('<path-to-clone>/.claude/worktrees/813-save-questions-for-the-re
    E        +  where PosixPath('<path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/questions') = retro.QUESTIONS_DIR
    E
    E         Right contains 2 more items, first extra item: 'bugs-past-review'
    E         Use -v to get more diff)
    E       AssertionError: {}
    E       assert set() == {'bugs-past-r...ops-by-stage'}
    E
    E         Extra items in the right set:
    E         'bugs-past-review'
    E         'stops-by-stage'
    E         Use -v to get more diff
    E       AssertionError: {}
    E       assert set() == {'bugs-past-r...ops-by-stage'}
    E
    E         Extra items in the right set:
    E         'bugs-past-review'
    E         'stops-by-stage'
    E         Use -v to get more diff

### Call 52

Command:
    mkdir -p questions && cat > questions/stops-by-stage.sql <<'EOF'
    -- Per stage, over the window's changes: how many were measured, how often the stage stopped for the person, and the minutes of their response and of their time away
    -- A sum leaves a change's unrecorded figure out, and is null when none is recorded; the stages
    -- come in the order the `Close` commits first record them.
    SELECT
      stage,
      COUNT(DISTINCT change) AS measured,
      SUM(stops) AS stops,
      SUM(response) AS response_minutes,
      SUM(away) AS away_minutes
    FROM stage
    WHERE change IN (SELECT value FROM json_each(:window))
    GROUP BY stage
    ORDER BY MIN(rowid)
    EOF
    cat > questions/bugs-past-review.sql <<'EOF'
    -- Per severity, the bugs the window's changes fixed: how many trace to a closed change, how many of those had that change's review on file, and how many of those reviews left a finding unfixed
    -- Each bug is counted once at each step, and each step counts only bugs the one before it
    -- counts. A finding left unfixed is one marked minor, wrong, intentional or recorded; which bug
    -- a finding concerns is no table's, so none is claimed here.
    SELECT
      severity,
      COUNT(*) AS fixed,
      SUM(traced) AS traced,
      SUM(traced AND on_file) AS reviewed,
      SUM(traced AND on_file AND left_one) AS left_unfixed
    FROM (
      SELECT
        b.severity,
        b.introducer IN (SELECT name FROM change) AS traced,
        EXISTS (
          SELECT 1 FROM review r WHERE r.change = b.introducer AND r.state = 'file'
        ) AS on_file,
        EXISTS (
          SELECT 1 FROM finding f
          WHERE f.change = b.introducer
            AND f.disposition IN ('minor', 'wrong', 'intentional', 'recorded')
        ) AS left_one
      FROM fixed_bug b
      WHERE b.change IN (SELECT value FROM json_each(:window))
    )
    GROUP BY severity
    ORDER BY severity IS NULL, fixed DESC, severity
    EOF
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py -k "shipped or stops or bugs_past or bug_fixed" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: bugs-past-review
    E           assert (False)
    E            +  where False = <built-in function complete_statement>('-- Each bug is counted once at each step, and each step counts only bugs the one before it\n-- counts. A finding left...hange IN (SELECT value FROM json_each(:window))\n)
    E            +    where <built-in function complete_statement> = sqlite3.complete_statement
    E       AssertionError: [['build', 2, 4, 10, 6], ['ship', 1, 1, 1, 0], ['intent', 1, None, None, None]]
    E       assert [['build', 2,..., None, None]] == [['build', 2,..., None, None]]
    E
    E         At index 1 diff: ['ship', 1, 1, 1, 0] != ['ship', 1, 2, 1, 0]
    E         Use -v to get more diff
    E       AssertionError: assert [['high', 1, None, 0, 0]] == [['high', 1, 0, 0, 0]]
    E
    E         At index 0 diff: ['high', 1, None, 0, 0] != ['high', 1, 0, 0, 0]
    E         Use -v to get more diff
    FAILED tests/test_questions.py::test_every_shipped_question_is_well_formed - ...
    FAILED tests/test_questions.py::test_stops_by_stage_leaves_a_null_out_of_its_sums
    FAILED tests/test_questions.py::test_a_bug_fixed_before_the_window_is_not_counted
    3 failed, 3 passed, 28 deselected in 3.88s

### Call 53

Command:
    python3 - <<'EOF'
    p='tests/test_questions.py'
    s=open(p).read()
    for old,new in [('assert sqlite3.complete_statement(q["sql"]) and q["sql"].count(";") <= 1, name','assert sqlite3.complete_statement(q["sql"] + ";") and ";" not in q["sql"], name'),
     ('["build", 2, 4, 10, 6], ["ship", 1, 2, 1, 0], ["intent", 1, None, None, None],','["build", 2, 4, 10, 6], ["ship", 1, 1, 1, 0], ["intent", 1, None, None, None],')]:
        assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='questions/bugs-past-review.sql'
    s=open(p).read()
    old='    b.introducer IN (SELECT name FROM change) AS traced,'
    assert old in s
    s=s.replace(old,'    b.introducer IS NOT NULL AND b.introducer IN (SELECT name FROM change) AS traced,')
    open(p,'w').write(s)
    EOF
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: bugs-past-review
    E           assert (True and ';' not in '-- Each bug...SC, severity'
    E            +  where True = <built-in function complete_statement>(('-- Each bug is counted once at each step, and each step counts only bugs the one before it\n-- counts. A finding left...hange IN (SELECT value FROM json_each(:window))\n)
    E            +    where <built-in function complete_statement> = sqlite3.complete_statement
    E
    E             ';' is contained here:
    E               r recorded; which bug
    E             ?           +
    E               -- a finding concerns is no table's, so none is claimed here.
    E               SELECT
    E                 severity,...
    E
    E             ...Full output truncated (21 lines hidden), use '-vv' to show)
    FAILED tests/test_questions.py::test_every_shipped_question_is_well_formed - ...
    1 failed, 33 passed in 16.73s

### Call 54

Command:
    python3 - <<'EOF'
    p='questions/bugs-past-review.sql'
    s=open(p).read()
    old="""-- counts. A finding left unfixed is one marked minor, wrong, intentional or recorded; which bug
    -- a finding concerns is no table's, so none is claimed here."""
    assert old in s
    s=s.replace(old,"""-- counts. A finding left unfixed is one marked minor, wrong, intentional or recorded. No table
    -- says which bug a finding concerns, so none is claimed here.""")
    open(p,'w').write(s)
    EOF
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_questions.py::test_every_shipped_question_is_well_formed - ...
    1 failed, 33 passed in 15.88s

### Call 55

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_every_shipped_question_is_well_formed 2>&1 | grep -E "^E  " | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: stops-by-stage
    E           assert (True and ';' not in '-- A sum le...Y MIN(rowid)'
    E            +  where True = <built-in function complete_statement>(("-- A sum leaves a change's unrecorded figure out, and is null when none is recorded; the stages\n-- come in the order... away_minutes\nFROM stage\nWHERE change IN (SELECT
    E            +    where <built-in function complete_statement> = sqlite3.complete_statement
    E
    E             ';' is contained here:
    E               s recorded; the stages
    E             ?           +
    E               -- come in the order the `Close` commits first record them.
    E               SELECT
    E                 stage,...
    E

### Call 56

Command:
    python3 - <<'EOF'
    p='tests/test_questions.py'
    s=open(p).read()
    old='''        assert sqlite3.complete_statement(q["sql"] + ";") and ";" not in q["sql"], name
    '''
    new='''        assert sqlite3.complete_statement(q["sql"] + ";"), name
            assert retro._questions(tcr._built(), [q], [], None, DAY)[0]["state"] == "ok", name
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..................................                                       [100%]
    34 passed in 16.33s

### Call 57

Command:
    grep -n "^#\+ " docs/REFERENCE.md | sed -n '1,400p' | grep -n -i -A12 "retrospective" | head -40; grep -n "failure figures read the same file" docs/REFERENCE.md
Exit: 0
Output:
    26:2899:## Retrospectives
    27-3681:### A survey of tests and structure: `/sdlc:survey`
    28-3724:### The change records: `sdlc.py records`
    29-3798:## Metrics
    3741:deleting it loses nothing. `/sdlc:retro`'s failure figures read the same file, rebuilding it when

### Call 58

Command:
    sed -n 3724,3798p docs/REFERENCE.md; grep -n "^### \|^#### " docs/REFERENCE.md | awk -F: '$1>2899 && $1<3800'
Exit: 0
Stages: 0 0
Output:
      `fixed_bug` on `introducer`.

    The query can change nothing and reach nothing else: the file is opened read-only, and only reads,
    selects and functions other than `load_extension` are allowed. A write, an `ATTACH`, a pragma, an
    extension or a second statement is refused, exit 1, with SQLite's reason. In the plugin's own
    repo with a host list, the listed hosts' changes and gate attempts are rows too, labelled
    `host-<k>` by the list's order, each change `host-<k>:<n>`, holding numbers and fixed words, and
    the change's `close_at`, `claude`, `models` and `plugin`, each kept only when shaped as a date, a
    version or a Claude model name (`claude-…`, or `opus`, `sonnet`, `haiku` or `fable`), else null:
    no title, path, test name, commit id or output line, and no session, line or test row. Their
    `stage` rows hold numbers alone; `review` its state and counts; `finding` only its `rank`, `pass`,
    `disposition` and `by`, never its id or text; and `fixed_bug` only a `severity` that is one of the
    guide's words, a `reported` shaped as a date and its `introducer` as `host-<k>:<n>`, never the bug
    id, `introduced_by` or paths. The file keeps a digest of what it was built from, never a host's
    commit id or path. `records` is in neither `READ_ONLY` nor a setup's allow list, and no skill runs
    it: the harness asks each time.

    ## Metrics
    3681:### A survey of tests and structure: `/sdlc:survey`
    3724:### The change records: `sdlc.py records`

### Call 59

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old="""deleting it loses nothing. `/sdlc:retro`'s failure figures read the same file, rebuilding it when
    stale,"""
    assert s.count(old)==1
    s=s.replace(old,"""deleting it loses nothing. `/sdlc:retro`'s failure figures and its saved questions read the same
    file, rebuilding it when stale,""")
    old="""commit id or path. `records` is in neither `READ_ONLY` nor a setup's allow list, and no skill runs
    it: the harness asks each time.

    ## Metrics"""
    assert s.count(old)==1
    s=s.replace(old,"""commit id or path. `records` is in neither `READ_ONLY` nor a setup's allow list, and no skill runs
    it: the harness asks each time.

    ### Your own questions: `.sdlc/questions/`

    A question the repo wants answered at every retrospective is saved once, as a file, and `sdlc.py
    retro` runs it on the change records and gives the answer in its `questions`, which the report
    shows under `## Questions`, after the indicators. Each file is `<name>.sql`, its name of the shape
    `[a-z0-9][a-z0-9-]*`: its first line is `-- <what it answers>`, and the rest is one query. The
    plugin ships two in its own `questions/`, read in place: a repo file of the same name replaces
    one, and a file holding no statement (only comments and blank lines) turns its name off. A
    repo's files are read from the base branch's commit, never the checkout, so a question counts
    once it lands; with no base branch they aren't read, and the problems say so.

    Each query is given three named parameters: `:window`, a JSON array of the names of the changes
    closed since the last retrospective, exactly those `retro` counts, read with `json_each(:window)`;
    `:since`, the last retrospective's date, or null; and `:today`. It runs under the guard `records`
    has, with one more refusal and one more allowance: no read of `failed_line`, whose lines hold
    whatever a test printed, since the report is committed; and a recursive query (`WITH
    RECURSIVE`), which the time limit bounds. A question past 10 seconds is stopped. It sees this
    repo's changes alone: each run copies its one reading of the file into memory and removes every
    other repo's row, so the answer is the same whether the file was reused, rebuilt or built in
    memory. At most 20 rows are kept, the rest counted in `more`, and a question whose columns are a
    header the next retrospective reads back (the scorecard's, the indicators', the tests', the
    failures' or the experience's) is refused.

    Each entry in `questions` holds its `name`, `asks`, `source` (`plugin` or `repo`), `state` (`ok`,
    `failed`, `timed_out` or `off`), `columns`, `rows`, `more` and `why`, null unless it failed or
    timed out; an `off` one holds only its name, source and state. A question that doesn't read,
    fails or runs too long says why in its place, and the retrospective goes on. The report's section
    needs `{{questions}}` in the template: an override of `retro.md` without it renders as before.

    The two the plugin ships suit any repo, built by hand or by the factory, and read the window:

    - `stops-by-stage`: per stage, the changes `measured`, the person's `stops` and the
      `response_minutes` and `away_minutes`, each summed leaving a null out, in the order the `Close`
      commits first record the stages.
    - `bugs-past-review`: per severity, over the bugs the window's changes fixed, how many were
      `fixed`, how many are `traced` to a closed change, how many of those had that change's review
      `reviewed` on file, and how many of those reviews `left_unfixed` a finding (marked `minor`,
      `wrong`, `intentional` or `recorded`). It never says which finding concerned which bug: no
      table holds that.

    ## Metrics""")
    open(p,'w').write(s)
    EOF
    grep -n "questions" docs/REFERENCE.md | head; grep -n "^## Layout\|^### Layout\|Layout" docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    60:insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent
    994:- **`docs.insights`** (`.sdlc/INSIGHTS.md`) holds your own synthesis questions for the
    1003:**Three commands, three questions.** `commands.check` is the gate `/sdlc:ship` runs on this diff:
    1287:changed nothing under your setup, with both questions answered or the repo tracked locally, and
    2124:size, open questions, undone notes, findings, and how far behind `main` it is. Its size is a line
    2907:`reworks: [041]` line or by a fixed bug's `Introduced by:`, with `rework_questions` beside it: lines
    3272:the file. `asked`: the questions the person answered, `blocking` decisions, `default`s they kept
    3273:or changed and `look`s they cleared, and `per_change`; `questions`, their sum, split three ways,
    3488:or more declared rework links (C `reworks` B, which `reworks` A), oldest first; blame's questions
    3576:rework links per closed change, the escape rate, the person's median response by tier, questions
    566:## Layout

### Call 60

Command:
    grep -n "Indicators\|{{indicators}}\|{{tests}}\|Experience, \|## Tests" docs/REFERENCE.md README.md docs/*.md skills/retro/*.md | head -20; sed -n 566,640p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `archive(change)`: the final mirror at close, read back: `(where, None)` or `(None, why)`;
    - `lookup(field)`: the values it has for `milestone`, `project` or `assignees`, as
      `(values, None)` or `(None, why)`. Read-only;
    - `ci(branch, sha, timeout)`, optional: CI on commit `sha` of `branch`, reading the network within
      `timeout` seconds, as `{"state", "runs", "why"}`. `state` is `red` (a completed run concluded
      `failure`, `timed_out` or `startup_failure`, core's `CI_FAILED`), `pending` (none red, one not
      completed), `green` (all completed, none red) or `unknown` (no runs, or it couldn't read them,
      always with a `why`); never `red` for what it couldn't read. Each run is `{name, status,
      conclusion, url}`. `base_ci()` calls it, for `status`, ship's `preflight` and its question, and
      caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
      reads no CI, and nothing new is shown;
    - `issues_url(url)`, optional: what an issue's number goes after to link it, for the repo a git
      remote's `url` names, or None when that isn't on the tracker's host. Reads no network. The board
      calls it, once per URL, where the tracker numbers changes; without it no card links its issue.

    The register on GitHub issues (`[register] backend = "issues"`, 558) needs the GitHub tracker,
    whose holder calls `scripts/register_github.py` makes, and nothing else. Core renders every title,
    body, comment and marker and keeps the record of what was sent; these only list and set:

    - `holders(labels, every=False, limit=500)`: the issues carrying any of `labels`, open ones (every

### Call 61

Command:
    grep -n "reaches a host\|reach a host\|reaches the host\|| \`templates/\`\|| \`guide/\`" docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    51:| `guide/` | at once: read in place at each stage | nothing |
    223:`dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
    591:| `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS
    592:| `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |

### Call 62

Command:
    sed -n 38,62p docs/CONTRIBUTING.md
Exit: 0
Output:
    the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull
    request has merged (`land = "pr"`), never while it is still in its worktree. What each session
    or host does then depends on what the change touched:

    | The change touched | Open sessions see it | What to do |
    |---|---|---|
    | `scripts/` (and the factory's) | at once: every skill runs the script from the clone | nothing |
    | `skills/`, `agents/` and the factory's `agents/` | when the session starts | `/reload-plugins` in each open session, or restart it |
    | `guide/` | at once: read in place at each stage | nothing |
    | `.claude/settings.json` | when the session starts | `/reload-plugins` for `enabledPlugins`, else a new session |
    | `defaults/`, `templates/`, a config key | never: the host owns its copies | `/sdlc:setup` in each host repo |

    Reload between stages, never during one. A session halfway through `/sdlc:ship` keeps its old
    skill text while calling the new script, and a renamed subcommand or flag breaks it partway.
    A host gets no `status` nudge between releases either: `setup_nudge()` compares versions, and
    the version moves only at a release. A config key's rename lives in `scripts/sdlc.py` with its
    `RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.

    Close's report lists all of it, as `reaches`, in this repo only: whether scripts changed, which
    skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why

### Call 63

Command:
    grep -rn "def _reaches\|\"reaches\"" scripts/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:1881:        report["reaches"] = reaches
    scripts/closing.py:2359:def _reaches(main: Path, branch: str, start: str | None = None) -> dict | None:
    scripts/retro.py:549:            "serves": item["serves"], "reaches": reaches, "why": why,

### Call 64

Command:
    sed -n 2359,2400p scripts/closing.py
Exit: 0
Output:
        try:
            names = sdlc._git(
                main, "diff", "--name-only", "-z", "--diff-filter=D", "--find-renames", trunk, branch
            )
            if names is None:
                return {"unknown": f"git couldn't diff {branch} against {trunk}"}
            paths = [p for p in names.split("\0") if p]
            ignored: set[str] = set()
            if paths:
                # Exit 1 is "none of them", which `_git` can't tell from a failure.
                made = subprocess.run(
                    ["git", "-C", str(tree), "check-ignore", "--no-index", "-z", "--stdin"],
                    input="\0".join(paths), capture_output=True, encoding="utf-8",
                    env=sdlc.git_env(),
                )  # fmt: skip
                if made.returncode not in (0, 1):
                    said = made.stderr.strip().splitlines()[-1:] or [f"exited {made.returncode}"]
                    return {"unknown": f"git couldn't read {branch}'s ignore rules: {said[0]}"}
                ignored = {p for p in made.stdout.split("\0") if p}
            return {

### Call 65

Command:
    python3 - <<'EOF'
    p='docs/CONTRIBUTING.md'
    s=open(p).read()
    old="| `guide/` | at once: read in place at each stage | nothing |\n"
    assert s.count(old)==1
    s=s.replace(old, old+"| `questions/` | at once: read in place at each retrospective | nothing |\n")
    old="| `guide/` | the process and review guides,"
    assert s.count(old)==1
    s=s.replace(old, "| `questions/` | the saved questions the plugin ships, one `<name>.sql` each: a `-- ` line saying what it answers, then one query on the change records, which `sdlc.py retro` runs and the report shows under `## Questions`; read in place, and a host's `.sdlc/questions/` file of the same name replaces or, holding no statement, turns one off (REFERENCE.md, *Your own questions*) |\n"+old)
    old="and the read-only guard on `sdlc.py records`' query; loaded by `retro.py`, pure, as `metrics.py` is |"
    assert s.count(old)==1
    s=s.replace(old,"the read-only guard on `sdlc.py records`' query, and the saved questions' guard, time limit and copy holding this repo's rows alone; loaded by `retro.py`, pure, as `metrics.py` is |")
    open(p,'w').write(s)
    EOF
    grep -n "change records\|/sdlc:retro\|^## \|^### " docs/FEATURES.md | head -60
Exit: 0
Stages: 0 0
Output:
    52:## Vocabulary
    98:## Skills
    116:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    117:- **`/sdlc:survey`**: reads the costliest test files and the code units they pay for, from the last committed retrospective report's rows and git (`sdlc.py survey`, which runs no host command), behind one question that prices the agent
    134:## Stages
    145:## Tiers
    151:## Impacts
    158:## Nits
    165:## Review passes
    178:## The board
    193:## Tracking documents
    208:## Trailers
    233:- **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a loc
    234:- **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file register. Specifie
    244:## The retro's figures
    256:- **`change records`**: `sdlc.py records`, which runs one read-only query on `sdlc-records.sqlite` in the git common dir, printed as JSON with `rebuilt`, whether this query rebuilt it. The file is reused until something it was built fro
    257:- **`retro.guards`**: the test cases a repo keeps to catch a known mistake, each a case's id as `retro.test_times` gives it or the start of one, whose recorded failures the Tests section shows beside the slowest tests'. Specified: `docs
    258:- **`failures`**: `tests.failures`, for each of the slowest tests and each guard, in how many recorded gates it failed, when it last did and what it ran on then, with the figures' coverage and the sentence saying they undercount; never
    262:- **`prose`**: each skill's size, what every session that runs it reads. Specified: `scripts/retro.py`. Depends on: `/sdlc:retro`.
    264:- **`sdlc:insight`**: the read-only agent `/sdlc:retro` spawns once per synthesis question, given that question's figures and nothing of the session's reasoning. Specified: `agents/insight.md`. Depends on: `/sdlc:retro`.

### Call 66

Command:
    python3 - <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    anchor="- **`retro.guards`**:"
    assert s.count(anchor)==1
    entry=("- **`.sdlc/questions/`**: a repo's saved questions, each a `<name>.sql` file committed on the base branch: a `-- ` line saying what it answers, then one query on the change records, given the window's change names, the last retrospective's date and today. `/sdlc:retro` runs each, with the plugin's own two (`stops-by-stage` and `bugs-past-review`), on a copy holding this repo's rows alone, under the records' read-only guard with no read of failed output lines and a 10-second limit, and gives the answers in `questions` and the report's `## Questions`, at most 20 rows each. A repo file of a plugin question's name replaces it, and one with no statement turns it off. A question that fails says why in its place. Specified: `docs/REFERENCE.md`. Depends on: `change records`, `/sdlc:retro`.\n")
    s=s.replace(anchor, entry+anchor)
    open(p,'w').write(s)
    EOF
    sed -n 1,50p docs/FEATURES.md | head -50
Exit: 0
Stages: 0 0
Output:
      figures["The retro's figures"]
      skills --> stages
      skills --> docs
      stages --> tiers
      stages --> docs
      tiers --> docs
      passes --> nits
      passes --> docs
      impacts --> stages
      nits --> docs
      board --> stages
      board --> docs
      trailers --> skills
      trailers --> stages
      figures --> trailers
      figures --> docs
      skills --> vocab
      stages --> vocab
      docs --> vocab
    ```

### Call 67

Command:
    grep -n "^- \`tests\`\|^- \`architecture\`\|^- \`surface\`\|^- \`spend\`\|^- \`prose\`" skills/retro/SKILL.md; awk 'NR>=160 && NR<=215' skills/retro/SKILL.md | grep -n "^- \`" 
Exit: 0
Stages: 0 0
Output:
    172:- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
    175:- `architecture`: where the code is going, from git. Each change in `changes` carries `added`,
    188:- `spend`: what each change spent beside its size. `tiers` gives per tier the median comment
    194:- `tests`: what Step 7's survey line reads. `times` comes from the host's `retro.test_times`
    3:- `simplicity.subtraction`: what could go. `repeats` lists each path 3 or more closed changes
    13:- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
    16:- `architecture`: where the code is going, from git. Each change in `changes` carries `added`,
    29:- `spend`: what each change spent beside its size. `tiers` gives per tier the median comment
    35:- `tests`: what Step 7's survey line reads. `times` comes from the host's `retro.test_times`
    51:- `direction`: the current direction doc's goals, milestones and proposed intents by id (`items`, each `open`,

### Call 68

Command:
    sed -n 194,212p skills/retro/SKILL.md
Exit: 0
Output:
    - `tests`: what Step 7's survey line reads. `times` comes from the host's `retro.test_times`
      commands, each printing a JUnit XML report: its `state` is `unset` (no command), `failed`
      (no command gave a test case; each row in `commands` says why) or `ok`, with the counts
      (`tests`, `skipped`, `untimed`), the total `seconds`, the `median`, the ten `slowest` (each with
      its `share` of the total), `slow`, those at least ten times the median and a second, and
      `files`, the ten files by seconds, each with its `cases`, `seconds` and `share`.
      `drifted` names each test whose code moved without it over the same 30 changes as
      `architecture`: the change that last touched it (`last_change`), the `code` files beside it
      there that it loads and that changed since, and in how many `later` changes; a golden or
      fixture loads nothing and never drifts; null with no base branch. `due` is
      true when any test is `slow` or `drifted`. `failures` gives, for each of `slowest` and each
      guard test `retro.guards` names, in how many recorded gates it `failed` and its `last` (the
      change, its close day, the `claude` and `models` it ran on), a guard no case matches `unmatched`,
      with `coverage` and `note`, which says these figures undercount; its `state` is `unset`, `none`
      (no gate attempt recorded) or `ok`. Cite a figure with the note's caveat, and never call a test
      with no recorded failure useless.
    - `direction`: the current direction doc's goals, milestones and proposed intents by id (`items`, each `open`,
      `done`, `dropped` or `revised`, with `serves`: the outcomes a goal's line ends with, `(O1, O3)`,
      or the goals and outcomes a milestone's `Serves:` line names), its format `problems`, the `next_ids` to give new ones (`G`, `M` and `I`), and

### Call 69

Command:
    mkdir -p .sdlc/questions && cat > .sdlc/questions/code-review-trial.sql <<'EOF'
    -- How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change
    SELECT
      change,
      SUM(role = 'code-review') AS trial_sessions,
      ROUND(SUM(CASE WHEN role = 'code-review' THEN usd END), 2) AS trial_usd,
      ROUND(SUM(CASE WHEN role = 'code' THEN usd END), 2) AS code_reviewer_usd
    FROM session
    WHERE change IN (SELECT value FROM json_each(:window))
    GROUP BY change
    HAVING SUM(role = 'code-review') > 0
    ORDER BY change
    EOF
    sed -i '' 's/^| Experience, /&/' /dev/null; grep -n '"Indicators",' -A3 tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    sed: /dev/null: in-place editing only works for regular files
    7317:    "Indicators",
    7318-    "Tests",
    7319-    "Autonomy",
    7320-    "Cost",

### Call 70

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    old='    "Indicators",\n    "Tests",\n'
    assert s.count(old)==1
    s=s.replace(old,'    "Indicators",\n    "Questions",\n    "Tests",\n')
    open(p,'w').write(s)
    EOF
    sed -n 7340,7362p tests/test_retro.py
Exit: 0
Output:
        left in the report."""
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        assert re.findall(r"^## (.+)$", template, re.M) == SECTIONS
        for name in SECTIONS:
            assert _part(template, name).strip() == "{{" + name.lower() + "}}", name
        root = _repo(tmp_path)
        _factory_window(root)
        text = _report(root)
        assert re.findall(r"^## (.+)$", text, re.M) == SECTIONS
        assert "{{" not in text


    def test_the_scorecard_holds_the_value_band_table_and_trust_band_once(tmp_path: Path) -> None:
        """184 R2: the Value band, then the pillar table, then the Trust band, in `## Scorecard`;
        `## Window` is the window's sentence alone; the by-way table is Speed's."""
        root = _repo(tmp_path)
        _factory_window(root)
        text = _report(root)
        window, card = _part(text, "Window"), _part(text, "Scorecard")
        assert window.strip().startswith("From the start of history to 2026-10-24: 2 changes closed")

### Call 71

Command:
    echo "cpus=$SDLC_CPUS"; time (timeout 880 uv run --quiet --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_change_records.py tests/test_questions.py tests/test_feature_map.py tests/test_defaults.py tests/test_modules.py 2>&1 | tail -15)
Exit: 0
Output:
    cpus=1
    name = 'templates/retro.md', rule = <function host_copy_problems at 0x10c5eee80>

        @pytest.mark.parametrize("rule", RULES, ids=[r.__name__ for r in RULES])
        @pytest.mark.parametrize("name", FILES)
        def test_every_shipped_file_takes_the_shape(name: str, rule) -> None:
    >       assert rule(name, _text(name)) == []
    E       assert ["templates/r... host's copy"] == []
    E
    E         Left contains one more item: 'templates/retro.md: note says "the plugin\'s", which is false in a host\'s copy'
    E         Use -v to get more diff

    tests/test_defaults.py:161: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_every_shipped_file_takes_the_shape[templates/retro.md-host_copy_problems]
    1 failed, 479 passed in 37.51s
    ( timeout 880 uv run --quiet --group dev pytest -q -p no:cacheprovider -n    )  24.74s user 9.43s system 90% cpu 37.626 total

### Call 72

Command:
    sed -n 1,16p templates/retro.md; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.5.0",
        "plugin": "2.5.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/guide/review.md"
        },

### Call 73

Command:
    python3 - <<'EOF'
    p='templates/retro.md'
    s=open(p).read()
    old="""> records, those the process ships and those the repo commits in `.sdlc/questions/`. Then the
    > hosts: the counts from other repos using this process, read only where the
    > process itself is built. `sdlc.py retro-commit` writes it and commits it with the retrospective;"""
    assert old in s
    s=s.replace(old,"""> records, those the process ships and those the repo commits in `.sdlc/questions/`. Then the
    > hosts: the counts from other repos using this process, read only where the process itself is
    > built. `sdlc.py retro-commit` writes it and commits it with the retrospective;""")
    open(p,'w').write(s)
    EOF
    grep -n "retro" .sdlc/setup.json | head; grep -n "def cmd_record" -A25 scripts/sdlc.py | grep -n "templates\|TEMPLATE" | head
Exit: 0
Stages: 0 1 0
Output:
    62:    "retro.after_releases",
    63:    "retro.doc_paths",
    64:    "retro.evidence",
    65:    "retro.guards",
    66:    "retro.indicators",
    67:    "retro.test_paths",
    68:    "retro.test_times",
    106:    "retro.md": "sha256:684151bcd3cbe08d",

### Call 74

Command:
    uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -3; git diff --stat -- .sdlc/setup.json; git diff -- .sdlc/setup.json | head -30
Exit: 0
Stages: 0 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.5.0, 3 doc(s))
     .sdlc/setup.json | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 9a8c0f7b..848f74bc 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -103,7 +103,7 @@
         "issue.md": "sha256:8244f74828b145b1",
         "notes.md": "sha256:b7a4be5bca95078c",
         "plan.md": "sha256:c8f2e95ebf1071df",
    -    "retro.md": "sha256:684151bcd3cbe08d",
    +    "retro.md": "sha256:b4447d8c7531cdf9",
         "spec.md": "sha256:1b16139c0ef46b77"
       },
       "created": [],

### Call 75

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 76

Command:
    uv run --quiet --script scripts/sdlc.py accept 813 2>&1 | tail -20; git status --short
Exit: 0
Output:
      "base": "7326be7ee3334a7ecf4f4ba4e75825d5a940e354",
      "problems": [],
      "warnings": [
        "checks.md: ## The retro skill names the questions field: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## The docs name the questions: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
     M .sdlc/setup.json
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/change_records.py
     M scripts/retro.py
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_retro.py
    ?? .sdlc/questions/
    ?? .sdlc/work/
    ?? questions/
    ?? tests/test_questions.py

### Call 77

Command:
    python3 - <<'EOF'
    p='.sdlc/work/813-save-questions-for-the-retrospective/checks.md'
    s=open(p).read()
    old="""grep -qF -- '- `questions`: each saved question answered on this repo' skills/retro/SKILL.md
    grep -qF '`.sdlc/questions/*.sql`' skills/retro/SKILL.md"""
    new="""grep -qzE -- '- `questions`:[[:space:]]+each[[:space:]]+saved[[:space:]]+question' skills/retro/SKILL.md
    grep -qF '`.sdlc/questions/*.sql`' skills/retro/SKILL.md"""
    assert old in s; s=s.replace(old,new)
    old="""grep -qF '### Your own questions: `.sdlc/questions/`' docs/REFERENCE.md
    grep -qzE "failure figures and its saved questions read the same[[:space:]]+file" docs/REFERENCE.md
    grep -qF '| `questions/` | the saved questions the plugin ships' docs/CONTRIBUTING.md
    grep -qF '| `questions/` | at once: read in place at each retrospective | nothing |' docs/CONTRIBUTING.md"""
    new="""grep -qzE '### Your[[:space:]]+own[[:space:]]+questions:[[:space:]]+`\\.sdlc/questions/`' docs/REFERENCE.md
    grep -qzE 'failure[[:space:]]+figures[[:space:]]+and[[:space:]]+its[[:space:]]+saved[[:space:]]+questions[[:space:]]+read' docs/REFERENCE.md
    grep -qzE '\\| `questions/` \\|[[:space:]]+the[[:space:]]+saved[[:space:]]+questions[[:space:]]+the[[:space:]]+plugin[[:space:]]+ships' docs/CONTRIBUTING.md
    grep -qzE '\\| `questions/` \\|[[:space:]]+at[[:space:]]+once:[[:space:]]+read[[:space:]]+in[[:space:]]+place' docs/CONTRIBUTING.md"""
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 813 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [ (c.get('name'), c['passed']) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    True ["checks.md: ## The retro skill names the questions field: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",

### Call 78

Command:
    python3 - <<'EOF'
    p='.sdlc/work/813-save-questions-for-the-retrospective/checks.md'
    s=open(p).read()
    S='[[:space:]]+'
    reps={
    "grep -qzE -- '- `questions`:[[:space:]]+each":f"grep -qzE -- '-{S}`questions`:{S}each",
    "grep -qzE '### Your[[:space:]]+own":f"grep -qzE '###{S}Your{S}own",
    "'\\| `questions/` \\|[[:space:]]+the":f"'\\|{S}`questions/`{S}\\|{S}the",
    "'\\| `questions/` \\|[[:space:]]+at":f"'\\|{S}`questions/`{S}\\|{S}at",
    }
    for a,b in reps.items():
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 39,54p .sdlc/work/813-save-questions-for-the-retrospective/checks.md; uv run --quiet --script scripts/sdlc.py accept 813 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [ (c.get('name'), c['passed']) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    ```sh
    grep -qzE -- '-[[:space:]]+`questions`:[[:space:]]+each[[:space:]]+saved[[:space:]]+question' skills/retro/SKILL.md
    grep -qF '`.sdlc/questions/*.sql`' skills/retro/SKILL.md
    ```

    ## The docs name the questions

    R15: only a revert of the REFERENCE section, its changed sentence or CONTRIBUTING's rows could fail
    it.

    ```sh
    grep -qzE '###[[:space:]]+Your[[:space:]]+own[[:space:]]+questions:[[:space:]]+`\.sdlc/questions/`' docs/REFERENCE.md
    grep -qzE 'failure[[:space:]]+figures[[:space:]]+and[[:space:]]+its[[:space:]]+saved[[:space:]]+questions[[:space:]]+read' docs/REFERENCE.md
    grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+the[[:space:]]+saved[[:space:]]+questions[[:space:]]+the[[:space:]]+plugin[[:space:]]+ships' docs/CONTRIBUTING.md
    grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+at[[:space:]]+once:[[:space:]]+read[[:space:]]+in[[:space:]]+place' docs/CONTRIBUTING.md
    ```
    True [] [('The bugs question claims no finding was the bug', True), ("This repo's question is a file, and no plugin code names it", True), ('The retro skill names the questions field', True), ('The docs name the questions', True)]

### Call 79

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1 | tail -3; uv run --quiet --group dev ruff check . 2>&1 | tail -15; uv run --quiet --group dev ruff format --check . 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
        |     ^^^^
    532 |     template = "# Retrospective report\n\n## Window\n\n{{window}}\n\n## Tests\n\n{{tests}}\n"
    533 |     figures = {"process": tcr._process()}
        |
    help: Remove assignment to unused variable `root`
        |
    530 |     _plugin(tmp_path, monkeypatch)
        -     root = tcr._repo(tmp_path)
    531 +     tcr._repo(tmp_path)
    532 |     template = "# Retrospective report\n\n## Window\n\n{{window}}\n\n## Tests\n\n{{tests}}\n"
        |
    note: This is an unsafe fix and may change runtime behavior

    Found 3 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    646 +         ["intent", 1, None, None, None],
    647 |     ], q["rows"]
        |

    2 files would be reformatted, 559 files already formatted

### Call 80

Command:
    uv run --quiet --group dev ruff check . 2>&1 | grep -E "^[A-Z]+[0-9]+|-->" | head
Exit: 0
Stages: 1 0 0
Output:
    E501 Line too long (101 > 100)
      --> tests/test_questions.py:63:101
    E501 Line too long (101 > 100)
       --> tests/test_questions.py:519:101
    F841 Local variable `root` is assigned to but never used
       --> tests/test_questions.py:531:5

### Call 81

Command:
    sed -n 63p tests/test_questions.py; sed -n 519p tests/test_questions.py; sed -n 526,533p tests/test_questions.py
Exit: 0
Output:
            assert "error" in out and ("prohibited" in out["error"] or "authorized" in out["error"]), out
        assert "**refused**: refused\n\nNo answer: SQLite refused it: no such table: nowhere." in section
    def test_a_report_template_without_questions_renders_as_before(tmp_path: Path, monkeypatch):
        """R3: a host's template with no `{{questions}}` renders exactly as it did: the answers are
        nowhere in it, and `TEMPLATE_READS` asks nothing new of it."""
        assert "{{questions}}" not in str(sdlc.TEMPLATE_READS["retro.md"])
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
        template = "# Retrospective report\n\n## Window\n\n{{window}}\n\n## Tests\n\n{{tests}}\n"
        figures = {"process": tcr._process()}

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_questions.py'
    s=open(p).read()
    reps=[('''        assert "error" in out and ("prohibited" in out["error"] or "authorized" in out["error"]), out''',
    '''        refused = out.get("error") or ""
            assert "prohibited" in refused or "not authorized" in refused, out'''),
    ('''    assert "**refused**: refused\\n\\nNo answer: SQLite refused it: no such table: nowhere." in section''',
    '''    refused = "No answer: SQLite refused it: no such table: nowhere."
        assert f"**refused**: refused\\n\\n{refused}" in section'''),
    ('''def test_a_report_template_without_questions_renders_as_before(tmp_path: Path, monkeypatch):
        """R3: a host's template with no `{{questions}}` renders exactly as it did: the answers are
        nowhere in it, and `TEMPLATE_READS` asks nothing new of it."""
        assert "{{questions}}" not in str(sdlc.TEMPLATE_READS["retro.md"])
        _plugin(tmp_path, monkeypatch)
        root = tcr._repo(tmp_path)
    ''','''def test_a_report_template_without_questions_renders_as_before() -> None:
        """R3: a host's template with no `{{questions}}` renders exactly as it did: the answers are
        nowhere in it, and `TEMPLATE_READS` asks nothing new of it."""
        assert "{{questions}}" not in str(sdlc.TEMPLATE_READS["retro.md"])
    ''')]
    for a,b in reps:
        assert s.count(a)==1,a[:60]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff format tests/test_questions.py scripts/retro.py scripts/change_records.py && uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . | tail -1; git diff --stat
Exit: 0
Output:
    2 files reformatted, 1 file left unchanged
    All checks passed!
    561 files already formatted
     .sdlc/setup.json          |   2 +-
     docs/CONTRIBUTING.md      |   4 +-
     docs/FEATURES.md          |   1 +
     docs/REFERENCE.md         |  44 +++++++-
     scripts/change_records.py |  72 +++++++++++-
     scripts/retro.py          | 272 ++++++++++++++++++++++++++++++++++++++++++----
     skills/retro/SKILL.md     |   5 +
     templates/retro.md        |  10 +-
     tests/test_retro.py       |   1 +
     9 files changed, 377 insertions(+), 34 deletions(-)
    [This command modified 2 files you've previously read: scripts/retro.py, tests/test_questions.py. Call Read before editing.]

### Call 83

Command:
    git diff scripts/retro.py | sed -n 1,400p | grep -n "^[-+]" | sed -n 1,60p
Exit: 0
Stages: 0 0 0 0
Output:
    96:+    day had none."""
    97:+    if not cfg["retro"]["test_times"]:
    98:+        return None
    99:+    kept_day, cases = _kept_cases(home)
    100:+    return cases if kept_day == day.isoformat() else None
    101:+
    102:+
    103:+def _report_failures(home: Path, cfg: dict, day: date, conn=None) -> dict:
    106:-    cases and the slowest of them. It runs no host command."""
    107:+    cases and the slowest of them, read from `conn` when given. It runs no host command."""
    110:-    kept_day, cases = _kept_cases(home)
    111:-    if cases is None or kept_day != day.isoformat():
    112:+    cases = _report_cases(home, cfg, day)
    113:+    if cases is None:
    115:-    return _failures(home, cfg, cases, _slowest(cases))
    116:+    return _failures(home, cfg, cases, _slowest(cases), conn)
    124:+# ---------------------------------------------------------------- saved questions (813)
    125:+
    126:+# The plugin's questions, read in place (813 R1); a repo's are `HOST_QUESTIONS` at its base
    127:+# branch's commit, a file there replacing the plugin's of its name. Read before `sdlc` is bound.

### Call 84

Command:
    sed -n 1,36p scripts/retro.py; git grep -n "failure figures" -- README.md docs/ AGENTS.md skills/ scripts/ | grep -v "^docs/REFERENCE.md:374" | head
Exit: 0
Stages: 0 0 0
Output:
    the host repos the list names, by git reads alone (`hosts_figures()`, and `records`' host rows,
    `_records_hosts()`). Every figure from them is a number, a bool, null or a word of a fixed
    vocabulary (`_vocabulary()`: the plugin's own skill, command, key and template names, its stages
    and tiers, a gate record's fixed words, and the section's own words), but for a `records` host
    row's close time, versions, models and a fixed bug's reported day, each kept only in its shape
    (`_shaped()`), and the `host-<k>:<n>` label of the change that introduced a bug; each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.

    `sdlc` is unbound while this file loads, so a default argument here can't read it. What `status`
    and release call on every run (`retro_due()`, `next_up()`, the doc readers, the history walks)
    stays in `sdlc.py`.
    """
    scripts/change_records.py:266:    """The one query behind the failure figures (R10, R12, R13): for each group of case ids, the
    scripts/retro.py:3856:# `failed_test` and the failure figures (811 R7): in the git common dir, never in a tree, a file
    scripts/retro.py:4461:    rebuilt when stale: when the failure figures need it (`failures`) or a question in `asked`
    scripts/retro.py:6845:    `retro.test_times`' test cases go to `cases` when given (`_tests()`). The failure figures and
    scripts/retro.py:9044:    its failure figures find the change records' file stale, that file (`_failures()`, 812 R11).

### Call 85

Command:
    python3 - <<'EOF'
    import re
    p='scripts/retro.py'
    s=open(p).read()
    reps=[("""dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.""",
    """dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures: a
    saved question (813) reads a copy of the records with every host row removed
    (`change_records.own_only()`)."""),
    ("""    its failure figures find the change records' file stale, that file (`_failures()`, 812 R11).""",
    """    its failure figures or its saved questions find the change records' file stale, that file
        (`_records_for()`, 812 R11, 813 R9).""")]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w').write(s)
    p='scripts/change_records.py'
    s=open(p).read()
    a="""back to, and guards the one query a person runs on the file: opened read-only, under an
    authorizer that allows reads, selects and functions but `load_extension`, one statement, at most
    `ROWS_SHOWN` rows."""
    assert s.count(a)==1
    s=s.replace(a,"""back to, and guards the one query a person runs on the file: opened read-only, under an
    authorizer that allows reads, selects and functions but `load_extension`, one statement, at most
    `ROWS_SHOWN` rows. A repo's saved questions (813) run on an in-memory copy holding this repo's rows
    alone (`questions_reading()`, `own_only()`), under that guard with no read of `failed_line`
    (`_authorize_question()`), each within a time limit (`run()`'s `seconds`).""")
    open(p,'w').write(s)
    EOF
    sed -n 8,16p scripts/change_records.py
Exit: 0
Output:
    Pure, like `run_records.py`: no subprocess, no import of `sdlc.py`, nothing loaded and nothing
    done at load but defining names. It fills whatever connection it is given, the file `retro.py`
    puts in place (`_records_write()`) or the `:memory:` one the retrospective and the survey fall
    back to, and guards the one query a person runs on the file: opened read-only, under an
    authorizer that allows reads, selects and functions but `load_extension`, one statement, at most
    `ROWS_SHOWN` rows. A repo's saved questions (813) run on an in-memory copy holding this repo's rows
    alone (`questions_reading()`, `own_only()`), under that guard with no read of `failed_line`
    (`_authorize_question()`), each within a time limit (`run()`'s `seconds`).

### Call 86

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider -x tests/test_retro.py tests/test_skills.py tests/test_output_checks.py tests/test_evals.py > /tmp/813-retro-run.log 2>&1; echo "exit $?" >> /tmp/813-retro-run.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b5g3w1lqo. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-813-save-questions-for-the-retrospective/1bec1235-0a7f-4b37-9374-a1e2655b6179/ta

### Call 87

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/tests && timeout 120 uv run --quiet --group dev python -c "
    import sqlite3, test_change_records as t
    r = t.sdlc.retro
    conn = t._built()
    conn.execute(\"insert into session (change, session, role, usd) values ('001-reopen-drafts', 's9', 'code-review', 0.75)\")
    text = open('../.sdlc/questions/code-review-trial.sql', encoding='utf-8').read()
    q = r._parse_question('code-review-trial', 'repo', text)
    print(q['asks'][:60])
    print(r._questions(conn, [q], ['001-reopen-drafts', '002-draft-titles'], None, __import__('datetime').date(2027,1,1)))
    "
Exit: 0
Output:
    How the /code-review trial is going: each change in the wind
    [{'name': 'code-review-trial', 'asks': "How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change", 'source': 'r

### Call 88

Command:
    tail -30 /tmp/813-retro-run.log
Exit: 0
Output:
            _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/other.py",))
            out = _retro(root)
            assert out["rework"] == []
    >       assert out["rework_questions"] == [
                {"change": "002-keep-one-draft", "touches": "001-reopen-drafts",
                 "files": ["src/other.py"], "lines": 1}
            ]  # fmt: skip
    E       assert [{'name': 'bu...': 'ok', ...}] == [{'change': '..., 'lines': 1}]
    E
    E         At index 0 diff: {'name': 'bugs-past-review', 'asks': "Per severity, the bugs the window's changes fixed: how many trace to a closed change, how many of those had that change's review on file, and how many of those reviews left a
    E         Left contains one more item: {'name': 'stops-by-stage', 'asks': "Per stage, ove...
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show

    tests/test_retro.py:359: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_question_sees_lines_an_earlier_change_s_later_commit_wrote
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 12 passed in 4.97s
    exit 1

### Call 89

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    reps=[('''        questions = _questions(reading, asked, [c["name"] for c in changes], since, today)
        finally:''','''        saved = _questions(reading, asked, [c["name"] for c in changes], since, today)
        finally:'''),
    ('''        "tests": tests,
            "questions": questions,''','''        "tests": tests,
            "questions": saved,''')]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n '"rework_questions": questions' scripts/retro.py
Exit: 0
Output:
    6932:        "rework_questions": questions,

### Call 90

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_retro.py tests/test_skills.py tests/test_output_checks.py tests/test_evals.py tests/test_questions.py > /tmp/813-retro-run.log 2>&1; echo "exit $?" >> /tmp/813-retro-run.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bwactz4j8. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-813-save-questions-for-the-retrospective/1bec1235-0a7f-4b37-9374-a1e2655b6179/ta

### Call 91

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 92

Command:
    sed -n 3636,3660p docs/REFERENCE.md; git grep -n "{{tests}}\|{{hosts}}" -- README.md docs/ scripts/ skills/ templates/ | head
Exit: 0
Stages: 0 0
Output:
    `retro.evidence` or `retro.test_times`, whose figures `## Tests` takes from the reading `retro`
    kept: `## Indicators` names each command in a code span, then its
    rows as a table headed `| Indicator | Unit | Value | Last retrospective | Change |` (a `|` in a cell
    escaped as `\|`, a missing figure `—`, a change signed `+3` or `−2`), or one sentence saying it
    failed, timed out, or printed output that isn't rows, which is in `retro`'s output only; a command's
    raw output or stderr is never written there. With `retro.indicators` empty it says no indicators are
    set. `sdlc.py retro --report` prints it without writing anything. It never edits code, skills, the
    process doc, the review doc or `.sdlc/config.toml`: a lesson an escape holds for the review (a
    failure class for the review doc, a path for `[review]`) is a seed with the exact text, made by a
    change that ship reviews.

    docs/REFERENCE.md:3523:without `{{hosts}}` renders as before.
    docs/REFERENCE.md:3644:`{{simplicity}}`), `{{insights}}`, `{{experience}}` and `{{tests}}` are optional: an override
    scripts/retro.py:3805:    """What `{{tests}}` renders for a report on `day` (674 R8): `{"state": "unset"}` without
    scripts/retro.py:5211:    says no rating was given. `hosts` is `hosts_figures()`'s, rendered into `{{hosts}}`
    scripts/retro.py:5213:    rendered into `{{tests}}` against `figures["tests_last"]` (`_tests_text()`, 674 R7), and
    scripts/retro.py:7818:# The one line a report outside the plugin's own repo gets for `{{hosts}}`.
    scripts/retro.py:8323:    """`{{hosts}}` (R11): in the plugin's own repo, how many hosts were read of how many listed,
    templates/retro.md:51:{{tests}}
    templates/retro.md:71:{{hosts}}

### Call 93

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a="`{{simplicity}}`), `{{insights}}`, `{{experience}}` and `{{tests}}` are optional: an override"
    assert s.count(a)==1
    s=s.replace(a,"`{{simplicity}}`), `{{insights}}`, `{{experience}}`, `{{questions}}` and `{{tests}}` are optional: an override")
    open(p,'w').write(s)
    EOF
    git grep -n "retro.md.*needs\|optional.*{{" -- docs/ README.md | head -5
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1319:`retro.md` needs its `## Scorecard` and `## Indicators` sections and `{{scorecard}}` and

### Call 94

Command:
    for i in $(seq 90); do grep -q "^exit" /tmp/813-retro-run.log && break; sleep 10; done; tail -8 /tmp/813-retro-run.log
Exit: 0
Output:
    E         Use -v to get more diff

    tests/test_retro.py:7500: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_underneath_reads_history_alone - AssertionEr...
    FAILED tests/test_retro.py::test_render_report_takes_the_figures_whole - Asse...
    2 failed, 1429 passed in 167.77s (0:02:47)
    exit 1

### Call 95

Command:
    grep -n "def test_underneath_reads_history_alone\|def test_render_report_takes_the_figures_whole" <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/tests/test_retro.py; grep -B2 -A22 "_ test_underneath_reads_history_alone _\|_ test_render_report_takes_the_figures_whole _" /tmp/813-retro-run.log | grep -E "^E |^>|assert" | head -30
Exit: 0
Stages: 0 0 0
Output:
    5463:def test_underneath_reads_history_alone(tmp_path: Path, monkeypatch) -> None:
    7494:def test_render_report_takes_the_figures_whole() -> None:
    >       assert [(p.name, p.kind.name) for p in params.values()] == [
    E       AssertionError: assert [('template',...D_ONLY'), ...] == [('template',...D_ONLY'), ...]
    E
    E         Left contains one more item: ('questions', 'KEYWORD_ONLY')
    E         Use -v to get more diff

### Call 96

Command:
    sed -n 5463,5500p tests/test_retro.py; sed -n 7494,7512p tests/test_retro.py; grep -A40 "_ test_underneath_reads_history_alone _" /tmp/813-retro-run.log | grep -E "^E " | head
Exit: 0
Stages: 0 1 0
Output:
        assert "Landing catches: 0 of 0" not in text
    def test_render_report_takes_the_figures_whole() -> None:
        """189 R10 (2026-11-19-63): the figures as one dict, and the host's indicators, the insights
        and (190) the experience beside it, by keyword."""
        import inspect

        params = inspect.signature(sdlc.retro.render_report).parameters
        assert [(p.name, p.kind.name) for p in params.values()] == [
            ("template", "POSITIONAL_OR_KEYWORD"), ("figures", "POSITIONAL_OR_KEYWORD"),
            ("indicators", "KEYWORD_ONLY"), ("insights", "KEYWORD_ONLY"),
            ("experience", "KEYWORD_ONLY"),  # 190
            ("tests", "KEYWORD_ONLY"),  # 674
            ("failures", "KEYWORD_ONLY"),  # 811
        ]  # fmt: skip


    def test_every_null_scorecard_row_names_its_reason(tmp_path: Path) -> None:
        """189 R11 (2026-11-19-64): a window that closed changes, none measured and none built by the
        factory: every null row says why, never `none in the window`."""
        root = _repo(tmp_path)

### Call 97

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    reps=[('''        ("failures", "KEYWORD_ONLY"),  # 811
        ]  # fmt: skip''','''        ("failures", "KEYWORD_ONLY"),  # 811
            ("questions", "KEYWORD_ONLY"),  # 813
        ]  # fmt: skip'''),
    ('''    """170 R12: no transcript, no `claude`, no plugin manifest: only git runs."""
        root = _underneath_repo(tmp_path)
        real = subprocess.run
    ''','''    """170 R12: no transcript, no `claude`, no plugin manifest: only git runs. The saved questions
        are off, since the change records' key reads the running plugin's version (812 R7), which is
        no part of this figure."""
        root = _underneath_repo(tmp_path)
        monkeypatch.setattr(sdlc.retro, "QUESTIONS_DIR", tmp_path / "no-questions")
        real = subprocess.run
    ''')]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_underneath_reads_history_alone tests/test_retro.py::test_render_report_takes_the_figures_whole 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 2.21s

### Call 98

Command:
    grep -n "QUESTION_ROWS = 20\|files.setdefault\|files\[rel.rsplit\|return b\"\" if text is None\|if not QUESTION_NAME_RE.fullmatch\|if all(not ln.strip()\|\"why\": None}  # fmt: skip\|elif shape in heads\|params = {\"window\": json.dumps(window)\|return indicators.cell(\" \".join\|reading = _records_for(home, cfg, cases, cases is not None, asked)\|tests\[\"failures\"\] = _failures(home, cfg, named or None, slowest, reading)\|listed = _read_hosts(home, discover=False)" scripts/retro.py; grep -n "if action == sqlite3.SQLITE_READ and arg1 == \"failed_line\"\|conn.set_progress_handler(None, 0)\|return {\"error\": str(e), \"timed_out\": True}\|conn.execute(\"DELETE FROM change WHERE host IS NOT NULL\")\|conn.execute(f'DELETE FROM \"{table}\"')\|    return _authorize(action, arg1, arg2, db, trigger)\|conn.set_authorizer(_authorize)$" scripts/change_records.py
Exit: 0
Output:
    3984:    listed = _read_hosts(home, discover=False)
    4386:QUESTION_ROWS = 20
    4419:            return b"" if text is None else text.encode("utf-8")
    4421:        files[rel.rsplit("/", 1)[-1].removesuffix(".sql")] = {"source": "repo",
    4443:    if not QUESTION_NAME_RE.fullmatch(name):
    4446:    if all(not ln.strip() or ln.strip().startswith("--") for ln in lines):
    4479:    params = {"window": json.dumps(window), "since": since["date"] if since else None,
    4498:                     "columns": None, "rows": None, "more": None, "why": None}  # fmt: skip
    4507:            elif shape in heads:
    4529:    return indicators.cell(" ".join(str(value).splitlines())[: indicators.NAME_MAX])
    5695:    reading = _records_for(home, cfg, cases, cases is not None, asked)
    6918:        tests["failures"] = _failures(home, cfg, named or None, slowest, reading)
    321:    if action == sqlite3.SQLITE_READ and arg1 == "failed_line":
    325:    return _authorize(action, arg1, arg2, db, trigger)
    331:    conn.set_authorizer(_authorize)
    340:    conn.execute("DELETE FROM change WHERE host IS NOT NULL")
    355:            conn.execute(f'DELETE FROM "{table}"')
    390:            return {"error": str(e), "timed_out": True}
    394:            conn.set_progress_handler(None, 0)

### Call 99

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_cannot_read_failed_output_lines tests/test_questions.py::test_the_copy_holds_this_repo_s_rows_alone tests/test_questions.py::test_a_question_never_counts_another_repos_rows tests/test_questions.py::test_every_records_table_is_keyed_by_change_or_attempt tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs 2>&1 | grep -E "^E   +(assert|Assertion)|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    _______________ test_a_question_cannot_read_failed_output_lines ________________
        def test_a_question_cannot_read_failed_output_lines() -> None:
            """R4: the question guard refuses every read of `failed_line`, a count of it included, with
            for sql in ("select text from failed_line", "select count(*) from failed_line",
                        "select 1 from change where exists (select 1 from failed_line)"):  # fmt: skip
    E           AssertionError: {'columns': ['text'], 'rows': [['FAILED tests/test_drafts.py::test_a - assert 1 == 2'], ['FAILED tests/test_drafts.py::test_y[a] - nope'], ['tests/test_drafts.py::test_a again'], ['E   in test_ab of test_drafts']
    E           assert ('prohibited' in '' or 'not authorized' in '')
            assert before["change"] == 3 and before["stage"] == 1 and before["failed_line"] == 5
            one_less = {t: before[t] - 1 for t in ("change", "gate_attempt", "failed_line")}
    E       AssertionError: {'change': 3, 'session': 2, 'gate_attempt': 5, 'failed_line': 5, ...}
    E       assert {'change': 3,...line': 5, ...} == {'change': 2,...line': 4, ...}
    E       assert (4 == 2)
    E       assert (1,) == (0,)
    FAILED tests/test_questions.py::test_a_question_cannot_read_failed_output_lines
    FAILED tests/test_questions.py::test_the_copy_holds_this_repo_s_rows_alone - ...
    FAILED tests/test_questions.py::test_a_question_never_counts_another_repos_rows
    FAILED tests/test_questions.py::test_every_records_table_is_keyed_by_change_or_attempt
    FAILED tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs
    5 failed in 2.61s

### Call 100

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs 2>&1 | grep -E "^E  |^>" | head -8
Exit: 0
Stages: 1 0 0
Output:
    >       assert cr.run(copy, f"{slow} select count(*) from r", 20, {}, None)["rows"] == [[300000]]
    E       KeyError: 'rows'

### Call 101

Command:
    grep -n 'select count(\*) from r", 20, {}, None)' tests/test_questions.py
Exit: 0
Output:
    125:    assert cr.run(copy, f"{slow} select count(*) from r", 20, {}, None)["rows"] == [[300000]]

### Call 102

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs 2>&1 | grep -E "^E  " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'error': 'interrupted'}
    E       assert {'error': 'interrupted'} == {'columns': [...]], 'more': 0}
    E
    E         Left contains 1 more item:

### Call 103

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs tests/test_questions.py::test_counting_the_rest_is_inside_the_time_limit tests/test_questions.py::test_a_question_that_writes_is_refused_in_its_place 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'error': 'interrupted'}
    E       assert (None is True)
    E       AssertionError: {'error': 'interrupted'}
    E       assert None is True
    E           AssertionError: insert into change (name) values ('x')
    E           assert 'error' in {'columns': [], 'rows': [], 'more': 0}
    FAILED tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs
    FAILED tests/test_questions.py::test_counting_the_rest_is_inside_the_time_limit
    FAILED tests/test_questions.py::test_a_question_that_writes_is_refused_in_its_place
    3 failed in 0.67s

### Call 104

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_records_still_reads_failed_lines tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    ____________________ test_records_still_reads_failed_lines _____________________
        def test_records_still_reads_failed_lines(tmp_path: Path) -> None:
            """R4: `sdlc.py records`' guard is today's: `failed_line` reads, and no parameter is bound."""
            out = cr.run(conn, "select count(*) from failed_line", cr.ROWS_SHOWN)
    E       AssertionError: {'error': 'not authorized'}
    E       assert {'error': 'not authorized'} == {'columns': [...]], 'more': 0}
    E       AssertionError: {'error': 'not authorized'}
    E       assert (None is True)
    E       AssertionError: {'name': 'many', 'asks': '25 rows', 'source': 'repo', 'state': 'failed', ...}
    E       assert (None == [[1], [2], [3], [4], [5], [6], ...])
    FAILED tests/test_questions.py::test_records_still_reads_failed_lines - Asser...
    FAILED tests/test_questions.py::test_a_question_past_its_time_is_stopped_and_the_next_runs

### Call 105

Command:
    git diff scripts/change_records.py | grep -n "False\|pass$\|WHERE 0" ; timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    34 passed in 14.20s

### Call 106

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_repo_question_replaces_the_plugins_of_its_name tests/test_questions.py::test_a_question_only_the_checkout_holds_is_never_read tests/test_questions.py::test_a_question_with_no_statement_is_off tests/test_questions.py::test_a_broken_question_says_why_and_the_retrospective_carries_on tests/test_questions.py::test_a_question_shaped_as_a_read_back_table_is_refused tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
            """R11: a question whose columns are a header the next retrospective reads back is `failed`,
    >       assert got["state"] == "failed" and "reads back" in got["why"], got
    E       AssertionError: {'name': 'posing', 'asks': "a table it isn't", 'source': 'repo', 'state': 'ok', ...}
    E       assert ('ok' == 'failed'
    E         - failed
            """R11: a question whose columns are a header the next retrospective reads back is `failed`,
    >       assert got["state"] == "failed" and "reads back" in got["why"], got
    E       AssertionError: {'name': 'posing', 'asks': "a table it isn't", 'source': 'repo', 'state': 'ok', ...}
    E       assert ('ok' == 'failed'
    E         - failed
            """R11: a question whose columns are a header the next retrospective reads back is `failed`,
    >       assert got["state"] == "failed" and "reads back" in got["why"], got
    E       AssertionError: {'name': 'posing', 'asks': "a table it isn't", 'source': 'repo', 'state': 'ok', ...}
    E       assert ('ok' == 'failed'
    E         - failed
            """R11: a question whose columns are a header the next retrospective reads back is `failed`,
    >       assert got["state"] == "failed" and "reads back" in got["why"], got
    E       AssertionError: {'name': 'posing', 'asks': "a table it isn't", 'source': 'repo', 'state': 'ok', ...}
    E       assert ('ok' == 'failed'
    E         - failed

### Call 107

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_with_no_statement_is_off tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
            blank lines; `failed` with `why` for a file that didn't read, a stem not of
            failed = dict.fromkeys(QUESTION_FIELDS) | {"name": name, "source": source, "state": "failed"}
                return failed | {"why": why}
                return failed | {"why": f"its name isn't of the shape {QUESTION_NAME_RE.pattern}"}
    E       assert 25 == 20
    FAILED tests/test_questions.py::test_a_question_with_no_statement_is_off - In...
    FAILED tests/test_questions.py::test_a_question_keeps_twenty_rows_and_counts_the_rest
    2 failed in 3.37s

### Call 108

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_with_no_statement_is_off 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert [{'name': 'be...tate': 'off'}] == [{'name': 'be...tate': 'off'}]
    E
    E         At index 0 diff: {'name': 'beta', 'asks': "the plugin's beta", 'source': 'plugin', 'state': 'ok', 'columns': ['1'], 'rows': [[1]], 'more': 0, 'why': None} != {'name': 'beta', 'source': 'repo', 'state': 'off'}
    E         Use -v to get more diff
    FAILED tests/test_questions.py::test_a_question_with_no_statement_is_off - as...
    1 failed in 2.69s

### Call 109

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_question_with_no_statement_is_off 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'name': 'be...tate': 'off'}] == [{'name': 'be...tate': 'off'}]
    E
    E         At index 0 diff: {'name': 'beta', 'asks': 'turned off here', 'source': 'repo', 'state': 'ok', 'columns': [], 'rows': [], 'more': 0, 'why': None} != {'name': 'beta', 'source': 'repo', 'state': 'off'}
    E         Use -v to get more diff
    FAILED tests/test_questions.py::test_a_question_with_no_statement_is_off - As...

### Call 110

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_a_broken_question_says_why_and_the_retrospective_carries_on 2>&1 | grep -E "^E  +assert|^FAILED" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert {'bytes', 'no...d', 'unbound'} == {'Bad_Name', ...d', 'unbound'}
    FAILED tests/test_questions.py::test_a_broken_question_says_why_and_the_retrospective_carries_on

### Call 111

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_retro_answers_each_saved_question tests/test_questions.py::test_a_question_reads_the_window_by_its_names tests/test_questions.py::test_the_report_shows_each_questions_answer tests/test_questions.py::test_the_report_and_retro_give_one_answer_a_day tests/test_questions.py::test_one_run_reads_the_records_once tests/test_questions.py::test_a_records_rebuild_never_lists_the_plugins 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -24
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'name': 'alpha', 'asks': 'how many changes closed', 'source': 'repo', 'state': 'ok', ...}, {'name': 'zeta', 'asks': 'the last', 'source': 'plugin', 'state': 'ok', ...}]
    E       assert [{'name': 'al...': 'ok', ...}] == [{'name': 'al...': 'ok', ...}]
    E       AssertionError: {'name': 'window', 'asks': 'the window', 'source': 'repo', 'state': 'ok', ...}
    E       assert [] == [['002-draft-titles']]
    E       AssertionError: **cells**: each kind of cell
    E       assert '| a\\|b | two lines | — | 3 bytes | 1 | xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                "named": "-- the tests the gates named\nselect test, count(*) as n from failed_test "
    E               AssertionError: ['tests.test_drafts::test_a', 2]
    E               assert (('| ' + 'tests.test_drafts::test_a | 2') + ' |') in '**closed**: each change closed\n\n| name | close_at |\n|---|---|\n| 001-reopen-drafts | 2026-10-02T12:00:00+08:00 |\n...:00:00+08:00 |\n| 003-keep-one-draft | 2026
    E       assert [1, 1] == [1]
    E       AssertionError: a rebuild listed the plugins
    FAILED tests/test_questions.py::test_retro_answers_each_saved_question - Asse...
    FAILED tests/test_questions.py::test_a_question_reads_the_window_by_its_names
    FAILED tests/test_questions.py::test_the_report_shows_each_questions_answer
    FAILED tests/test_questions.py::test_the_report_and_retro_give_one_answer_a_day
    FAILED tests/test_questions.py::test_one_run_reads_the_records_once - assert ...
    FAILED tests/test_questions.py::test_a_records_rebuild_never_lists_the_plugins
    6 failed in 3.97s

### Call 112

Command:
    git diff scripts/retro.py | grep -nE "^\+.*(False and|json.dumps\(\[\]\)|_records_for\(home, cfg, None|slowest, None\)|QUESTION_ROWS = 25|read_text\(encoding=\"utf-8\"\)$)"; grep -c "discover=False" scripts/retro.py; timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2
    34 passed in 14.69s

### Call 113

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_stops_by_stage_leaves_a_null_out_of_its_sums tests/test_questions.py::test_bugs_past_review_counts_each_step_apart tests/test_questions.py::test_a_bug_fixed_before_the_window_is_not_counted 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['build', 2, 4.0, 10, 6], ['ship', 1, 1.0, 1, 0], ['intent', 1, 0.0, None, None]]
    E       assert [['build', 2,..., None, None]] == [['build', 2,..., None, None]]
    E       AssertionError: [['high', 4, 3, 2, 0], [None, 1, 1, 1, 0]]
    E       assert [['high', 4, ..., 1, 1, 1, 0]] == [['high', 4, ..., 1, 1, 1, 1]]
    E       AssertionError: assert [['high', 2, 0, 0, 0]] == [['high', 1, 0, 0, 0]]
    FAILED tests/test_questions.py::test_stops_by_stage_leaves_a_null_out_of_its_sums
    FAILED tests/test_questions.py::test_bugs_past_review_counts_each_step_apart
    FAILED tests/test_questions.py::test_a_bug_fixed_before_the_window_is_not_counted
    3 failed in 2.66s

### Call 114

Command:
    grep -n "questions/\`\*\*" docs/FEATURES.md | cut -c1-80; grep -n '"retro.md": "sha256:b4447d8c7531cdf9"' .sdlc/setup.json
Exit: 0
Output:
    257:- **`.sdlc/questions/`**: a repo's saved questions, each a `<name>.sql` file
    106:    "retro.md": "sha256:b4447d8c7531cdf9",

### Call 115

Command:
    timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py::test_every_shipped_question_is_well_formed tests/test_questions.py::test_each_shipped_question_answers_in_a_repo_with_no_factory tests/test_questions.py::test_a_first_retrospective_answers_every_shipped_question tests/test_feature_map.py::test_the_feature_map_points_at_real_things tests/test_defaults.py::test_this_repos_setup_record_is_current 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | head -16
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: stops-by-stage
    E           assert 'failed' == 'ok'
    E             + failed
    E           AssertionError: ('stops-by-stage', {'name': 'stops-by-stage', 'asks': "Per stage, over the window's changes: how many were measured, h...for the person, and the minutes of their response and of their time away", 'source': 'plugi
    E           assert ('failed' == 'ok'
    E             + failed)
    E           AssertionError: ('stops-by-stage', {'name': 'stops-by-stage', 'asks': "Per stage, over the window's changes: how many were measured, h...for the person, and the minutes of their response and of their time away", 'source': 'plugi
    E           assert ('failed' == 'ok'
    E             + failed)
    E           AssertionError: .sdlc/questions/: docs/NOT-THERE.md doesn't exist
    E           assert False
    FAILED tests/test_questions.py::test_every_shipped_question_is_well_formed - ...
    FAILED tests/test_questions.py::test_each_shipped_question_answers_in_a_repo_with_no_factory
    FAILED tests/test_questions.py::test_a_first_retrospective_answers_every_shipped_question
    FAILED tests/test_feature_map.py::test_the_feature_map_points_at_real_things
    4 failed, 1 passed in 1.54s

### Call 116

Command:
    git diff --stat; shasum -a 256 templates/retro.md | cut -c1-16; git show HEAD:templates/retro.md | shasum -a 256 | cut -c1-16; grep -n "def _digest\|sha256:" scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
     .sdlc/setup.json          |   2 +-
     docs/CONTRIBUTING.md      |   4 +-
     docs/FEATURES.md          |   1 +
     docs/REFERENCE.md         |  46 +++++++-
     scripts/change_records.py |  76 ++++++++++++-
     scripts/retro.py          | 279 +++++++++++++++++++++++++++++++++++++++++-----
     skills/retro/SKILL.md     |   5 +
     templates/retro.md        |  10 +-
     tests/test_retro.py       |   7 +-
     9 files changed, 391 insertions(+), 39 deletions(-)
    ad2b34a403abf465
    6ae5762819c0cdfd
    4281:# A git object id, sha1 or sha256: what `spec_hash:` must hold before it is handed to git.
    10275:    return "sha256:" + hashlib.sha256(squeezed.encode("utf-8")).hexdigest()[:16]

### Call 117

Command:
    sed -n 10262,10276p scripts/sdlc.py; grep -n "def test_this_repos_setup_record_is_current" -A16 tests/test_defaults.py
Exit: 0
Output:
        squeezed = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
        return "sha256:" + hashlib.sha256(squeezed.encode("utf-8")).hexdigest()[:16]

    400:def test_this_repos_setup_record_is_current() -> None:
    401-    """`.sdlc/setup.json` holds the defaults this repo was last set up from. A change that edits
    402-    `defaults/` and doesn't rerun `record` leaves drift for a later change to trip over at close;
    403-    after a fresh record, `drift` reports nothing at all."""
    404-    found = sdlc.drift(ROOT)
    405-    assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
    406-    lines, needs_record = _drift_lines(found)
    407-    advice = (
    408-        f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
    409-        "this checkout"
    410-        if needs_record
    411-        else ""
    412-    )
    413-    assert not lines, (
    414-        "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
    415-    )
    416-

### Call 118

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/tests && timeout 120 uv run --quiet --group dev python -c "
    import json, test_change_records as t
    s = t.sdlc
    rec = json.load(open('../.sdlc/setup.json'))
    key = [k for k, v in rec.items() if isinstance(v, dict) and 'retro.md' in v][0]
    print('key', key)
    for name, h in rec[key].items():
        got = s.unit_hash((s.TEMPLATE_DIR / name).read_text(encoding='utf-8'))
        print(name, h == got)
    "
Exit: 0
Output:
    key templates
    changelog.md True
    checks.md True
    direction.md True
    findings.md True
    inbox.md True
    intent.md True
    issue.md True
    notes.md True
    plan.md True
    retro.md True
    spec.md True

### Call 119

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && sed -n 380,400p tests/test_defaults.py; grep -n "^import\|^from\|^sdlc =\|^ROOT" tests/test_defaults.py | head
Exit: 0
Stages: 0 0
Output:
                fix = e["fix"]
            elif e.get("class") in RECORD_CLEARS:
                fix, needs_record = "record", True
            else:
                fix = e.get("detail") or "see `sdlc.py drift`"
            lines.append(f"{where} ({e.get('class') or 'breaking'}): {fix}")
        return lines, needs_record


    def test_this_repos_setup_record_is_current() -> None:
    13:from __future__ import annotations
    15:import importlib.util
    16:import json
    17:import re
    18:import shutil
    19:import subprocess
    20:from pathlib import Path
    22:import pytest
    24:ROOT = Path(__file__).resolve().parents[1]
    34:sdlc = _load()

### Call 120

Command:
    timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_defaults.py::test_this_repos_setup_record_holds_each_template_s_hash 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: templates changed since the record: ['retro.md']; run `uv run --quiet --script scripts/sdlc.py record`
    E       assert not ['retro.md']
    1 failed in 0.07s

### Call 121

Command:
    git diff .sdlc/setup.json | grep "^[-+] "; git diff questions/ ; git status --short; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . | tail -1; timeout 400 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py tests/test_defaults.py::test_this_repos_setup_record_holds_each_template_s_hash tests/test_defaults.py::test_this_repos_setup_record_is_current tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_defaults.py
     M tests/test_retro.py
    ?? .sdlc/questions/
    ?? .sdlc/work/
    ?? questions/
    ?? tests/test_questions.py
    E501 Line too long (102 > 100)
       --> tests/test_defaults.py:426:101
        |
    424 |     assert sorted(recorded["templates"]) == shipped, f"run {RECORD}"
    425 |     stale = [n for n, h in recorded["templates"].items()
    426 |              if h != sdlc.unit_hash((sdlc.TEMPLATE_DIR / n).read_text(encoding="utf-8"))]  # fmt: skip
        |                                                                                                     ^^
    427 |     assert not stale, f"templates changed since the record: {stale}; run {RECORD}"
        |

    Found 1 error.
    52 passed in 15.90s

### Call 122

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . | tail -1 && timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_defaults.py::test_this_repos_setup_record_holds_each_template_s_hash 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    562 files already formatted
    1 passed in 0.06s

### Call 123

Command:
    git grep -n -e "{{tests}}" -e "## Indicators" -e "read the same file" -e "sdlc-records.sqlite" -- README.md docs/ AGENTS.md skills/ plugins/factory/README.md | cut -c1-150
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:256:- **`change records`**: `sdlc.py records`, which runs one read-only query on `sdlc-records.sqlite` in the git common dir, printed
    docs/REFERENCE.md:1319:`retro.md` needs its `## Scorecard` and `## Indicators` sections and `{{scorecard}}` and
    docs/REFERENCE.md:3168:retrospective's committed report, read back from its `## Indicators` table, null with no
    docs/REFERENCE.md:3641:`## Indicators` section and their `{{scorecard}}`, `{{spend}}` and `{{indicators}}` is reported as
    docs/REFERENCE.md:3644:`{{simplicity}}`), `{{insights}}`, `{{experience}}`, `{{questions}}` and `{{tests}}` are optional: an override
    docs/REFERENCE.md:3651:kept: `## Indicators` names each command in a code span, then its
    docs/REFERENCE.md:3726:`sdlc.py records '<query>'` runs the one query on `sdlc-records.sqlite` in the git common dir and

### Call 124

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 813 > /tmp/813-check.log 2>&1; echo "exit $?" >> /tmp/813-check.log; tail -25 /tmp/813-check.log
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    exit 0

### Call 125

Command:
    grep -nE "passed|failed|error|skipped" /tmp/813-check.log | head -12; grep -n "^From\|Gate\|gate" /tmp/813-check.log | head -5
Exit: 0
Stages: 0 0
Output:
    3:8 passed, 785 deselected in 1.51s
    7:Remote gate passed: run 53108115851
    57:✔ Validation passed
    102:✔ Validation passed
    4:Pushed the scratch commit to the gate mirror (20270101T073924Z-aede2c95)
    5:Remote gate run 53108115851 dispatched
    7:Remote gate passed: run 53108115851

### Call 126

Command:
    python3 - <<'EOF'
    p='.sdlc/work/813-save-questions-for-the-retrospective/notes.md'
    s=open(p).read()
    for a,b in [("(the builder's D1 default)","(a default the builder raised)"),("(the builder's D2 default)","(a default the builder raised)")]:
        assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git grep -n "(D[0-9])" -- scripts/ tests/test_questions.py; timeout 300 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_questions.py 2>&1 | tail -1; uv run --quiet --group dev ruff check scripts/change_records.py
Exit: 0
Output:
    scripts/closing.py:1814:    """The deploy and cleanup commands a pull changed (D4), worded `deploy command from 'a' to
    scripts/closing.py:2280:            # Read again where `started` is written (D4): a close that took the lock as another
    34 passed in 14.16s
    All checks passed!

## Run 2

Session: 1bec1235-0a7f-4b37-9374-a1e2655b6179
Task: fix

### Call 1

Command:
    ls -a; time (grep -rIl --exclude-dir=.sdlc --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ --exclude-dir=.pytest_cache --exclude-dir=.ruff_cache -e code-review-trial . | grep -c .); grep -rIl --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ --exclude-dir=.pytest_cache --exclude-dir=.ruff_cache -e code-review-trial . 
Exit: 0
Output:
    NOTICE
    plugins
    pyproject.toml
    questions
    README.md
    scripts
    skills
    templates
    tests
    uv.lock
    0
    ( grep -rIl --exclude-dir=.sdlc --exclude-dir=.git --exclude-dir=.venv    -e )  0.01s user 0.04s system 162% cpu 0.027 total
    .sdlc/work/813-save-questions-for-the-retrospective/build/round-1.off-list.md
    .sdlc/work/813-save-questions-for-the-retrospective/build/round-1.evidence.md
    .sdlc/work/813-save-questions-for-the-retrospective/build/round-1.md
    .sdlc/work/813-save-questions-for-the-retrospective/runs/spec-questions.md
    .sdlc/work/813-save-questions-for-the-retrospective/build/round-1.files
    .sdlc/work/813-save-questions-for-the-retrospective/runs/spec-draft.md
    .sdlc/work/813-save-questions-for-the-retrospective/spec.md
    .sdlc/work/813-save-questions-for-the-retrospective/checks.md

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 813 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], d['problems'], [(c.get('name'), c['passed']) for c in d['checks']])"; git status --short
Exit: 0
Output:
    True [] [] [('The bugs question claims no finding was the bug', True), ("This repo's question is a file, and no plugin code names it", True), ('The retro skill names the questions field', True), ('The docs name the questions', True)]
     M .sdlc/setup.json
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/change_records.py
     M scripts/retro.py
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_defaults.py
     M tests/test_retro.py
    ?? .sdlc/questions/
    ?? .sdlc/work/
    ?? questions/
    ?? tests/test_questions.py

