# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 87c9cbfc-e15f-487d-84dd-19c336cd96f2
Task: build

### Call 1

Command:
    ls .sdlc/work/811-query-change-records && cat .sdlc/work/811-query-change-records/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --group dev pytest -q -m portable`: R4's and R6's tests pass. This is what CI's Windows
      job runs.
    - `uv run --quiet --script scripts/sdlc.py records --schema`: five `CREATE TABLE` statements.
    - `uv run --quiet --script scripts/sdlc.py records "select count(*) from gate_attempt where verdict = 'FAIL'"`:
      about 140 on this repo's history (136 gate records held a failed attempt on 2027-01-01). The
      `change` table should hold roughly 695 rows and finish building in a few seconds. If it takes
      much longer, the plan reads the listings in fewer git calls.
    - `uv run --quiet --script scripts/sdlc.py records "delete from change"`: exit 1, saying why.
    - The person's checks:
      - Build the suite record (`uv run --group dev python tests/suite_tally.py build`), run
        `/sdlc:retro`, and read the failures table under `## Tests`. Each slowest test shows its count,
        or "nothing recorded", with the undercount sentence after it.
      - Run `/sdlc:survey` and check the preview's failure figures.
      - The skills' cases for `retro` and `survey` (`sdlc.py run-cases`) are a paid run, the person's to
        choose.

    ?? .sdlc/work/
    66b679bc Close 807-register-copy-keeps-every-update
    7eba507b The register's copy keeps every update, and uninstall lists a passage in an imported guide
    fbd5e991 Close 797-own-fork-pull-request-waits-on-review

### Call 2

Command:
    ls -R .sdlc/work/811-query-change-records/build .sdlc/work/811-query-change-records/runs; git status --short -uall | head; wc -l scripts/retro.py scripts/run_records.py scripts/metrics.py scripts/sdlc.py scripts/indicators.py tests/test_retro.py tests/test_modules.py; echo $SDLC_CPUS
Exit: 0
Output:
    spec-writer.sessions
    ?? .sdlc/work/811-query-change-records/build/base-shots.md
    ?? .sdlc/work/811-query-change-records/intent.md
    ?? .sdlc/work/811-query-change-records/plan.md
    ?? .sdlc/work/811-query-change-records/runs/builder.sessions
    ?? .sdlc/work/811-query-change-records/runs/costs.jsonl
    ?? .sdlc/work/811-query-change-records/runs/machine-use.jsonl
    ?? .sdlc/work/811-query-change-records/runs/session-start.jsonl
    ?? .sdlc/work/811-query-change-records/runs/spec-draft.md
    ?? .sdlc/work/811-query-change-records/runs/spec-questions.md
    ?? .sdlc/work/811-query-change-records/runs/spec-writer.sessions
        9019 scripts/retro.py
        5026 scripts/run_records.py
        2558 scripts/metrics.py
       19030 scripts/sdlc.py
         829 scripts/indicators.py
       10317 tests/test_retro.py
        4131 tests/test_modules.py
       50910 total
    1

### Call 3

Command:
    head -120 scripts/retro.py; grep -n "^def \|^[A-Z_]* = \|^class " scripts/retro.py | head -400
Exit: 0
Stages: 0 0
Output:
    7219:def _pool(closed: list[dict], dropped: list[dict], read: int) -> dict:
    7254:def _by_way_medians(closed: list[dict]) -> dict:
    7268:def _host_surface(hosts: list[dict]) -> dict:
    7298:def _when(text: str | None) -> datetime | None:
    7305:def _own_path(path: Path, main: Path) -> bool:
    7311:def _discover(home: Path, known: set[str]) -> tuple[list[str] | None, str]:
    7326:def _read_hosts(home: Path) -> dict | None:
    7360:def hosts_figures(home: Path, since: dict | None) -> dict:
    7437:def _hosts_text(hosts: dict | None) -> str:
    7475:def cmd_hosts(root: Path, fetch: bool = False) -> int:
    7515:HARNESS_SCHEMA = 1
    7516:HARNESS_NAME_RE = re.compile(r"^harness-(\d{4}-\d{2}-\d{2})\.json$")
    7517:HARNESS_TIMEOUT = 30  # seconds, for `--version`, `--help` and `plugin list`, each
    7518:HARNESS_PROBE_TIMEOUT = 120  # seconds, for the one paid `claude -p`
    7519:HARNESS_PROMPT = "Reply with the single word ok."
    7520:HARNESS_PROBE_ARGS = (
    7525:HARNESS_CLI_KINDS = ("cli", "flags")
    7526:HARNESS_SESSION_KINDS = ("tools", "commands", "agents")
    7527:HARNESS_KINDS = (*HARNESS_CLI_KINDS, *HARNESS_SESSION_KINDS)
    7529:MARKER_KINDS = {"cli": "cli", "flag": "flags", "tool": "tools", "command": "commands",

### Call 4

Command:
    sed -n 318,435p scripts/retro.py; sed -n 1450,1500p scripts/retro.py
Exit: 0
Output:
            if not fixed and rel in (paths := _record_paths()):
                read = sdlc._blobs(home, [f"{sha}:{folder}/{p}" for p in paths])
                fixed.update({p: read[f"{sha}:{folder}/{p}"] for p in paths})
            if rel in fixed:
                return fixed[rel]
            spec = f"{sha}:{folder}/{rel}"
            return sdlc._blobs(home, [spec])[spec]

        def listing(rel: str) -> str:
            if not sha:
                return ""
            listed = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""
            return "\n".join(path[len(folder) + 1 :] for path in listed.splitlines())

        return show, listing


    def _share(part: int, n: int) -> float | None:
        """`part / n` to two places, or None when there is nothing to divide by."""
        return round(part / n, 2) if n else None

### Call 5

Command:
    head -60 scripts/run_records.py; grep -n "def gate_kind\|^HAND_GATE\|def read_gate_attempts\|def parse_costs\|^COSTS\|GATE_RECORD\|def gate_records\|def _gate_files" scripts/run_records.py
Exit: 0
Output:
    """

    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    from collections import Counter
    from collections.abc import Iterator
    from datetime import UTC, datetime, timedelta
    from fractions import Fraction
    378:COSTS = Path("runs") / "costs.jsonl"
    2527:GATE_RECORD_RE = re.compile(r"^build/(?:(?:round|land)-\d+\.gate|gate|land-accept)\.md$")
    2534:    return bool(GATE_RECORD_RE.match(rel))
    2697:def parse_costs(data: bytes) -> dict:
    3290:def gate_kind(name: str) -> str | None:
    3686:HAND_GATE = Path("build") / "gate.md"
    3758:def read_gate_attempts(text: str) -> list[dict]:

### Call 6

Command:
    sed -n 2690,2780p scripts/run_records.py; sed -n 3270,3320p scripts/run_records.py; sed -n 3680,3850p scripts/run_records.py
Exit: 0
Output:
            text = _marked(text, path, mark)
        if login := _login():
            name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
            marked = "|".join(re.escape(m) for m in (CLONE_MARK, HOME_MARK, TMP_MARK))
            text = re.sub(rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(USER_MARK, m[0]), text)
        for shape, mark in DEFUSE:
            text = re.sub(shape, mark, text, flags=re.IGNORECASE)
        for term in _terms(main):
            text = re.sub(term, TERM_MARK, text, flags=re.IGNORECASE)
        return text


    def _marked(text: str, path: Path, mark: str) -> str:
        """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
        a whole path: never inside a longer one, nor right after a mark, whose path it is part of
        (548), so a text marked twice reads as it did once. Any other `>`, a redirect's, is no mark."""
        forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
        marks = "".join(f"(?<!{re.escape(m)})" for m in (CLONE_MARK, HOME_MARK, TMP_MARK, USER_MARK))
        for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
            text = re.sub(rf"(?<![\w.-]){marks}{re.escape(form)}(?![\w-])", mark, text)

### Call 7

Command:
    sed -n 2316,2420p scripts/retro.py
Exit: 0
Output:
                "previous": before,
                "mix": _mix_notes(_gate_seconds(found, recs), before_seconds),
            },
            "round_check": {
                "changes": len(scoped),
                "missed": len(missed),
                "ejections": sum(c["gate_ejections"] for c in scoped),
                "rate": _share(len(missed), len(scoped)),
                "n": len(scoped),
            },
            "machine": machine,
            "use": _machine_use(found, recs),
            "accepts": _accepts(window),
            "red_gate": {
                "builds": len(builds),
                "red": sum(builds),
                "rate": _share(sum(builds), len(builds)),
                "n": len(builds),
            },  # fmt: skip
            "landing": {

### Call 8

Command:
    grep -n "def pipeline_counts" scripts/run_records.py && sed -n "$(grep -n 'def pipeline_counts' scripts/run_records.py | cut -d: -f1),+90p" scripts/run_records.py
Exit: 0
Output:
    def session_roles(show, listing) -> dict[str, str]:
        """The sessions the factory ran as its agents, by session id, from the change's
        `runs/<role>.sessions`: one id a line, written by `factory.py agent`, a role from before read
        as its name now (`RENAMED`). A transcript names no `--agent` role, so this is how measuring
        tells a builder's session from the person's."""
        roles: dict[str, str] = {}
        for path in (listing("runs") or "").splitlines():
            parts = path.split("/")
            if len(parts) != 2 or not parts[1].endswith(SESSIONS):
                continue
            role = parts[1].removesuffix(SESSIONS)
            for line in (show(path) or "").splitlines():
                if line.strip():
                    roles[line.strip()] = RENAMED.get(role, role)
        return roles


    def session_models(show) -> dict[str, str]:
        """The model each factory session ran on, by session id, from the change's

### Call 9

Command:
    sed -n 3620,3750p scripts/retro.py; sed -n 2810,2860p scripts/retro.py
Exit: 0
Output:
    def underneath(changes: list[dict], previous: list[dict] | None) -> dict:
        """What the window's changes ran on against the last window's (`_previous_window()`, None
        with no earlier window): each side's values, and per dimension whether they changed, null
        when either side recorded none. Read from the `Close` trailers alone."""
        now = _underneath_side(changes)
        before = _underneath_side(previous) if previous is not None else None
        changed = {
            k: None if before is None or not now[k] or not before[k] else set(now[k]) != set(before[k])
            for k in UNDERNEATH
        }
        return {"window": now, "previous": before, "changed": changed}


    def _previous_window(home: Path, trunk: str | None, since: dict | None) -> list[dict] | None:
        """The changes closed in the window before this one: from the retrospective before `since`
        (the start of history with none) to `since`; None when there is no `since`."""
        if not since:
            return None
        bounds = sdlc.retrospectives(home, trunk)

### Call 10

Command:
    grep -n "def junit_times\|def junit_files\|^TOP" scripts/indicators.py; sed -n "$(grep -n 'def junit_times' scripts/indicators.py | cut -d: -f1),+75p" scripts/indicators.py
Exit: 0
Output:
        """Whether `text` names `path`'s file as a test loads one by path.

        It does in a string (`"sdlc.py"`) or as a path (`src/drafts.py`, `../src/drafts.py`) that
        `path` ends with, its `.` and `..` parts aside. It doesn't in backticks, as prose names one,
        nor as a longer name (`my_drafts.py`, `sdlc.pyc`). A name with no suffix is a word, and names
        nothing."""
        name = PurePosixPath(path).name
        if "." not in name.strip("."):
            return False
        pattern = rf"(?<![\w./`-])(/?(?:[\w.-]+/)*){re.escape(name)}(?![\w-])"
        for m in re.finditer(pattern, text):
            before = text[m.start() - 1] if m.start() else ""
            named = "/".join(part for part in m.group().split("/") if part not in ("", ".", ".."))
            if (m.group(1) or before in "\"'") and f"/{path}".endswith(f"/{named}"):
                return True
        return False


    def loads(
        path: str, read: Callable[[str], str | None], paths: set[str], kind: Callable[[str], str]

### Call 11

Command:
    grep -n "def survey\|def cmd_retro\|def _last_rows\|def cmd_survey\|survey(" scripts/retro.py | head -20; grep -n '"retro"\|test_times\|def cmd_retro\|@command("retro\|@command("survey\|retro.survey\|LIST_KEYS\s*=\|^CONFIG_KEYS\|READ_ONLY\s*=\|ALLOW_RULES\s*=' scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    8717:def cmd_survey(
    8724:    """`survey()` of the main checkout as JSON. Writes nothing and runs no host command. Exit 1,
    8730:    out = survey(home, cfg, tests=tests, code=code, unit=unit, paths=paths)
    8735:def cmd_survey_report(root: Path) -> int:
    8817:def cmd_retro_commit(
    145:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
    272:CONFIG_KEYS: dict[str, dict[str, object]] = {
    390:    "retro": {
    402:        "test_times": [],
    515:COMMAND_LISTS = ("evidence", "indicators", "test_times")
    518:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    1107:    if cfg["retro"]["evidence"] and product is None:
    1157:        "retro": cfg["retro"],
    6343:RECORD_STEPS = {"retro": "/sdlc:retro", "setup": "/sdlc:setup", "register": "/sdlc:setup register"}
    12877:    "retro",
    13851:    threshold = cfg["retro"]["after_releases"]
    16340:READ_ONLY = (
    16345:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    16637:    evidence = cfg["retro"]["evidence"]
    18962:    a["retro_said"] = record_said(home, a["trunk"], "retro")

### Call 12

Command:
    sed -n 380,420p scripts/sdlc.py; sed -n 500,530p scripts/sdlc.py; sed -n 130,160p scripts/sdlc.py; sed -n 12860,12900p scripts/sdlc.py; sed -n 16330,16350p scripts/sdlc.py
Exit: 0
Output:
    # changes when it updates; a plugin can't ship permission rules of its own. Nothing that writes
    # is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
    # A state cache in the git common dir, in no checkout, is not a write here: `status` and
    # `preflight` keep the base's CI reading in `CI_CACHE`, and `status` each proposed change's in
    # `pr_reading.PR_CACHE`. One host command runs under them:
    # `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    # prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    # checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    # its paid `run` runs only in `run-cases`, which keeps asking.
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
        "tune", "groom",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    # The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    # it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    # grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    SETTINGS = ".claude/settings.json"  # as git prints it, on every platform

### Call 13

Command:
    sed -n 8153,8230p scripts/retro.py; sed -n 8560,8740p scripts/retro.py
Exit: 0
Output:
        unit: str | None = None,
        paths: list[str] | None = None,
    ) -> int:
        """`survey()` of the main checkout as JSON. Writes nothing and runs no host command. Exit 1,
        saying why, when the config won't parse, as `cmd_tune()` does (676 R7)."""
        home = sdlc.main_root(root)
        cfg, warnings, parsed = sdlc.load_config(home)
        if not parsed:
            return sdlc._refused(warnings[0])
        out = survey(home, cfg, tests=tests, code=code, unit=unit, paths=paths)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0


    def cmd_survey_report(root: Path) -> int:
        """A fresh path for a survey's report under `.sdlc/reports/`, which `_reports_dir()` makes
        ignoring itself, numbered past every report there today (676 R8). It writes no report: the
        skill writes it after the yes."""
        home = sdlc.main_root(root)
        reports = sdlc._reports_dir(home)

### Call 14

Command:
    grep -n "def closed_changes" scripts/sdlc.py && sed -n "$(grep -n 'def closed_changes' scripts/sdlc.py | cut -d: -f1),+80p" scripts/sdlc.py
Exit: 0
Output:
    def _walk(home: Path, span: str, read: bool) -> tuple[list[tuple], dict[str, str]]:
        """The base branch's first-parent line over `span`, oldest first: each commit's `%h`, `%p`,
        `%cs`, `%cI`, `%aI` and `%s`, its full id and its full parents as a list; and with `read`,
        every commit's body by its full id, stripped as `_git()` strips one. Without `read`, the one
        `log` the walk always ran, by line; with it, one `log -z`, each field and each commit ended
        by NUL, which no body can hold."""
        if not read:
            log = _git(home, "log", "--first-parent", "--reverse", f"--format={WALK_FORMAT}", span)
            rows = [(line.split("\x00") + [""] * 5)[:6] for line in (log or "").splitlines()]
            return [(*r, "", []) for r in rows], {}
        fmt = f"--format={WALK_FORMAT}%x00%H%x00%P%x00%B"
        log = _git(home, "log", "--first-parent", "--reverse", "-z", fmt, span) or ""
        fields = log.split("\x00")
        commits, bodies = [], {}
        for at in range(0, len(fields) - 8, 9):
            *shown, full, parents, body = fields[at : at + 9]
            commits.append((*shown, full, parents.split()))
            bodies[full] = body.strip()

### Call 15

Command:
    sed -n 2655,2670p scripts/retro.py; grep -n "gate.md" tests/test_retro.py | head -20; grep -n "^def _\|^def [a-z_]*(" tests/test_retro.py | head -60
Exit: 0
Stages: 0 0
Output:
    769:def test_a_closed_change_carries_its_fixes_line(tmp_path: Path) -> None:
    777:def test_counts_tiers_impacts_and_what_history_cannot_measure(tmp_path: Path) -> None:
    791:def test_releases_are_the_tags_since_the_last_retrospective(tmp_path: Path) -> None:
    800:def test_a_repo_with_nothing_still_answers(tmp_path: Path, capsys) -> None:
    810:def test_open_changes_and_seeds_are_counted(tmp_path: Path, tag: str) -> None:
    831:def test_prose_counts_each_of_the_plugins_skills(tmp_path: Path, monkeypatch) -> None:
    856:def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
    887:def _home(tmp_path: Path, monkeypatch) -> Path:
    894:def _encoded(path: Path) -> str:
    898:def test_only_this_repos_own_transcript_folders_are_read(tmp_path, monkeypatch) -> None:
    914:def _direction(root: Path) -> None:
    934:def test_retro_lists_the_entries_it_may_rerank(tmp_path: Path) -> None:
    964:def test_a_retro_only_reranks_and_appends_to_the_register(edit, problem) -> None:
    975:def test_retro_commit_refuses_a_register_entry_it_removed(tmp_path: Path, capsys) -> None:
    993:def _retro_from(root: Path, capsys, text: str) -> tuple[int, dict]:
    1002:def _ranked(tmp_path: Path, goals: bool = True) -> Path:
    1015:def test_retro_commit_makes_a_files_edits_in_its_own_commit(tmp_path: Path, capsys) -> None:
    1034:def test_retro_commit_records_a_rerank_alone(tmp_path: Path, capsys) -> None:
    1053:def test_retro_commit_refuses_an_edit_that_isnt_its_own(tmp_path: Path, capsys, edits, why) -> None:
    1066:def test_retro_commit_never_takes_a_hand_edit_beside_a_file(tmp_path: Path, capsys) -> None:

### Call 16

Command:
    sed -n 1,200p tests/test_retro.py; sed -n 6340,6400p tests/test_retro.py
Exit: 0
Output:
    def test_pipeline_gates_by_window(tmp_path: Path) -> None:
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
        }, closed="2026-10-07")  # fmt: skip
        gates = _pipeline(root)["gates"]

### Call 17

Command:
    sed -n 6300,6340p tests/test_retro.py; grep -n "def _factory\b\|def _factory(\|^READY\|def _retrospective" tests/test_retro.py; ls tests | head -80; grep -n "test_times\|TESTS_READING\|_keep_tests" tests/test_retro.py | head -30
Exit: 0
Stages: 0 0
Output:
    2514:    assert "`retro.test_times`" in runs
    2516:    for needed in ("`retro.test_times`", "JUnit XML", "`<testcase>`", "600", "5,000,000",
    2529:def test_nothing_but_retro_runs_test_times(tmp_path: Path, capsys, monkeypatch) -> None:
    2533:    _config(root, '[retro]\ntest_times = ["touch ran-times"]\n')
    2539:        assert not (root / "ran-times").exists(), f"{argv} ran test_times"
    3070:        'test_times = ["touch ran-times"]\n', "utf-8"
    7679:        'test_times = ["touch ran-times"]\n',
    8076:    return root / ".git" / sdlc.retro.TESTS_READING
    8092:def test_retro_keeps_a_reading_of_the_test_times_and_no_output(
    8105:        root, f'[retro]\ntest_times = ["cat {(tmp_path / "junit.xml").as_posix()}", "{leak}"]\n'
    8119:    _config(root, f'[retro]\ntest_times = ["{leak}", "echo not xml", "sleep 5", "cat {junit}"]\n')
    8178:    assert "|" not in unset and "retro.test_times" in unset
    8180:    _config(root, '[retro]\ntest_times = ["echo leaked-out; echo leaked-err >&2; exit 3"]\n')
    8202:def test_retro_commit_renders_the_kept_reading_and_never_reruns_test_times(
    8206:    `retro.test_times`, and commits the reading's figures in its Tests table."""
    8211:    _config(root, f'[retro]\ntest_times = ["touch {ran} && cat {report}"]\n')
    8220:    assert not Path(ran).exists(), "retro-commit ran retro.test_times"
    10099:    to be unmeasured, naming `retro.test_times`."""
    10109:    assert out["cost"]["tests"] != "rows" and "retro.test_times" in out["cost"]["tests"]
    10263:                  'test_times = ["touch ran-times"]\n')  # fmt: skip

### Call 18

Command:
    sed -n 4870,4890p tests/test_retro.py; sed -n 8060,8230p tests/test_retro.py; grep -n "def _config" tests/test_retro.py; sed -n "$(grep -n 'def _config' tests/test_retro.py | head -1| cut -d: -f1),+12p" tests/test_retro.py
Exit: 0
Output:
    def test_tests_is_not_a_template_read_and_an_override_without_it_renders() -> None:
        """674 R10: `{{tests}}` is optional, as `{{experience}}` is: an override without it renders,
        raising nothing and leaving no placeholder."""
        reads = sdlc.TEMPLATE_READS["retro.md"]
    1222:def _config_too(root: Path) -> None:
    2548:def _config(root: Path, text: str) -> None:
    def _config_too(root: Path) -> None:
        _direction(root)
        (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["x/"]\n', encoding="utf-8")


    def _nothing(root: Path) -> None:
        pass


    def _today_already(root: Path) -> None:
        _record(root, "2026-10-24")
        _direction(root)

### Call 19

Command:
    sed -n 6354,6376p scripts/retro.py; sed -n 4379,4400p scripts/retro.py; grep -n "tests\b\|_tests_text\|tests=" scripts/retro.py | sed -n 1,400p | grep -n "4[3-9][0-9][0-9]:\|48[0-9][0-9]" ; grep -n "tests" templates/retro.md; grep -n "def _junit" -A15 tests/test_retro.py
Exit: 0
Output:
    22:4867:    times are the reading `retro` kept for `today` (`_kept_tests()`), never `retro.test_times`
    23:4874:        tests=_kept_tests(home, cfg, today),
    13:> table, the experience's, the indicators' and the tests'.
    45:{{tests}}
    2301:def _junit(path: Path, seconds: list[float | None], skipped: int = 0) -> Path:
    2302-    """A JUnit XML report with a case per entry of `seconds` (None: no `time`), and `skipped`
    2303-    skipped ones, neutral ids."""
    2304-    rows = [
    2305-        f'<testcase classname="tests.test_drafts" name="test_{n}" file="tests/test_drafts.py"'
    2306-        + ("" if s is None else f' time="{s}"')
    2307-        + "/>"
    2308-        for n, s in enumerate(seconds)
    2309-    ]
    2310-    rows += [
    2311-        f'<testcase classname="tests.test_sync" name="test_skip_{n}" time="0.2">'
    2312-        "<skipped/></testcase>"
    2313-        for n in range(skipped)
    2314-    ]
    2315-    path.write_text(
    2316-        '<?xml version="1.0"?>\n<testsuites><testsuite name="t">\n'

### Call 20

Command:
    sed -n 4840,4882p scripts/retro.py; sed -n 7084,7220p scripts/retro.py; sed -n 7326,7440p scripts/retro.py
Exit: 0
Output:
            else {
                "closed": len(busiest["closed"]),
                "by_way": _by_way_medians(busiest["closed"]),
            },  # fmt: skip
            # What setup last recorded (`SETUP_RECORDED_NOTE`), never compared with this plugin's.
            "versions": {
                "setup_recorded": dict(sorted(Counter(h["version"] for h in hosts).items())),
            },
            "surface": _host_surface(hosts),
        }
        words = set().union(*vocab.values())
        figures, dropped_names = _scrub(figures, words)
        figures["read"]["dropped_names"] = dropped_names
        return figures


    def _hosts_text(hosts: dict | None) -> str:
        """`{{hosts}}` (R11): in the plugin's own repo, how many hosts were read of how many listed,
        the unreadable and the unlisted, the note, and the tables; outside it, one line."""
        if not hosts or hosts.get("why") == OWN_ONLY_WHY:

### Call 21

Command:
    grep -n "WRITES_WITH_NO_WAIT\|PURE\|run_records.py\|indicators.py\|pure" tests/test_modules.py | head -60; sed -n 192,210p scripts/retro.py; grep -n "indicators = \|_load_indicators()\|run_records = " scripts/retro.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
        this file, since it loads before `sdlc` is bound."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_indicators", Path(__file__).with_name("indicators.py")
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    indicators = _load_indicators()


    # Side files a host's session never reads: ship's branch for the skills' cases, which
    # `SHIP_BRANCHES` names only where a suite is (`_cases_report()`): this plugin's own repo, or a
    # host whose base branch sets `[cases]` (`sdlc.has_cases()`, 313 R18).
    OWN_REPO_BRANCHES = {"ship": ("cases.md",)}

    scripts/retro.py:192:def _load_indicators():
    scripts/retro.py:203:indicators = _load_indicators()
    scripts/sdlc.py:170:run_records = _load_run_records()

### Call 22

Command:
    sed -n 2490,2560p tests/test_modules.py; sed -n 3330,3460p tests/test_modules.py; grep -n "indicators\b" tests/test_modules.py | head -20
Exit: 0
Stages: 1 0
Output:
        )
        assert _unlisted(NO_WAIT, (), [source]) == ["made_up.py: MADE_UP_CACHE"]
        assert _unlisted(BEFORE_WAIT, ((source, "listed"),), [source]) == []
        assert _unlisted(BEFORE_WAIT, (), [source]) == ["made_up.py: listed"]


    def test_each_write_with_no_wait_says_so() -> None:
        """695 (was 245 R19, 251 R17, 558 R22, 674 R12 on AGENTS.md's list): each write made with no
        WAIT at all says so beside its constant, the ship marker's review rounds and a deep diff's
        blobs included, in the words AGENTS.md gives to search for."""
        missing = [
            f"{path.name}: {name}"
            for path, name in WRITES_WITH_NO_WAIT
            if NO_WAIT not in _said_of(path, name)
        ]
        assert not missing, f"no {NO_WAIT!r} in {missing}"
        rounds = _said_of(SDLC_PY, "SHIP_ROUNDS")
        assert "review rounds" in rounds and "hash-object -w" in rounds, rounds
        agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())
        assert NO_WAIT in agents, "AGENTS.md gives the words to search for"

### Call 23

Command:
    grep -n '@command(\s*$' -A3 scripts/sdlc.py | grep -A3 '"survey"'; grep -n 'def cli_survey' -B25 scripts/sdlc.py | head -40; grep -rn "HELP_ORDER" tests/*.py | head -5; sed -n 1,60p tests/test_feature_map.py
Exit: 0
Output:
        "scripts/closing.py",
        "scripts/land_change.py",
        "scripts/land_record.py",
    )
    COLUMN_RE = re.compile(r'\{ key: "[a-z-]+", label: "([^"]+)"')
    CHANGE_RE = re.compile(r"\b\d{3}-[a-z]")


    def _text(path: Path) -> str:
        return path.read_text(encoding="utf-8")


    def _entries() -> dict[str, str]:
        """Each entry's term and the rest of its line."""
        found = {}
        for line in _text(FEATURES).splitlines():
            m = ENTRY_RE.match(line)
            if m:
                assert m[1] not in found, f"{m[1]} has two entries"
                found[m[1]] = m[2]

### Call 24

Command:
    head -c 1500 .sdlc/work/811-query-change-records/runs/costs.jsonl; echo; grep -n "parse_costs" scripts/*.py plugins/factory/scripts/*.py; grep -n "^SCOPE_RE\|^REMOTE_RE\|^ATTEMPT_VERDICT_RE\|^TAIL_RE" -A3 scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/trial.py:466:    `rework` task for round 1, as `run_records.parse_costs()` totals them."""
    plugins/factory/scripts/trial.py:473:    return factory.run_records.parse_costs(b"\n".join(lines))["usd"]
    3659:ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
    3660-BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
    3661-# How long an attempt ran, which the board reads from a closed change's history for its estimates.
    3662-SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    --
    3666:TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
    3667-# A round check's attempt (321), a landing's run of `land_rest` (484 R10), or a bisected train
    3668-# prefix's run of `bisect_check` (564 R6), or, where a pull request's named checks are the gate
    3669-# (708), a landing's run of `pr_rest` and the red those checks gave (`pr`): the line after
    --
    3671:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
    3672-# Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`
    3673-# still says what part of the check ran; an attempt without this line ran here, a remote's 75
    3674-# fallback included.
    3675:REMOTE_RE = re.compile(r"^Remote: (round_remote|land_remote|bisect_remote)\s*$")
    3676-# An accept attempt's checks that ran out of time, `<name> (<n>s)` each, in one that failed for
    3677-# nothing else (529): the `Verdict: FAIL` above it stands, so a reader of verdicts alone still
    3678-# reads checks that haven't passed.

### Call 25

Command:
    sed -n 12015,12040p plugins/factory/scripts/factory.py; grep -rn "parse_costs" tests/*.py | head; grep -n "def report_rows" -A40 scripts/indicators.py | head -50
Exit: 0
Stages: 0 0
Output:
    747-
    748-# ---------------------------------------------------------------- what a change could remove (430)
    749-
    750-
    751-def _day(value: object) -> date | None:
    752-    """An ISO date's day, or None when it doesn't read as one."""
    753-    try:
    754-        return date.fromisoformat(str(value)[:10])
    755-    except ValueError:
    756-        return None
    757-
    758-
    759-def repeat_runs(
    760-    touched: list[tuple[str, str, list[str]]],
    761-    least: int,
    762-    days: int,
    763-    skip: Callable[[str], bool],
    764-) -> list[dict]:
    765-    """Each path some `least` or more changes touched with close dates `days` or fewer apart:
    766-    `{path, changes, days}`, the path's longest such run, its changes in close order and its span

### Call 26

Command:
    cat .sdlc/config.toml | sed -n 1,200p | grep -v "^#" | grep -v "^$" | head -80
Exit: 0
Stages: 0 0 0 0 0
Output:
    ]
    irreversible = ["defaults/", "templates/"]
    [release]
    version_files = [
      ".claude-plugin/plugin.json",
      "plugins/factory/.claude-plugin/plugin.json",
      "pyproject.toml",
    ]
    after_bump = "uv lock"
    [retro]
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
      "uv run --quiet --script .sdlc/suite-cost.py processes",
    ]
    test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]
    test_paths = ["tests/"]
    [register]
    backend = "issues"

### Call 27

Command:
    grep -n "def _ledger_dir\|def _refused\|def _own_repo\|def main_root" -A8 scripts/sdlc.py | head -50; python3 --version; grep -n "requires-python" pyproject.toml scripts/sdlc.py
Exit: 0
Output:
    6049-    return git_common_dir(root)
    6050-
    6051-
    6052-# A landed change's deploy until it is done (448, 488): `{<change>: {state, command, at,
    6053-# started?, exit?, line?, tail?, why?, person_command?}}` in the git common dir, state like the
    6054-# caches, never in a tree. `state` is `deploying`, `stopped` or `waiting`, facts alone: close
    6055-# writes `deploying` under `_main_lock()` with its `Close` commit, `started` just before it starts
    --
    9999:def _own_repo(main: Path) -> bool:
    10000-    """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
    10001-    manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
    10002-    loaded, so a host is never one."""
    10003-    try:
    10004-        manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    10005-    except (OSError, ValueError):
    10006-        return False
    10007-    return (
    Python 3.14.7
    pyproject.toml:7:requires-python = ">=3.11"
    scripts/sdlc.py:3:# requires-python = ">=3.11"

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_change_records.py'
    s=open(p).read()
    old=s[s.index('    sql = "with recursive'):s.index('    assert len(out["rows"]) == 200')]
    new='''    joined = "select a.id from gate_attempt a, gate_attempt b, gate_attempt c, gate_attempt d"
        assert conn.execute(f"select count(*) from ({joined})").fetchone()[0] > 201
        out = cr.run(conn, f"{joined} limit 201", cr.ROWS_SHOWN)
        total = 201
    '''
    s=s.replace(old,new)
    s=s.replace('    "select * from nowhere",\n','')
    open(p,'w').write(s)
    EOF
    grep -n "limit 201" -B3 -A4 tests/test_change_records.py
Exit: 0
Output:
    284-    conn = cr.open_read_only(_file(tmp_path))
    285-    joined = "select a.id from gate_attempt a, gate_attempt b, gate_attempt c, gate_attempt d"
    286-    assert conn.execute(f"select count(*) from ({joined})").fetchone()[0] > 201
    287:    out = cr.run(conn, f"{joined} limit 201", cr.ROWS_SHOWN)
    288-    total = 201
    289-    assert len(out["rows"]) == 200 and out["more"] == total - 200, (len(out["rows"]), out["more"])

### Call 29

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | tail -5
Exit: 0
Stages: 2 0
Output:
    E   AttributeError: module 'sdlc_retro' has no attribute 'change_records'
    =========================== short test summary info ============================
    ERROR tests/test_change_records.py - AttributeError: module 'sdlc_retro' has ...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.32s

### Call 30

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    old='''    rows: list[dict] = []
        last: dict[str, dict] = {}
        unknown = 0
        for line in data.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                row = None
            if not isinstance(row, dict) or not isinstance(row.get("session"), str):
                unknown += 1 if line.strip() else 0
                continue
            rows.append(row)
            if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
                last[row["session"]] = row
        usd, by_role, by_model = 0.0, {}, {}
    '''
    new='''    rows: list[dict] = []
        unknown = 0
        for line in data.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                row = None
            if not isinstance(row, dict) or not isinstance(row.get("session"), str):
                unknown += 1 if line.strip() else 0
                continue
            rows.append(row)
        last = session_lasts(rows)
        usd, by_role, by_model = 0.0, {}, {}
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''def cost(folder: Path) -> dict | None:'''
    new2='''def session_lasts(rows: list[dict]) -> dict[str, dict]:
        """`parse_costs()`'s `rows` by session, in order, each its last line reporting a total, else
        its first: the line whose `cost_usd` is the session's total."""
        last: dict[str, dict] = {}
        for row in rows:
            if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
                last[row["session"]] = row
        return last


    def cost(folder: Path) -> dict | None:'''
    s=s.replace(old2,new2,1)
    open(p,'w').write(s)

    p='scripts/retro.py'
    s=open(p).read()
    old='''indicators = _load_indicators()
    '''
    new='''indicators = _load_indicators()


    def _load_change_records():
        """`scripts/change_records.py`, the change records' tables (811), by path like `indicators.py`
        and pure like it: nothing is bound into it, and `run_records` is handed to each call."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_change_records", Path(__file__).with_name("change_records.py")
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    change_records = _load_change_records()
    '''
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed in 0.18s

### Call 31

Command:
    grep -n '_tests(home\|\["tests"\]\|_lean_out' scripts/retro.py scripts/sdlc.py | head -20; grep -n '"tests": _tests\|tests = _tests' scripts/retro.py
Exit: 0
Output:
    scripts/retro.py:3713:def _kept_tests(home: Path, cfg: dict, day: date) -> dict:
    scripts/retro.py:3742:    figures = [("Cases", kept["tests"]), ("Seconds", kept["seconds"])]
    scripts/retro.py:4863:        "experience_last": last["experience"], "tests_last": last["tests"],
    scripts/retro.py:4888:        tests=_kept_tests(home, cfg, today),
    scripts/retro.py:6136:        "tests": _tests(home, cfg, lookback),
    scripts/retro.py:8134:def _lean_out(out: dict, metrics: bool) -> dict:
    scripts/retro.py:8158:    out = _lean_out(retro(home, quiet, today), metrics=False)
    scripts/retro.py:8188:    _keep_tests(home, counted["tests"]["times"], date.today())
    scripts/retro.py:8189:    out = _lean_out(counted, metrics)
    scripts/retro.py:8600:    if out["tests"]:
    scripts/retro.py:8601:        timed = out["cost"]["tests"] == SURVEY_ROWS
    scripts/retro.py:8603:        for c in out["tests"][:SURVEY_SHOWN]:
    scripts/retro.py:8612:        lines += _names_line([c["file"] for c in out["tests"]], "test files")
    scripts/retro.py:8642:    if out["tests"]:
    scripts/retro.py:8643:        files = out["tests"]
    scripts/retro.py:8692:    timed = _test_files(last["tests"])
    scripts/retro.py:8695:        out["cost"]["tests"] = SURVEY_ROWS
    scripts/retro.py:8699:        out["cost"]["tests"] = SURVEY_TESTS_NONE.format(where=where)
    4473:        "tests": _tests_text(tests, figures.get("tests_last")),
    6136:        "tests": _tests(home, cfg, lookback),

### Call 32

Command:
    sed -n 8134,8170p scripts/retro.py; sed -n 6028,6060p scripts/retro.py; sed -n 6120,6150p scripts/retro.py
Exit: 0
Output:
            "product": product,
            "prose": prose_metrics(home, cfg),
            "architecture": _architecture(home, cfg, since, changes, kind, lookback),
            "spend": f["spend"],
            "cost": f["cost"],
            "tests": _tests(home, cfg, lookback),
            "surface": f["surface"],
            "simplicity": {"workarounds": f["workarounds"], "subtraction": f["subtraction"]},
            "scorecard": f["scorecard"],
            "experience": {"last": f["experience_last"]},
            "hosts": f["hosts"],
            "harness": f["harness"],
            "register": f["register"],
            **f["value"],
        }


    def _origins(changes: list[dict]) -> dict:
        """The window's closed changes by where their findings came from, each list their names:
        `unknown` for every change with no valid `origin:` line, never folded into `self`."""

### Call 33

Command:
    grep -rn "test_times" --include=*.py --include=*.md --include=*.toml . 2>/dev/null | grep -v "^./tests/test_retro.py\|^./.sdlc/work\|^./scripts/retro.py" | cut -c1-200 | head -40
Exit: 0
Output:
    tests/test_retro.py:8180:    _config(root, '[retro]\ntest_times = ["echo leaked-out; echo leaked-err >&2; exit 3"]\n')
    tests/test_retro.py:8202:def test_retro_commit_renders_the_kept_reading_and_never_reruns_test_times(
    tests/test_retro.py:8206:    `retro.test_times`, and commits the reading's figures in its Tests table."""
    tests/test_retro.py:8211:    _config(root, f'[retro]\ntest_times = ["touch {ran} && cat {report}"]\n')
    tests/test_retro.py:8220:    assert not Path(ran).exists(), "retro-commit ran retro.test_times"
    tests/test_retro.py:10099:    to be unmeasured, naming `retro.test_times`."""
    tests/test_retro.py:10109:    assert out["cost"]["tests"] != "rows" and "retro.test_times" in out["cost"]["tests"]
    tests/test_retro.py:10263:                  'test_times = ["touch ran-times"]\n')  # fmt: skip
    tests/test_tune.py:439:    keys = ("indicators", "evidence", "test_times")
    tests/test_tune.py:522:    lists = {"retro": ("evidence", "indicators", "test_times")}
    tests/test_sdlc.py:2365:def test_test_times_must_be_a_list_of_commands(tmp_path: Path) -> None:
    tests/test_sdlc.py:2366:    """130 R1: `retro.test_times` is checked as `evidence` is: a string is a warning, never a
    tests/test_sdlc.py:2370:    config.write_text('[retro]\ntest_times = "cat junit.xml"\n', "utf-8")
    tests/test_sdlc.py:2372:    assert "retro.test_times must be a list of commands" in warnings
    tests/test_sdlc.py:2373:    assert cfg["retro"]["test_times"] == []
    tests/test_sdlc.py:2374:    config.write_text('[retro]\ntest_times = ["cat junit.xml"]\n', "utf-8")
    tests/test_sdlc.py:2376:    assert (cfg["retro"]["test_times"], warnings) == (["cat junit.xml"], [])
    tests/test_suite_cost.py:318:def test_times_gives_the_kept_report_while_the_record_is_fresh(tmp_path: Path) -> None:
    tests/test_skills.py:197:    "sdlc:survey": ["retro.test_times", "retro.indicators"],
    tests/test_skills.py:3354:    for word in ("`tests`", "`times`", "`drifted`", "`due`", "`slow`", "`retro.test_times`"):

### Call 34

Command:
    grep -n "test_times\|test_paths" docs/*.md README.md skills/*/SKILL.md defaults/* 2>/dev/null | cut -c1-220; sed -n 515,560p scripts/sdlc.py | grep -n "LIST_KEYS\|def " ; grep -n "in LIST_KEYS\|LIST_KEYS" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:146:`retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    docs/REFERENCE.md:1386:this version has no figure for. `retro.evidence`, `retro.indicators` and `retro.test_times` run only
    docs/REFERENCE.md:3141:`.txt` or sits under `docs/`; code otherwise. `retro.test_paths` and `retro.doc_paths` replace
    docs/REFERENCE.md:3173:from `retro.test_times`: commands each printing a JUnit XML report of the suite on stdout, the
    docs/REFERENCE.md:3205:a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
    docs/REFERENCE.md:3210:With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
    docs/REFERENCE.md:3574:counted with `retro.evidence`, `retro.indicators` and `retro.test_times` emptied, and no bundle
    docs/REFERENCE.md:3623:`retro.evidence` or `retro.test_times`, whose figures `## Tests` takes from the reading `retro`
    docs/REFERENCE.md:3660:`retro.evidence`, `retro.indicators` or `retro.test_times`, and never the suite. It writes
    docs/REFERENCE.md:3678:  `retro.test_times` or `retro.indicators`. With no unit named, or none with such rows, `code` is
    docs/RETRO-SCORECARD.md:224:- **Where:** `tests.times` (`retro.test_times`), `tests.drifted`, the cases' history.
    skills/retro/SKILL.md:177:  or the host's `retro.test_paths` and `retro.doc_paths`), and `size` gives each tier's medians
    skills/retro/SKILL.md:194:- `tests`: what Step 7's survey line reads. `times` comes from the host's `retro.test_times`
    skills/retro/SKILL.md:603:set retro.test_times to time them.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not
    skills/survey/SKILL.md:37:`retro.test_times` gives, or are the drifted tests; its `code` units by the `--unit` rows
    skills/survey/SKILL.md:109:- Running the suite or any host command: `retro.test_times` and `retro.indicators` run at the
    4:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    29:def backend_problem(cfg: dict) -> str | None:
    518:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    774:            elif key in LIST_KEYS:

### Call 35

Command:
    sed -n 760,800p scripts/sdlc.py; sed -n 3165,3215p docs/REFERENCE.md
Exit: 0
Output:
    tests and the code they pay for (*A survey of tests and structure*, below). The retrospective
    never edits or deletes a test; pruning is a later change, reviewed at ship. A test a newer one
    repeats, or one that passes for the wrong reason, is in `unmeasured`: it needs per-test coverage
    or mutation results no host records here.

    `sdlc.py retro`'s JSON run also keeps that reading in the git common dir
    (`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
    `seconds`, `files` and, for each command that failed, only its kind of failure (`exited N`,
    `timed out`, `could not start`, `truncated` or `not JUnit XML`), never its output, its stderr or
    a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
    renders that reading when it is the report's own day, as a table headed
    `| Test figure | Value | Last retrospective | Change |`: `Cases`, `Seconds`, then `Seconds: <file>`
    and `Share: <file>` for each of `files`, each against the last retrospective's report, which the
    next one reads back.
    With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
    sentence, a failure's naming each command's kind of failure alone, and never an old figure: run
    `sdlc.py retro` on the day of the report.

    A suite that runs near the 600-second limit is better read from a report it already left: name a
    command that prints a kept report (a by-hand run's, the gate's or CI's) rather than one that runs

### Call 36

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()

    # 1. _times returns its cases; _slowest shared.
    old='''    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        mid = statistics.median(c["seconds"] for c in timed) if timed else None
        ranked = sorted(timed, key=lambda c: (-c["seconds"], c["test"]))[: indicators.TOP]
        slowest = [
            {"test": c["test"], "file": c["file"], "seconds": round(c["seconds"], 3),
             "share": round(c["seconds"] / total, 3)}
            for c in ranked
        ]  # fmt: skip
        slow = ['''
    new='''    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        mid = statistics.median(c["seconds"] for c in timed) if timed else None
        slowest = _slowest(cases)
        slow = ['''
    assert old in s; s=s.replace(old,new)
    old='''        "files": indicators.junit_files(cases),
        }


    def _reader('''
    new='''        "files": indicators.junit_files(cases),
            "cases": [{k: c[k] for k in CASE_FIELDS} for c in cases],
        }


    def _slowest(cases: list[dict]) -> list[dict]:
        """The `indicators.TOP` slowest timed cases, each its id, file, seconds and share of every
        timed second, the most seconds first, then by id."""
        timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        ranked = sorted(timed, key=lambda c: (-c["seconds"], c["test"]))[: indicators.TOP]
        return [
            {"test": c["test"], "file": c["file"], "seconds": round(c["seconds"], 3),
             "share": round(c["seconds"] / total, 3)}
            for c in ranked
        ]  # fmt: skip


    def _reader('''
    assert old in s; s=s.replace(old,new)
    old='''    `indicators.junit_files()`, 674 R5). Each command's row says what it gave, never its
        output."""'''
    new='''    `indicators.junit_files()`, 674 R5), and its `cases`, each `CASE_FIELDS`, which the JSON run
        keeps (811 R7) and never prints. Each command's row says what it gave, never its output."""'''
    assert old in s; s=s.replace(old,new)

    # 2. _tests adds failures and carries the cases
    old='''    times = _times(home, cfg["retro"]["test_times"])
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {"times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted)}
    '''
    new='''    times = _times(home, cfg["retro"]["test_times"])
        cases = times.pop("cases", None)
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {
            "times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted),
            "failures": _failures(home, cfg, cases, times.get("slowest") or []), "cases": cases,
        }  # fmt: skip
    '''
    assert old in s; s=s.replace(old,new)
    old='''    holds it, None without one, as with no base branch; and whether a survey is `due`, when any
        test is slow or drifted, which the retro skill's end line reads (676 R14)."""'''
    new='''    holds it, None without one, as with no base branch; whether a survey is `due`, when any
        test is slow or drifted, which the retro skill's end line reads (676 R14); `failures`, the
        recorded gates the slowest tests and the guards failed in (`_failures()`, 811 R10); and
        `cases`, the reading's test cases, which the JSON run keeps and `_lean_out()` never prints."""'''
    assert old in s; s=s.replace(old,new)

    # 3. _ran_on
    old='''def _underneath_side(changes: list[dict]) -> dict:
        """One window's `Sdlc-Runtime` values, each with the changes that ran on it, and how many
        changes recorded the line. A change closed before it gives its models from its `Sdlc-Role`
        `model=`, and counts as unrecorded for the rest."""
        found = {k: Counter() for k in UNDERNEATH}
        recorded = 0
        for c in changes:
            m = c.get("metrics") or {}
            ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
            recorded += ran is not None
            values = {k: {v for v in str((ran or {}).get(k) or "").split(",") if v} for k in UNDERNEATH}
            if not values["models"]:
                roles = m.get("roles") if isinstance(m.get("roles"), dict) else {}
                values["models"] = {
                    v for r in roles.values() if isinstance(r, dict)
                    for v in str(r.get("model") or "").split(",") if v
                }  # fmt: skip
            for k, vs in values.items():
                found[k].update(vs)
    '''
    new='''def _ran_on(c: dict) -> dict[str, set[str]]:
        """What a closed change ran on (811 R15): each of `UNDERNEATH`'s values its `Sdlc-Runtime`
        names, and for a change closed before that line, its models from its `Sdlc-Role` `model=`."""
        m = c.get("metrics") or {}
        ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
        values = {k: {v for v in str((ran or {}).get(k) or "").split(",") if v} for k in UNDERNEATH}
        if not values["models"]:
            roles = m.get("roles") if isinstance(m.get("roles"), dict) else {}
            values["models"] = {
                v for r in roles.values() if isinstance(r, dict)
                for v in str(r.get("model") or "").split(",") if v
            }  # fmt: skip
        return values


    def _underneath_side(changes: list[dict]) -> dict:
        """One window's `Sdlc-Runtime` values (`_ran_on()`), each with the changes that ran on it, and
        how many changes recorded the line. A change closed before it gives its models from its
        `Sdlc-Role` `model=`, and counts as unrecorded for the rest."""
        found = {k: Counter() for k in UNDERNEATH}
        recorded = 0
        for c in changes:
            m = c.get("metrics") or {}
            recorded += isinstance(m.get("runtime"), dict)
            for k, vs in _ran_on(c).items():
                found[k].update(vs)
    '''
    assert old in s; s=s.replace(old,new)

    # 4. cmd_retro keeps the cases; _lean_out drops them
    old='''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
    '''
    new='''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
        _keep_cases(home, counted["tests"]["cases"], date.today())
    '''
    assert old in s; s=s.replace(old,new)
    old='''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`."""
    '''
    new='''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`,
        and never the test cases the JSON run keeps (811 R7)."""
        out["tests"] = {k: v for k, v in out["tests"].items() if k != "cases"}
    '''
    assert old in s; s=s.replace(old,new)
    old='''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6).'''
    new='''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7).'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 50, in <module>
    AssertionError

### Call 37

Command:
    git diff --stat; sed -n 435,450p scripts/retro.py
Exit: 0
Output:
     scripts/retro.py       | 14 ++++++++++++++
     scripts/run_records.py | 14 +++++++++++---
     2 files changed, 25 insertions(+), 3 deletions(-)
    def _tests(home: Path, cfg: dict, lookback: tuple | None) -> dict:
        """What the retrospective's `tests` holds: the suite's run times (`_times()`); the tests whose
        code moved without them over `lookback` (`_lookback()`), each test read as the base branch
        holds it, None without one, as with no base branch; and whether a survey is `due`, when any
        test is slow or drifted, which the retro skill's end line reads (676 R14)."""
        times = _times(home, cfg["retro"]["test_times"])
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {"times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted)}


    def _product(
        home: Path,

### Call 38

Command:
    sed -n 371,378p scripts/retro.py | cat -A | cut -c1-110
Exit: 0
Stages: 0 0 0
Output:
    def·_times(home:·Path,·commands:·list[str])·->·dict:␊
    ····"""The·suite's·run·times,·from·`retro.test_times`:·each·command's·JUnit·XML·report·through␊
    ····`_evidence()`·at·`TIMES_TIMEOUT`·and·`TIMES_LIMIT`,·read·by·`indicators.junit_times()`,·every␊
    ····command's·cases·pooled.·`unset`·with·no·command,·`failed`·when·none·gave·a·case,·else·`ok`␊
    ····with·the·counts,·the·median·and·the·`TOP`·slowest,·`slow`·those·at·least·`SLOW_OVER`·times␊
    ····the·median·and·`SLOW_LEAST`·seconds,·and·`files`,·the·`TOP`·files·by·seconds␊
    ····(`indicators.junit_files()`,·674·R5).·Each·command's·row·says·what·it·gave,·never·its␊
    ····output."""␊

### Call 39

Command:
    mkdir -p /tmp/b811 && cat > /tmp/b811/wire.py <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        mid = statistics.median(c["seconds"] for c in timed) if timed else None
        ranked = sorted(timed, key=lambda c: (-c["seconds"], c["test"]))[: indicators.TOP]
        slowest = [
            {"test": c["test"], "file": c["file"], "seconds": round(c["seconds"], 3),
             "share": round(c["seconds"] / total, 3)}
            for c in ranked
        ]  # fmt: skip
        slow = [''','''    timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        mid = statistics.median(c["seconds"] for c in timed) if timed else None
        slowest = _slowest(cases)
        slow = [''')
    rep('''        "files": indicators.junit_files(cases),
        }


    def _reader(''','''        "files": indicators.junit_files(cases),
            "cases": [{k: c[k] for k in CASE_FIELDS} for c in cases],
        }


    def _slowest(cases: list[dict]) -> list[dict]:
        """The `indicators.TOP` slowest timed cases, each its id, file, seconds and share of every
        timed second, the most seconds first, then by id."""
        timed = [c for c in cases if not c["skipped"] and c["seconds"] is not None]
        total = sum(c["seconds"] for c in timed)
        ranked = sorted(timed, key=lambda c: (-c["seconds"], c["test"]))[: indicators.TOP]
        return [
            {"test": c["test"], "file": c["file"], "seconds": round(c["seconds"], 3),
             "share": round(c["seconds"] / total, 3)}
            for c in ranked
        ]  # fmt: skip


    def _reader(''')
    rep('''    (`indicators.junit_files()`, 674 R5). Each command's row says what it gave, never its
        output."""''','''    (`indicators.junit_files()`, 674 R5), and its `cases`, each `CASE_FIELDS`, which the JSON run
        keeps (811 R7) and never prints. Each command's row says what it gave, never its output."""''')
    rep('''    times = _times(home, cfg["retro"]["test_times"])
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {"times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted)}
    ''','''    times = _times(home, cfg["retro"]["test_times"])
        cases = times.pop("cases", None)
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {
            "times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted),
            "failures": _failures(home, cfg, cases, times.get("slowest") or []), "cases": cases,
        }  # fmt: skip
    ''')
    rep('''    holds it, None without one, as with no base branch; and whether a survey is `due`, when any
        test is slow or drifted, which the retro skill's end line reads (676 R14)."""''','''    holds it, None without one, as with no base branch; whether a survey is `due`, when any
        test is slow or drifted, which the retro skill's end line reads (676 R14); `failures`, the
        recorded gates the slowest tests and the guards failed in (`_failures()`, 811 R10); and
        `cases`, the reading's test cases, which the JSON run keeps and `_lean_out()` never prints."""''')
    rep('''def _underneath_side(changes: list[dict]) -> dict:
        """One window's `Sdlc-Runtime` values, each with the changes that ran on it, and how many
        changes recorded the line. A change closed before it gives its models from its `Sdlc-Role`
        `model=`, and counts as unrecorded for the rest."""
        found = {k: Counter() for k in UNDERNEATH}
        recorded = 0
        for c in changes:
            m = c.get("metrics") or {}
            ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
            recorded += ran is not None
            values = {k: {v for v in str((ran or {}).get(k) or "").split(",") if v} for k in UNDERNEATH}
            if not values["models"]:
                roles = m.get("roles") if isinstance(m.get("roles"), dict) else {}
                values["models"] = {
                    v for r in roles.values() if isinstance(r, dict)
                    for v in str(r.get("model") or "").split(",") if v
                }  # fmt: skip
            for k, vs in values.items():
                found[k].update(vs)
    ''','''def _ran_on(c: dict) -> dict[str, set[str]]:
        """What a closed change ran on (811 R15): each of `UNDERNEATH`'s values its `Sdlc-Runtime`
        names, and for a change closed before that line, its models from its `Sdlc-Role` `model=`."""
        m = c.get("metrics") or {}
        ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
        values = {k: {v for v in str((ran or {}).get(k) or "").split(",") if v} for k in UNDERNEATH}
        if not values["models"]:
            roles = m.get("roles") if isinstance(m.get("roles"), dict) else {}
            values["models"] = {
                v for r in roles.values() if isinstance(r, dict)
                for v in str(r.get("model") or "").split(",") if v
            }  # fmt: skip
        return values


    def _underneath_side(changes: list[dict]) -> dict:
        """One window's `Sdlc-Runtime` values (`_ran_on()`), each with the changes that ran on it, and
        how many changes recorded the line. A change closed before it gives its models from its
        `Sdlc-Role` `model=`, and counts as unrecorded for the rest."""
        found = {k: Counter() for k in UNDERNEATH}
        recorded = 0
        for c in changes:
            m = c.get("metrics") or {}
            recorded += isinstance(m.get("runtime"), dict)
            for k, vs in _ran_on(c).items():
                found[k].update(vs)
    ''')
    rep('''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
    ''','''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
        _keep_cases(home, counted["tests"]["cases"], date.today())
    ''')
    rep('''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`."""
    ''','''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`,
        and never the test cases the JSON run keeps (811 R7)."""
        out["tests"] = {k: v for k, v in out["tests"].items() if k != "cases"}
    ''')
    rep('''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6).''','''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7).''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/wire.py && git diff --stat
Exit: 0
Output:
     scripts/retro.py       | 91 +++++++++++++++++++++++++++++++++++---------------
     scripts/run_records.py | 14 ++++++--
     2 files changed, 76 insertions(+), 29 deletions(-)

### Call 40

Command:
    cat > /tmp/b811/block.py <<'PYEOF'
    p='scripts/retro.py'
    s=open(p).read()
    anchor = "\n\n# ---------------------------------------------------------------- the scorecard's sections (184)\n"
    assert anchor in s
    block = r'''


    # ---------------------------------------------------------------- the change records (811)

    # The fields of a test case `retro.test_times` gave that `TEST_CASES` keeps: its id
    # (`classname::name`), its file, its seconds and whether it was skipped.
    CASE_FIELDS = ("test", "file", "seconds", "skipped")
    # The test cases `sdlc.py retro`'s JSON run last read, with its day, for the change records'
    # `failed_test` and the failure figures (811 R7): in the git common dir, never in a tree, a file
    # apart from `TESTS_READING`, which holds aggregates alone; a write with no WAIT, state like the
    # main lock. A `failed` or `unset` reading leaves it as it was.
    TEST_CASES = "sdlc-retro-cases.json"
    CASES_VERSION = 1
    # The change records as one SQLite file, rebuilt whole from history by each `sdlc.py records` and
    # put in place by `os.replace`, so a run that fails leaves the old one whole (811 R1). In the git
    # common dir, never committed: a write with no WAIT, state like the main lock. Deleting it loses
    # nothing.
    RECORDS_FILE = "sdlc-records.sqlite"
    # The fixed words of a gate record a host's rows may hold beside `_vocabulary()`'s others (811 R8):
    # its kinds, verdicts, scopes, remotes and a `factory.py check`'s source.
    GATE_WORDS = (
        "round", "land", "patch", "build", "hand", "PASS", "FAIL", "full", "land_rest", "bisect",
        "pr_rest", "pr", "round_remote", "land_remote", "bisect_remote", "check",
    )  # fmt: skip
    FAILURES_NOTE = (
        "These are minimums: a failure fixed before a gate, or found outside one, leaves no record, a "
        "gate keeps only the last lines of its output, and a test another test's output names is "
        "counted too. A test with no recorded failure may still be catching mistakes."
    )
    # The failures table's header line: never `TESTS_HEAD`, so `_last_rows()` reads the times alone.
    FAILURES_HEAD = ("Test", "Guard", "Recorded gates failed", "Last failed", "Claude Code", "Models")
    FAILURES_UNSET = "Nothing recorded: no retro.test_times names the tests."
    FAILURES_UNKEPT = (
        "Nothing recorded: no test names were kept on {day}, which `sdlc.py retro` keeps when it runs "
        "that day."
    )
    FAILURES_NO_GATES = "Nothing recorded: history holds no gate attempt."
    FAILURES_COVERAGE = (
        "Over {attempts} recorded gate attempts, {failed} failed and {named} of those named a test."
    )


    def _cases_path(home: Path, name: str) -> Path | None:
        where = sdlc._ledger_dir(home)
        return where / name if where else None


    def _keep_cases(home: Path, cases: list[dict] | None, day: date) -> None:
        """Keep `_times()`'s cases as `TEST_CASES` for `day` (811 R7). Nothing without cases, so a
        `failed` or `unset` reading leaves the kept file as it was; a write that fails leaves the old
        one and raises nothing."""
        path = _cases_path(home, TEST_CASES)
        if path is None or not cases:
            return
        kept = {"version": CASES_VERSION, "day": day.isoformat(),
                "cases": [{k: c.get(k) for k in CASE_FIELDS} for c in cases]}  # fmt: skip
        tmp = path.with_name(f"{TEST_CASES}.{os.getpid()}.tmp")
        try:
            tmp.write_text(json.dumps(kept) + "\n", encoding="utf-8", newline="\n")
            os.replace(tmp, path)
        except OSError:
            tmp.unlink(missing_ok=True)


    def _kept_cases(home: Path) -> tuple[str | None, list[dict] | None]:
        """The kept cases' day and cases, `(None, None)` with none or one that doesn't read whole."""
        path = _cases_path(home, TEST_CASES)
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path else None
        except (OSError, ValueError):
            data = None
        if not isinstance(data, dict) or data.get("version") != CASES_VERSION:
            return None, None
        cases = data.get("cases")
        whole = isinstance(cases, list) and all(
            isinstance(c, dict) and isinstance(c.get("test"), str)
            and isinstance(c.get("file"), str | None) for c in cases
        )  # fmt: skip
        return (str(data.get("day")), cases) if whole else (None, None)


    def _change_row(rec: dict) -> dict:
        """A closed change's `change` row (811 R2), what it ran on by `_ran_on()`."""
        ran = _ran_on(rec)
        return {
            "name": rec["name"], "host": None, "sha": rec.get("sha"), "close_sha": rec.get("close_sha"),
            "close_at": rec.get("close_at"), "tier": str(rec.get("tier")), "way": _way(rec),
            **{k: ",".join(sorted(ran[k])) or None for k in UNDERNEATH},
            "rec": rec,
        }  # fmt: skip


    def _record_changes(home: Path, cfg: dict) -> list[dict]:
        """Every change closed on the base branch, oldest first, as `change` rows."""
        return [_change_row(r) for r in sdlc.closed_changes(home, None, cfg["git"]["base"])]


    def _host_rows(home: Path) -> list[dict]:
        """The other repos' rows (811 R8), in the plugin's own repo with a host list alone, else
        none: each read host's closed changes as `change` rows labelled `host-<k>`, `k` by the list's
        order, each change `host-<k>:<n>`, with its gate attempts' numbers. Each is reduced by
        `_host_safe()`, and every string left outside `_vocabulary()` and `GATE_WORDS` is dropped
        (`_scrub()`) before the labels go on. No session, line or test row."""
        if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = set().union(*vocab.values())
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state != "read":
                continue
            for n, rec in enumerate(got["closed"], 1):
                safe = _host_safe(rec, vocab)
                row = {"tier": safe["tier"], "way": (safe["metrics"] or {}).get("mode") or "unknown"}
                attempts = []
                show, listing = _records_at(got["checkout"], rec)
                for record in change_records.gate_records(show, listing, sdlc.run_records):
                    for i, a in enumerate(record["attempts"], 1):
                        code = str(a["exit"] or "")
                        attempts.append({
                            "kind": record["kind"], "n": record["n"], "attempt": i,
                            "verdict": a["verdict"], "exit": int(code) if code.isdigit() else None,
                            "seconds": a["seconds"], "waited": a["waited"], "scope": a["scope"],
                            "remote": a["remote"], "source": a["source"],
                        })  # fmt: skip
                (row, attempts), _ = _scrub([row, attempts], words)
                label = f"host-{k}"
                out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                            "attempts": attempts})  # fmt: skip
        return out


    def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
        """The change records built into `conn`, an in-memory one unless given (811 R2), over every
        closed change and `cases` as the names."""
        conn = conn if conn is not None else sqlite3.connect(":memory:")
        records_of = functools.partial(_records_at, home)
        change_records.build(
            conn, _record_changes(home, cfg), records_of, cases, list(hosts), sdlc.run_records
        )
        return conn


    def _guards(entry: str, test: str) -> bool:
        """Whether a `retro.guards` entry names the case `test` (811 R9): the id itself, or its start
        with `::` or `[` right after."""
        return test == entry or test.startswith(f"{entry}::") or test.startswith(f"{entry}[")


    def _failures(home: Path, cfg: dict, cases: list[dict] | None, slowest: list[dict]) -> dict:
        """`tests.failures` (811 R10): for each of `slowest` and each `retro.guards` entry, the
        recorded gate attempts naming it (`failed`) and the `last` (`change_records.failures()`), a
        guard no case in `cases` names a row `unmatched`; `coverage`; `FAILURES_NOTE`; and `state`:
        `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Built in
        memory; never a list of the tests that never failed."""
        out = {"state": "unset", "rows": [], "coverage": None, "note": FAILURES_NOTE}
        if not cfg["retro"]["test_times"]:
            return out
        guards = cfg["retro"]["guards"]
        known = [c["test"] for c in cases or []]
        wanted = [(r["test"], r["file"], any(_guards(g, r["test"]) for g in guards), [r["test"]])
                  for r in slowest]  # fmt: skip
        for g in guards:
            named = [t for t in known if _guards(g, t)]
            files = {c.get("file") for c in cases or [] if c["test"] in named}
            wanted.append((g, files.pop() if len(files) == 1 else None, True, named))
        conn = _records_conn(home, cfg, cases)
        try:
            found = change_records.failures(conn, [ids for *_, ids in wanted])
        finally:
            conn.close()
        for (test, file, guard, ids), row in zip(wanted, found["rows"], strict=True):
            said = {"test": test, "file": file, "guard": guard, **row}
            if not ids:
                said |= {"state": "unmatched", "failed": None, "last": None}
            out["rows"].append(said)
        out["coverage"] = found["coverage"]
        out["state"] = "ok" if found["coverage"]["attempts"] else "none"
        return out


    def _report_failures(home: Path, cfg: dict, day: date) -> dict:
        """What `## Tests`' failures table renders for a report on `day` (811 R12): `unset` without
        `retro.test_times`; `unkept` with no cases kept that day; else `_failures()` over the kept
        cases and the slowest of them, rebuilt in memory. It runs no host command."""
        if not cfg["retro"]["test_times"]:
            return {"state": "unset"}
        kept_day, cases = _kept_cases(home)
        if cases is None or kept_day != day.isoformat():
            return {"state": "unkept", "day": day.isoformat()}
        return _failures(home, cfg, cases, _slowest(cases))


    def _failures_text(view: dict | None) -> str:
        """The failures table after the times (811 R12): under `FAILURES_HEAD`, each row's count of
        recorded gates and its last, then the coverage and `FAILURES_NOTE`; else one "Nothing
        recorded" sentence. None renders nothing."""
        if view is None:
            return ""
        state = view["state"]
        if state == "unset":
            return FAILURES_UNSET
        if state == "unkept":
            return FAILURES_UNKEPT.format(day=view["day"])
        if state == "none":
            return FAILURES_NO_GATES
        rows = []
        for r in view["rows"]:
            last = r["last"]
            failed = "no case matched" if r.get("state") == "unmatched" else r["failed"]
            rows.append([
                indicators.cell(r["test"]), "yes" if r["guard"] else "",
                indicators.cell(str(failed)),
                "—" if last is None else indicators.cell(f"{last['closed']}, {last['change']}"),
                "—" if last is None else indicators.cell(", ".join(last["claude"]) or "—"),
                "—" if last is None else indicators.cell(", ".join(last["models"]) or "—"),
            ])  # fmt: skip
        table = _table(list(FAILURES_HEAD), rows) if rows else ""
        said = FAILURES_COVERAGE.format(**view["coverage"])
        return "\n\n".join(p for p in (table, said, FAILURES_NOTE) if p)


    def cmd_records(root: Path, query: str | None, schema: bool = False) -> int:
        """`sdlc.py records` (811 R1, R4, R5): with `schema`, each table's `CREATE`; else rebuild
        `RECORDS_FILE` in the git common dir from history, into a temporary name put in place by
        `os.replace`, then run `query` on it read-only and print the file's path, each table's rows,
        the day of the kept test names (null with none) and the query's `columns`, `rows` (at most
        `change_records.ROWS_SHOWN`) and `more`. A query SQLite or the guard refuses is exit 1 with
        why, the file unchanged. Writes nothing in a checkout."""
        if schema:
            print(change_records.schema(), end="")
            return 0
        home = sdlc.main_root(root)
        cfg, warnings, parsed = sdlc.load_config(home)
        if not parsed:
            return sdlc._refused(warnings[0])
        if not query:
            return sdlc._refused("records: name a query, or --schema for the tables")
        where = sdlc._ledger_dir(home)
        if where is None:
            return sdlc._refused("records: not a git repository")
        day, cases = _kept_cases(home)
        path = where / RECORDS_FILE
        tmp = where / f"{RECORDS_FILE}.{os.getpid()}.tmp"
        try:
            tmp.unlink(missing_ok=True)
            conn = sqlite3.connect(tmp)
            try:
                _records_conn(home, cfg, cases, conn, _host_rows(home))
                conn.commit()
            finally:
                conn.close()
            os.replace(tmp, path)
        except (OSError, sqlite3.Error) as e:
            tmp.unlink(missing_ok=True)
            return sdlc._refused(f"records: the file could not be built, and the old one stays: {e}")
        conn = change_records.open_read_only(path)
        try:
            held = change_records.counts(conn)
            out = change_records.run(conn, query, change_records.ROWS_SHOWN)
        finally:
            conn.close()
        if "error" in out:
            return sdlc._refused(f"records: the query was refused: {out['error']}")
        said = {"path": path.as_posix(), "tables": held, "names": day if cases else None, **out}
        print(json.dumps(said, indent=2, ensure_ascii=False, default=str))
        return 0'''
    s = s.replace(anchor, block + anchor, 1)
    s = s.replace("import re\nimport statistics\n", "import re\nimport sqlite3\nimport statistics\n", 1)
    open(p,'w').write(s)
    PYEOF
    python3 /tmp/b811/block.py && grep -n "^import sqlite3" scripts/retro.py
Exit: 0
Output:
    43:import sqlite3

### Call 41

Command:
    cat > /tmp/b811/wire2.py <<'EOF'
    import re
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''    names["reached"] = set(sdlc.REACHED)
    ''','''    names["reached"] = set(sdlc.REACHED)
        names["gate"] = set(GATE_WORDS)
    ''')
    rep('''    """The fixed words a host figure may hold (R7), by kind: the plugin's own names, from the code
        as it is now, and the words this section uses."""''','''    """The fixed words a host figure may hold (R7), by kind: the plugin's own names, from the code
        as it is now, the words this section uses, and a gate record's (`GATE_WORDS`, 811 R8)."""''')
    # render_report gains failures
    rep('''    experience: str | None = None,
        tests: dict | None = None,
    ) -> str:''','''    experience: str | None = None,
        tests: dict | None = None,
        failures: dict | None = None,
    ) -> str:''')
    rep('''    rendered into `{{tests}}` against `figures["tests_last"]` (`_tests_text()`, 674 R7).''','''    rendered into `{{tests}}` against `figures["tests_last"]` (`_tests_text()`, 674 R7), and
        `failures`, `_report_failures()`'s, after it (`_failures_text()`, 811 R12), nothing with none.''')
    rep('''        "tests": _tests_text(tests, figures.get("tests_last")),''','''        "tests": "\\n\\n".join(
                p for p in (_tests_text(tests, figures.get("tests_last")), _failures_text(failures)) if p
            ),''')
    rep('''        tests=_kept_tests(home, cfg, today),
        )  # fmt: skip''','''        tests=_kept_tests(home, cfg, today), failures=_report_failures(home, cfg, today),
        )  # fmt: skip''')
    rep('''    times are the reading `retro` kept for `today` (`_kept_tests()`), never `retro.test_times`
        run again (674 R9).''','''    times are the reading `retro` kept for `today` (`_kept_tests()`), never `retro.test_times`
        run again (674 R9), and the failures are rebuilt from the cases it kept for `today`
        (`_report_failures()`, 811 R12).''')
    open(p,'w').write(s)

    p='scripts/sdlc.py'
    s=open(p).read()
    rep('''        "test_times": [],
            # The paths that are tests''','''        "test_times": [],
            # Guard tests: the tests the repo keeps to catch a known mistake, each a test case's id as
            # `retro.test_times` gives it (`classname::name`), or the start of ids, followed there by
            # `::` or `[`. `retro`'s Tests show when each last failed in a recorded gate.
            "guards": [],
            # The paths that are tests''')
    rep('''KIND_LISTS = ("test_paths", "doc_paths")
    LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)''','''KIND_LISTS = ("test_paths", "doc_paths")
    LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS, "guards")''')
    rep('''    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
        "survey", "survey-report", "board",''','''    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
        "survey", "survey-report", "records", "board",''')
    rep('''@command(
        "survey-report",''','''@command(
        "records",
        "rebuild the change records' SQLite file in the git common dir from history and run one "
        "read-only query on it, as JSON; writes nothing in a checkout",
        arg("query", nargs="?", help="one SQL statement that only reads"),
        arg("--schema", action="store_true", help="each table's CREATE statement, building nothing"),
    )
    def cli_records(root: Path, home: Path, args) -> int:
        return retro.cmd_records(root, args.query, args.schema)


    @command(
        "survey-report",''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/wire2.py && uv run --quiet --script scripts/sdlc.py records --schema && uv run --quiet --script scripts/sdlc.py config | python3 -c "import json,sys; print(json.load(sys.stdin)['retro'])"
Exit: 0
Stages: 0 0
Output:
    CREATE TABLE change (name TEXT, host TEXT, sha TEXT, close_sha TEXT, close_at TEXT, tier TEXT, way TEXT, claude TEXT, models TEXT, plugin TEXT);
    CREATE TABLE session (change TEXT, session TEXT, role TEXT, model TEXT, round INTEGER, usd REAL, ms INTEGER, ended TEXT);
    CREATE TABLE gate_attempt (id INTEGER PRIMARY KEY, change TEXT, record TEXT, kind TEXT, n INTEGER, attempt INTEGER, verdict TEXT, exit TEXT, seconds REAL, waited REAL, scope TEXT, remote TEXT, source TEXT);
    CREATE TABLE failed_line (attempt INTEGER, n INTEGER, text TEXT);
    CREATE TABLE failed_test (attempt INTEGER, test TEXT, file TEXT);
    {'after_releases': 2, 'evidence': ['uv run --quiet --script .sdlc/evidence.py'], 'indicators': ['uv run --quiet --script .sdlc/function-heat.py', 'uv run --quiet --script .sdlc/comment-health.py', 'uv run --quiet --script .sdlc/suite-cost.p

### Call 42

Command:
    time (uv run --quiet --script scripts/sdlc.py records "select count(*) from gate_attempt where verdict = 'FAIL'" | head -30)
Exit: 0
Output:
    Traceback (most recent call last):
      File "<path-to-clone>/.claude/worktrees/811-query-change-records/scripts/sdlc.py", line 19045, in <module>
        raise SystemExit(main())
                         ^^^^^^
      File "<path-to-clone>/.claude/worktrees/811-query-change-records/scripts/sdlc.py", line 19039, in main
        return run(root, home, args)
               ^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/811-query-change-records/scripts/sdlc.py", line 12927, in cli_records
        return retro.cmd_records(root, args.query, args.schema)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/811-query-change-records/scripts/retro.py", line 4034, in cmd_records
        _records_conn(home, cfg, cases, conn, _host_rows(home))
                                              ^^^^^^^^^^^^^^^^
    TypeError: _host_rows() missing 1 required positional argument: 'cfg'
    ( uv run --quiet --script scripts/sdlc.py records  | head -30; )  0.13s user 0.03s system 97% cpu 0.159 total

### Call 43

Command:
    grep -n "def _host_rows\|_host_rows(" scripts/retro.py scripts/sdlc.py | head; python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    s=s.replace("def _host_rows(home: Path) -> list[dict]:","def _records_hosts(home: Path) -> list[dict]:",1)
    s=s.replace("_records_conn(home, cfg, cases, conn, _host_rows(home))","_records_conn(home, cfg, cases, conn, _records_hosts(home))",1)
    open(p,'w').write(s)
    EOF
    grep -n "def _host_rows\|_records_hosts" scripts/retro.py
Exit: 0
Output:
    scripts/retro.py:3880:def _host_rows(home: Path) -> list[dict]:
    scripts/retro.py:4034:            _records_conn(home, cfg, cases, conn, _host_rows(home))
    scripts/retro.py:8555:def _host_rows(home: Path, cfg: dict) -> dict[str, list[dict]]:
    scripts/retro.py:8664:        **_host_rows(home, cfg),
    3880:def _records_hosts(home: Path) -> list[dict]:
    4034:            _records_conn(home, cfg, cases, conn, _records_hosts(home))
    8555:def _host_rows(home: Path, cfg: dict) -> dict[str, list[dict]]:

### Call 44

Command:
    time (uv run --quiet --script scripts/sdlc.py records "select count(*) from gate_attempt where verdict = 'FAIL'" | head -30)
Exit: 0
Output:
      "path": "<path-to-clone>/.git/sdlc-records.sqlite",
      "tables": {
        "change": 1264,
        "session": 6576,
        "gate_attempt": 2835,
        "failed_line": 10503,
        "failed_test": 0
      },
      "names": null,
      "columns": [
        "count(*)"
      ],
      "rows": [
        [
          227
        ]
      ],
      "more": 0
    }
    ( uv run --quiet --script scripts/sdlc.py records  | head -30; )  13.23s user 19.19s system 92% cpu 35.050 total

### Call 45

Command:
    cat > /tmp/b811/prof.py <<'EOF'
    import importlib.util, time, sys, sqlite3
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    r = m.retro; home = m.main_root(Path.cwd()); cfg = m.load_config(home)[0]
    t=time.time(); ch = r._record_changes(home, cfg); print("closed", len(ch), round(time.time()-t,2))
    t=time.time(); conn=sqlite3.connect(":memory:"); m.retro.change_records.build(conn, ch, lambda rec: r._records_at(home, rec), None, [], m.run_records); print("build own", round(time.time()-t,2))
    t=time.time(); h = r._records_hosts(home); print("hosts", len(h), round(time.time()-t,2))
    EOF
    uv run --group dev python /tmp/b811/prof.py
Exit: 0
Output:
    closed 695 0.29
    build own 23.12
    hosts 569 14.35

### Call 46

Command:
    grep -n "def _blobs" -A40 scripts/sdlc.py
Exit: 0
Output:
    9526-    changed` for a side that isn't text."""
    9527-    parts = []
    9528-    for p in paths:
    9529-        old = b""
    9530-        if blobs.get(p):
    9531-            with suppress(subprocess.CalledProcessError, FileNotFoundError):
    9532-                old = subprocess.run(
    9533-                    ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
    9534-                    capture_output=True, check=True, env=git_env(),
    9535-                ).stdout  # fmt: skip
    9536-        file = checkout / p
    9537-        new = file.read_bytes() if file.is_file() else b""
    9538-        texts = _texts(old, new)
    9539-        if texts is None:
    9540-            parts.append(f"Binary {p} changed\n")
    9541-            continue
    9542-        lines = difflib.unified_diff(
    9543-            texts[0].splitlines(keepends=True), texts[1].splitlines(keepends=True),
    9544-            f"a/{p}" if blobs.get(p) else "/dev/null", f"b/{p}" if file.is_file() else "/dev/null",
    9545-        )  # fmt: skip

### Call 47

Command:
    cat > /tmp/b811/eq.py <<'EOF'
    import importlib.util, subprocess, random
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    home = m.main_root(Path.cwd()); cfg = m.load_config(home)[0]
    recs = m.closed_changes(home, None, cfg["git"]["base"])
    full = {r["close_sha"]: r for r in recs}
    shas = [m._git(home, "rev-parse", r["close_sha"]) for r in recs]
    out = subprocess.run(["git","-C",str(home),"diff-tree","--stdin","-r","--name-only","--no-renames","--diff-filter=D"], input="".join(s+"\n" for s in shas), capture_output=True, text=True).stdout
    by = {}; cur=None
    for line in out.splitlines():
        if len(line)==40 and all(c in "0123456789abcdef" for c in line): cur=line; by[cur]=[]
        elif cur: by[cur].append(line)
    bad=0
    for r, s in random.sample(list(zip(recs, shas)), 80):
        folder=f"{m.work_rel(home)}/{r['name']}"
        a = sorted(p for p in by.get(s,[]) if p.startswith(folder+"/build/"))
        b = sorted((m._git(home,"ls-tree","-r","--name-only",r["sha"],folder+"/build") or "").splitlines())
        if a!=b: bad+=1; print(r["name"], len(a), len(b))
    print("bad", bad)
    EOF
    uv run --group dev python /tmp/b811/eq.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bad 0

### Call 48

Command:
    grep -n "def git_memo\b\|def git_memo(" -A25 scripts/sdlc.py | head -40; grep -n "git_memo()" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    1246-    _GIT_MEMO = {}
    1247-    try:
    1248-        yield
    1249-    finally:
    1250-        _GIT_MEMO = None
    1251-
    1252-
    1253-@contextmanager
    1254-def git_memo_off():
    1255-    """No memo for the `with` block, whatever is open outside it (429 R12): a host's command runs
    1256-    under it, since it may move a ref the memo can't see. The outer memo is put back emptied on
    1257-    the way out, an exception included. `factory.py`'s `git_memo_off()`."""
    1258-    global _GIT_MEMO
    1259-    outer, _GIT_MEMO = _GIT_MEMO, None
    1260-    try:
    1261-        yield
    1262-    finally:
    554:# outermost `_memoised` call and emptied when it ends, as `sdlc.git_memo()` is, so a retrospective
    5064:    """`fn` run under `sdlc.git_memo()` (429 R11), so one call reads each record once: worn by
    5075:            with sdlc.git_memo():

### Call 49

Command:
    grep -n "def _git_input" -A12 scripts/sdlc.py | head -16; cd /tmp && git -C <path-to-clone> log --first-parent --no-renames --diff-filter=D --name-only -z --format=%x01%H -3 main -- .sdlc/work/ | tr '\0\001' '|#' | cut -c1-400
Exit: 0
Stages: 0 0 0
Output:
    9450:def _git_input(root: Path, text: str, *args: str) -> str | None:
    9451-    """stdout of a git command run in `root` with `text` on its stdin, or None when it fails."""
    9452-    try:
    9453-        out = subprocess.run(
    9454-            ["git", "-C", str(root), *args], input=text, capture_output=True,
    9455-            encoding="utf-8", check=True, env=git_env(),
    9456-        )  # fmt: skip
    9457-    except (subprocess.CalledProcessError, FileNotFoundError):
    9458-        return None
    9459-    return out.stdout
    9460-
    9461-
    9462-def _round_paths(root: Path, path: Path) -> list[str] | None:
    #66b679bc45cdbfc283f3aa8be1565b18e91a7bd4|
    .sdlc/work/807-register-copy-keeps-every-update/build/land-1.gate.md|.sdlc/work/807-register-copy-keeps-every-update/build/land-accept.md|.sdlc/work/807-register-copy-keeps-every-update/build/round-1.behaviour.evidence.md|.sdlc/work/807-reg
    .sdlc/work/797-own-fork-pull-request-waits-on-review/build/land-1.gate.md|.sdlc/work/797-own-fork-pull-request-waits-on-review/build/round-1.behaviour.evidence.md|.sdlc/work/797-own-fork-pull-request-waits-on-review/build/round-1.evidence.m
    .sdlc/work/806-cases-pass-a-right-question-in-code-marks/build/round-1.evidence.md|.sdlc/work/806-cases-pass-a-right-question-in-code-marks/build/round-1.files|.sdlc/work/806-cases-pass-a-right-question-in-code-marks/build/round-1.finished|
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/811-query-change-records

### Call 50

Command:
    cat > /tmp/b811/batch.py <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''def _records_at(home: Path, rec: dict):
        """`show` and `listing` over a closed change's folder at its own commit, as
        `run_records` takes them: `show(rel)` the file `<folder>/<rel>`, or None; `listing(rel)`
        every path under `<folder>/<rel>`, one a line, relative to the folder. The first `show` of a
        path in `_record_paths()` reads all of them in one `sdlc._blobs()` call, which the memo keeps
        for every later reading of the same change; any other path is read alone."""''','''def _records_at(home: Path, rec: dict, listed: list[str] | None = None):
        """`show` and `listing` over a closed change's folder at its own commit, as
        `run_records` takes them: `show(rel)` the file `<folder>/<rel>`, or None; `listing(rel)`
        every path under `<folder>/<rel>`, one a line, relative to the folder, from `listed`, every
        path in the folder, when given (`_records_readers()`). The first `show` of a
        path in `_record_paths()` reads all of them in one `sdlc._blobs()` call, which the memo keeps
        for every later reading of the same change; any other path is read alone."""''')
    rep('''    def listing(rel: str) -> str:
            if not sha:
                return ""
            listed = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""''','''    def listing(rel: str) -> str:
            if not sha:
                return ""
            if listed is not None:
                return "\\n".join(p for p in listed if p.startswith(f"{rel}/"))
            listed_now = sdlc._git(home, "ls-tree", "-r", "--name-only", sha, f"{folder}/{rel}") or ""''')
    rep('''        return "\\n".join(path[len(folder) + 1 :] for path in listed.splitlines())

        return show, listing
    ''','''        return "\\n".join(path[len(folder) + 1 :] for path in listed_now.splitlines())

        return show, listing


    def _folders_removed(home: Path, ref: str | None) -> dict[str, list[str]]:
        """Every path each `Close` on `ref`'s first-parent line removed from its change's folder, by
        the `Close` commit's full id, relative to the folder: the folder as the change's own commit
        held it, since close removes it whole. One `git log`; {} when git fails."""
        if not ref:
            return {}
        work = sdlc.work_rel(home)
        log = sdlc._git(
            home, "log", "--first-parent", "--no-renames", "--diff-filter=D", "--name-only", "-z",
            "--format=%x01%H", ref, "--", f"{work}/",
        ) or ""  # fmt: skip
        found: dict[str, list[str]] = {}
        paths: list[str] = []
        for token in log.split("\\x00"):
            token = <redacted>
            if token.startswith("\\x01"):
                paths = found.setdefault(token[1:], [])
            elif token.startswith(f"{work}/"):
                paths.append(token[len(work) + 1 :])
        return found


    def _records_readers(home: Path, recs: list[dict], ref: str | None):
        """`records_of(rec)`: `_records_at()`'s pair for each of `recs`, closed on `ref`, with every
        folder listed by one `git log` (`_folders_removed()`) and every record a run leaves
        (`_record_paths()`, the gate records and the costs) read in one `sdlc._blobs()` call, which
        `sdlc.git_memo()`, open around it, keeps for each `show`. A change the log doesn't list is
        read as `_records_at()` reads it alone."""
        removed = _folders_removed(home, ref)
        wanted = {*_record_paths(), sdlc.run_records.COSTS.as_posix()}
        listed: dict[str, list[str]] = {}
        specs = []
        for rec in recs:
            full = next((k for k in removed if rec.get("close_sha") and k.startswith(rec["close_sha"])),
                        None)  # fmt: skip
            if full is None or not rec.get("sha"):
                continue
            prefix = f"{rec['name']}/"
            mine = [p[len(prefix) :] for p in removed[full] if p.startswith(prefix)]
            listed[rec["name"]] = mine
            gates = [p for p in mine if _gate_path(p)]
            folder = f"{sdlc.work_rel(home)}/{rec['name']}"
            specs += [f"{rec['sha']}:{folder}/{p}" for p in (*wanted, *gates)]
        sdlc._blobs(home, specs)
        return lambda rec: _records_at(home, rec, listed.get(rec["name"]))


    def _gate_path(rel: str) -> bool:
        parts = rel.split("/")
        hand = sdlc.run_records.HAND_GATE.as_posix()
        return len(parts) == 2 and parts[0] == "build" and (
            rel == hand or sdlc.run_records.gate_kind(parts[1]) is not None
        )
    ''')
    # _records_conn uses the batch under the memo
    rep('''    conn = conn if conn is not None else sqlite3.connect(":memory:")
        records_of = functools.partial(_records_at, home)
        change_records.build(
            conn, _record_changes(home, cfg), records_of, cases, list(hosts), sdlc.run_records
        )
        return conn''','''    conn = conn if conn is not None else sqlite3.connect(":memory:")
        with sdlc.git_memo():
            changes = _record_changes(home, cfg)
            records_of = _records_readers(home, [c["rec"] for c in changes], cfg["git"]["base"])
            change_records.build(conn, changes, records_of, cases, list(hosts), sdlc.run_records)
        return conn''')
    rep('''            attempts = []
                show, listing = _records_at(got["checkout"], rec)
                for record''','''            attempts = []
                show, listing = records_of(rec)
                for record''')
    rep('''        for n, rec in enumerate(got["closed"], 1):
                safe = _host_safe(rec, vocab)''','''        ref = _read_at(got["checkout"], got["trunk"])[0]
            records_of = _records_readers(got["checkout"], got["closed"], ref)
            for n, rec in enumerate(got["closed"], 1):
                safe = _host_safe(rec, vocab)''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/batch.py && grep -n "^def _records_hosts" -A8 scripts/retro.py | head -3
Exit: 0
Stages: 0 0
Output:
    3938:def _records_hosts(home: Path) -> list[dict]:
    3939-    """The other repos' rows (811 R8), in the plugin's own repo with a host list alone, else
    3940-    none: each read host's closed changes as `change` rows labelled `host-<k>`, `k` by the list's

### Call 51

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    vocab = _vocabulary(home)
        words = set().union(*vocab.values())
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state != "read":
                continue
    '''
    new='''    vocab = _vocabulary(home)
        words = set().union(*vocab.values())
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state == "read":
                with sdlc.git_memo():
                    out += _records_host(got, f"host-{k}", vocab, words)
        return out


    def _records_host(got: dict, label: str, vocab: dict, words: set[str]) -> list[dict]:
        """One read host's rows for `_records_hosts()`, labelled `label`."""
        out = []
        if True:
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''            (row, attempts), _ = _scrub([row, attempts], words)
                label = f"host-{k}"
                out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                            "attempts": attempts})  # fmt: skip
        return out
    '''
    new='''            (row, attempts), _ = _scrub([row, attempts], words)
                out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                            "attempts": attempts})  # fmt: skip
        return out
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    sed -n "$(grep -n '^def _records_host(' scripts/retro.py | cut -d: -f1),+30p" scripts/retro.py
Exit: 0
Output:
                for record in change_records.gate_records(show, listing, sdlc.run_records):
                    for i, a in enumerate(record["attempts"], 1):
                        code = str(a["exit"] or "")
                        attempts.append({
                            "kind": record["kind"], "n": record["n"], "attempt": i,
                            "verdict": a["verdict"], "exit": int(code) if code.isdigit() else None,
                            "seconds": a["seconds"], "waited": a["waited"], "scope": a["scope"],
                            "remote": a["remote"], "source": a["source"],
                        })  # fmt: skip
                (row, attempts), _ = _scrub([row, attempts], words)
                out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                            "attempts": attempts})  # fmt: skip
        return out


    def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
        """The change records built into `conn`, an in-memory one unless given (811 R2), over every
        closed change and `cases` as the names."""
        conn = conn if conn is not None else sqlite3.connect(":memory:")
        with sdlc.git_memo():

### Call 52

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    start=s.index('def _records_host(got: dict')
    end=s.index('def _records_conn(')
    block=s[start:end]
    lines=block.split("\n")
    out=[]
    inside=False
    for line in lines:
        if line=="    if True:":
            inside=True; continue
        if inside and line.startswith("        "):
            out.append(line[4:])
        else:
            if inside and line.strip() and not line.startswith("        "): inside=False
            out.append(line)
    s=s[:start]+"\n".join(out)+s[end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format scripts/retro.py scripts/change_records.py tests/test_change_records.py -q; uv run --group dev ruff check scripts/retro.py scripts/change_records.py scripts/run_records.py tests/test_change_records.py scripts/sdlc.py | tail -15; time (uv run --quiet --script scripts/sdlc.py records "select count(*), sum(verdict = 'FAIL') from gate_attempt where change not like 'host-%'" | tail -12)
Exit: 0
Output:
    165 |     ]  # fmt: skip
    166 |     got = _rows(
        |

    Found 8 errors.
    [*] 4 fixable with `--fix`.
      "columns": [
        "count(*)",
        "sum(verdict = 'FAIL')"
      ],
      "rows": [
        [
          1472,
          139
        ]
      ],
      "more": 0
    }
    ( uv run --quiet --script scripts/sdlc.py records  | tail -12; )  1.93s user 1.47s system 86% cpu 3.955 total
    [This command modified 2 files you've previously read: tests/test_change_records.py, scripts/retro.py. Call Read before editing.]

### Call 53

Command:
    uv run --group dev ruff check --fix scripts/retro.py scripts/change_records.py scripts/run_records.py tests/test_change_records.py scripts/sdlc.py 2>&1 | grep -E "^\S+\.py:|-->|^[A-Z][0-9]+" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E501 Line too long (102 > 100)
       --> scripts/change_records.py:159:101
    E501 Line too long (101 > 100)
        --> scripts/retro.py:4837:101
    E501 Line too long (147 > 100)
        --> scripts/retro.py:8543:101
    E501 Line too long (103 > 100)
       --> tests/test_change_records.py:160:101
    [This command modified 1 file you've previously read: tests/test_change_records.py. Call Read before editing.]

### Call 54

Command:
    sed -n 155,161p scripts/change_records.py; sed -n 4830,4840p scripts/retro.py; sed -n 8538,8546p scripts/retro.py; sed -n 158,162p tests/test_change_records.py; git diff --stat
Exit: 0
Output:
        }  # fmt: skip
        scored = "{{scorecard}}" in template
    ) -> int:
        """The retrospective's counts as JSON, each change's measured numbers only with `metrics`
        (their medians are always there), or with `report` the report `retro-commit` would write, as
        Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
        Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7). It reads nothing outside the repo but, in the plugin's own repo
        with a host list, the listed host repos' history, by git reads alone (`hosts_figures()`)."""
        home = sdlc.main_root(root)
        cfg, _, parsed = sdlc.load_config(home)
        changes, files = _fixture()
        assert _rows(conn, "select name, way, models from change order by name") == [
            ("001-reopen-drafts", "factory", "opus,sonnet"), ("002-draft-titles", "manual", "opus,sonnet"),
        ]  # fmt: skip
        got = _rows(
     scripts/retro.py       | 454 +++++++++++++++++++++++++++++++++++++++++++++----
     scripts/run_records.py |  14 +-
     scripts/sdlc.py        |  19 ++-
     3 files changed, 447 insertions(+), 40 deletions(-)

### Call 55

Command:
    uv run --group dev ruff format -q scripts tests/test_change_records.py && uv run --group dev ruff check scripts tests/test_change_records.py | tail -3 && uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    ...............                                                          [100%]
    15 passed in 0.35s

### Call 56

Command:
    grep -n "Sdlc-Runtime: \|Sdlc-Role: " tests/test_retro.py | head -5; grep -n "def _own\|hosts.local\|def _host_repo\|def _plugin_repo" tests/test_retro.py | head -10; sed -n 10085,10115p tests/test_retro.py; sed -n 9999,10015p scripts/sdlc.py
Exit: 0
Output:
    def test_survey_ranks_code_units_only_by_a_named_unit(tmp_path: Path) -> None:
        """R3: units rank by the value under the unit `--unit` names, at most `--code`, each joined by
        path with its changes, lines, co-changed files and the clusters that load it; with no unit
            return None
        return _git(main, "rev-parse", "--verify", "-q", f"{added.split()[0]}^")


    def _own_repo(main: Path) -> bool:
        """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
        manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
        loaded, so a host is never one."""
        try:
            manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
        except (OSError, ValueError):
            return False
        return (
            isinstance(manifest, dict)
            and manifest.get("name") == "sdlc"
            and (main / "scripts" / "sdlc.py").is_file()
        )

### Call 57

Command:
    grep -n "def _survey_report\|def _survey(" -A22 tests/test_retro.py | head -60; sed -n 9417,9440p tests/test_retro.py
Exit: 0
Output:
        (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")
        (root / "scripts").mkdir()
        (root / "scripts" / "sdlc.py").write_text("# the script\n", encoding="utf-8")
        (root / "docs").mkdir()
        (root / "docs" / "FEATURES.md").write_text(FEATURES_DOC, encoding="utf-8")
        if register:
            (root / ".sdlc" / "work").mkdir(parents=True)
            (root / ".sdlc" / "work" / "inbox.md").write_text(register, encoding="utf-8")
        assert sdlc._own_repo(root)
        return root


    def _harness(root: Path) -> dict:
        figures, _ = sdlc.retro.harness_figures(root)
        return figures


    def test_retro_diffs_the_two_newest_snapshots(tmp_path: Path) -> None:
        """R9: the newest against the one before it for `cli` and `flags`; the session kinds between
        the two newest snapshots that have a session; the version's move."""

### Call 58

Command:
    grep -n "^SURVEY_[A-Z_]* = " scripts/retro.py; grep -n "40 lines\|<= 40\|< 41\|preview.*splitlines" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    8876:SURVEY_TESTS = 3
    8877:SURVEY_CODE = 3
    8878:SURVEY_SHOWN = 3
    8879:SURVEY_ANSWERS = "(yes / change the scope / no)"
    8880:SURVEY_REPORT = "survey"
    8881:SURVEY_ROWS = "rows"
    8882:SURVEY_TESTS_NONE = (
    8885:SURVEY_CODE_NONE = (
    8888:SURVEY_CODE_UNNAMED = (
    8891:SURVEY_CODE_EMPTY = (
    6337:            f"Seconds: {seconds}\n{wait}Tree: unchanged\n\nLast 40 lines of its output:\n\n"
    10210:    under 40 lines however many it reads."""
    10228:    assert len(big["preview"].splitlines()) <= 40, big["preview"]

### Call 59

Command:
    cat > /tmp/b811/survey.py <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''            loads = f"; loads {', '.join(c['loads'])}" if c["loads"] else ""
                named = "" if c["path"] else " (no such path: a name the runner gave)"
                lines.append(f"- {c['file']}{named}: {said}{loads}")
            lines += _names_line([c["file"] for c in out["tests"]], "test files")
    ''','''            loads = f"; loads {', '.join(c['loads'])}" if c["loads"] else ""
                named = "" if c["path"] else " (no such path: a name the runner gave)"
                lines.append(f"- {c['file']}{named}: {said}{loads}; {_failed_said(c.get('failures'))}")
            lines += _names_line([c["file"] for c in out["tests"]], "test files")
            lines.append(SURVEY_FAILURES_LINE)
    ''')
    rep('''def _survey_question(out: dict) -> str:''','''def _failed_said(failures: dict | None) -> str:
        """A test file's failures in the survey's preview (811 R13)."""
        if not failures or not failures["failed"]:
            return "nothing recorded"
        return f"failed in {failures['failed']} recorded gates, last {failures['last']['closed']}"


    def _survey_failures(home: Path, cfg: dict, files: list[dict]) -> None:
        """Each listed test file's `failures` (811 R13): over the kept cases of any day whose `file`,
        or classname where a case names none, is the file, the recorded gate attempts naming any of
        them, each counted once, and the last; None with no cases kept, no gate attempt recorded or
        no kept case of the file. Built in memory; it writes nothing and runs no host command."""
        _, cases = _kept_cases(home)
        for c in files:
            c["failures"] = None
        if not cases or not files:
            return
        groups = [[k["test"] for k in cases if _case_file(k) == c["file"]] for c in files]
        conn = _records_conn(home, cfg, cases)
        try:
            found = change_records.failures(conn, groups)
        finally:
            conn.close()
        if not found["coverage"]["attempts"]:
            return
        for c, ids, row in zip(files, groups, found["rows"], strict=True):
            c["failures"] = row if ids else None


    def _case_file(case: dict) -> str:
        """A kept case's file as `indicators.junit_files()` keys it: its `file`, else its classname."""
        return case.get("file") or case["test"].rpartition("::")[0]


    def _survey_question(out: dict) -> str:''')
    rep('''    for c in out["tests"]:
            loaded = indicators.loads(c["file"], read, candidates, kind) if c["path"] else set()
            c["loads"] = sorted(loaded)
    ''','''    for c in out["tests"]:
            loaded = indicators.loads(c["file"], read, candidates, kind) if c["path"] else set()
            c["loads"] = sorted(loaded)
        _survey_failures(home, cfg, out["tests"])
    ''')
    rep('''    holds, read at the base branch. It reads that report as committed and git alone, never calls
        `_evidence()`, `_times()`, `_tests()` or `_architecture()`, and writes nothing (R6)."""''','''    holds, read at the base branch, each test file with the recorded gates its kept cases failed
        in (`_survey_failures()`, 811 R13). It reads that report as committed, git and the kept cases
        alone, never calls `_evidence()`, `_times()`, `_tests()` or `_architecture()`, and writes
        nothing (R6)."""''')
    rep('''SURVEY_ROWS = "rows"
    ''','''SURVEY_ROWS = "rows"
    SURVEY_FAILURES_LINE = (
        "Failures are from gate records alone, a minimum: one fixed before a gate left no record"
    )
    ''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/survey.py && uv run --group dev ruff format -q scripts/retro.py && uv run --group dev ruff check scripts/retro.py | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 60

Command:
    cat >> tests/test_change_records.py <<'EOF'


    # ---------------------------------------------------------------- scratch repos

    INTENT = """\
    ---
    id: {id}
    slug: {slug}
    tier: 2
    impact: patch
    stage: shipped
    created: 2026-10-01
    updated: 2026-10-01
    idea:
    ---

    # {id} — {title}

    ## Problem

    Drafts reopen as empty.

    ## Outcome

    One draft.
    """


    def _git(root: Path, *args: str, when: str | None = None) -> str:
        env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env
        )
        return out.stdout.strip()


    def _repo(tmp_path: Path, name: str = "repo") -> Path:
        root = tmp_path / name
        root.mkdir()
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _close(
        root: Path,
        name: str,
        files: dict[str, str] | None = None,
        closed: str = "2026-10-02",
        trailers: tuple[str, ...] = (),
        title: str | None = None,
    ) -> None:
        """A change's own commit holding its folder's `files`, then its `Close` removing it."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
        (folder / "intent.md").write_text(text, encoding="utf-8")
        for rel, body in (files or {}).items():
            (folder / rel).parent.mkdir(parents=True, exist_ok=True)
            (folder / rel).write_text(body, encoding="utf-8")
        when = f"{closed}T12:00:00"
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"ship {name}", when=when)
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        said = ["-m", "\n".join(trailers)] if trailers else []
        _git(root, "commit", "-q", "-m", f"Close {name}", *said, when=when)


    def _config(root: Path, text: str) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


    def _junit(path: Path, cases: list[tuple[str, str, float]]) -> Path:
        """A JUnit XML report: each case `(classname, name, seconds)`, its file from the classname."""
        rows = [
            f'<testcase classname="{c}" name="{n}" file="{c.replace(".", "/")}.py" time="{s}"/>'
            for c, n, s in cases
        ]
        path.write_text(
            '<?xml version="1.0"?>\n<testsuites><testsuite name="t">\n'
            + "\n".join(rows)
            + "\n</testsuite></testsuites>\n",
            encoding="utf-8",
        )
        return path


    def _records(root: Path, capsys, sql: str) -> tuple[int, dict]:
        code = sdlc.retro.cmd_records(root, sql)
        return code, json.loads(capsys.readouterr().out)


    def _cases_path(root: Path) -> Path:
        return root / ".git" / sdlc.retro.TEST_CASES


    def _red(*tail: str) -> dict[str, str]:
        return {"decision.md": "DECISION: READY\n", "build/round-1.gate.md": _gate(
            ("FAIL", 10.0, tail), ("PASS", 20.0, ("ok",)))}  # fmt: skip


    # ---------------------------------------------------------------- records (R1, R4, R5)


    def test_records_rebuilds_its_file_in_the_git_common_dir(tmp_path: Path, capsys, monkeypatch):
        """811 R1, R5: `records` writes `sdlc-records.sqlite` in the git common dir alone, rebuilt from
        history on each run, and prints its path, each table's rows, the names' day and the query's
        rows; a build that fails partway leaves the old file whole and no temporary name behind."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a"))
        _close(root, "002-draft-titles")
        code, out = _records(root, capsys, "select name from change order by name")
        assert code == 0, out
        path = root / ".git" / sdlc.retro.RECORDS_FILE
        assert out["path"] == path.as_posix() and path.is_file()
        assert out["rows"] == [["001-reopen-drafts"], ["002-draft-titles"]] and out["more"] == 0
        assert out["tables"]["change"] == 2 and out["tables"]["gate_attempt"] == 2
        assert out["names"] is None and out["columns"] == ["name"]
        assert _git(root, "status", "--porcelain") == "", "nothing in the checkout"
        _close(root, "003-keep-one-draft")
        assert _records(root, capsys, "select count(*) from change")[1]["rows"] == [[3]]
        before = _digest(path)

        def broken(*args, **kwargs):
            raise sqlite3.OperationalError("disk I/O error")

        monkeypatch.setattr(cr, "build", broken)
        code, out = _records(root, capsys, "select 1")
        assert code == 1 and "disk I/O error" in out["refusals"][0], out
        assert _digest(path) == before, "the old file stays whole"
        assert [p.name for p in (root / ".git").glob("sdlc-records*")] == [path.name]


    def test_records_refuses_a_query_that_writes(tmp_path: Path, capsys) -> None:
        """811 R4: through the command, a write is exit 1 with SQLite's reason, and the file still
        holds its rows."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        code, out = _records(root, capsys, "delete from change")
        assert code == 1 and "not authorized" in out["refusals"][0], out
        conn = cr.open_read_only(root / ".git" / sdlc.retro.RECORDS_FILE)
        assert conn.execute("select count(*) from change").fetchone() == (1,)
        conn.close()
        assert sdlc.retro.cmd_records(root, None) == 1
        capsys.readouterr()


    def test_records_schema_prints_each_create(capsys) -> None:
        """811 R2: `--schema` prints the five `CREATE TABLE` statements."""
        assert sdlc.main(["records", "--schema"]) == 0
        printed = capsys.readouterr().out
        assert printed == cr.schema() and printed.count("CREATE TABLE") == 5


    # ---------------------------------------------------------------- the kept names (R7, R9)


    def test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them(tmp_path: Path, capsys):
        """811 R7: `retro`'s JSON run keeps each case's id, file, seconds and skipped with the day in
        `TEST_CASES`, in the git common dir, and prints none of them; a failed reading leaves the
        file as it was; with none kept, `records` still builds, names nothing and fills no
        `failed_test`."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
        junit = _junit(tmp_path / "junit.xml", [("tests.test_drafts", "test_a", 2.0)])
        _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n')
        assert sdlc.retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        assert "cases" not in printed["tests"] and "test_drafts::" not in json.dumps(printed["tests"]
                                                                                    ["times"])
        kept = json.loads(_cases_path(root).read_text(encoding="utf-8"))
        assert kept == {
            "version": 1, "day": date.today().isoformat(),
            "cases": [{"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py",
                       "seconds": 2.0, "skipped": False}],
        }  # fmt: skip
        raw = _cases_path(root).read_bytes()
        code, out = _records(root, capsys, "select test, file from failed_test")
        assert out["names"] == date.today().isoformat()
        assert out["rows"] == [["tests.test_drafts::test_a", "tests/test_drafts.py"]]
        for failing in ('test_times = ["exit 3"]', "test_times = []"):
            _config(root, f"[retro]\n{failing}\n")
            assert sdlc.retro.cmd_retro(root) == 0
            capsys.readouterr()
            assert _cases_path(root).read_bytes() == raw, failing
        _cases_path(root).unlink()
        code, out = _records(root, capsys, "select count(*) from failed_test")
        assert code == 0 and out["names"] is None and out["rows"] == [[0]]
        assert out["tables"]["failed_line"] == 1


    def test_a_guard_names_a_case_by_its_id_or_the_start_of_it(tmp_path: Path) -> None:
        """811 R9: `retro.guards` defaults to `[]`, is a list key `config` resolves, and names a case
        when it is the id, or its start with `::` or `[` right after."""
        assert sdlc.CONFIG_KEYS["retro"]["guards"] == [] and "guards" in sdlc.LIST_KEYS
        root = _repo(tmp_path)
        assert sdlc.load_config(root)[0]["retro"]["guards"] == []
        _config(root, '[retro]\nguards = ["tests.test_x::test_y"]\n')
        assert sdlc.load_config(root)[0]["retro"]["guards"] == ["tests.test_x::test_y"]
        _config(root, '[retro]\nguards = "tests.test_x"\n')
        cfg, warnings, _ = sdlc.load_config(root)
        assert cfg["retro"]["guards"] == [] and any("retro.guards" in w for w in warnings)
        guards = sdlc.retro._guards
        for entry, test, named in (
            ("tests.test_x::test_y", "tests.test_x::test_y", True),
            ("tests.test_x::test_y", "tests.test_x::test_y[a]", True),
            ("tests.test_x", "tests.test_x::test_z", True),
            ("tests.test_x::test_y", "tests.test_x::test_yz", False),
            ("tests.test_x", "tests.test_xy::test_a", False),
            ("tests.test_x::test_y[a]", "tests.test_x::test_y", False),
        ):
            assert guards(entry, test) is named, (entry, test)


    # ---------------------------------------------------------------- the failures (R10, R11, R15)


    def _failing_history(tmp_path: Path) -> Path:
        """Two failed attempts: 001's names `test_a`, 002's later one `test_a` and `test_b`, on a
        change whose `Close` records what it ran on; `test_c` never fails."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"),
               closed="2026-10-02")  # fmt: skip
        _close(root, "002-draft-titles",
               _red("FAILED tests/test_drafts.py::test_a", "FAILED tests/test_drafts.py::test_b"),
               closed="2026-10-05",
               trailers=("Sdlc-Mode: factory", "Sdlc-Runtime: claude=2.1.0 models=opus plugin=1.2.0"))
        _close(root, "003-keep-one-draft", {"build/gate.md": _gate(("PASS", 3.0, ()))},
               closed="2026-10-06")  # fmt: skip
        junit = _junit(tmp_path / "junit.xml", [
            ("tests.test_drafts", "test_a", 9.0), ("tests.test_drafts", "test_b", 5.0),
            ("tests.test_drafts", "test_c", 1.0),
        ])  # fmt: skip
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
        first = {"change": "001-reopen-drafts", "closed": "2026-10-02", "claude": [], "models": []}
        assert out["rows"] == [
            {"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py", "guard": False,
             "failed": 2, "last": last},
            {"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py", "guard": True,
             "failed": 1, "last": last},
            {"test": "tests.test_drafts::test_c", "file": "tests/test_drafts.py", "guard": False,
             "failed": 0, "last": None},
            {"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py", "guard": True,
             "failed": 1, "last": last},
            {"test": "tests.test_gone", "file": None, "guard": True, "failed": None, "last": None,
             "state": "unmatched"},
        ], out["rows"]  # fmt: skip
        assert first != last


    WORDS = ("quiet", "useless", "unused", "remove")


    def test_the_figures_never_list_the_tests_that_never_failed(tmp_path: Path) -> None:
        """811 R11: no more rows than `slowest` and the guards, and neither the new constants nor the
        rendered table call a test quiet, useless, unused or to remove."""
        root = _failing_history(tmp_path)
        counted = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["tests"]
        guards = sdlc.load_config(root)[0]["retro"]["guards"]
        assert len(counted["failures"]["rows"]) <= len(counted["times"]["slowest"]) + len(guards)
        said = [getattr(sdlc.retro, n) for n in dir(sdlc.retro) if n.startswith("FAILURES_")]
        said += [sdlc.retro.SURVEY_FAILURES_LINE, sdlc.retro._failures_text(counted["failures"])]
        for text in said:
            text = " ".join(text) if isinstance(text, tuple) else text
            for word in WORDS:
                assert word not in text.lower(), (word, text)


    def test_a_change_before_the_runtime_line_gives_its_role_models() -> None:
        """811 R15: `_ran_on()` reads `Sdlc-Runtime`, and for a change closed before it, the models
        its `Sdlc-Role` lines name."""
        ran = sdlc.retro._ran_on
        roles = {"metrics": {"roles": {"builder": {"model": "opus"}, "code": {"model": "sonnet,opus"}}}}
        assert ran(roles) == {"claude": set(), "models": {"opus", "sonnet"}, "plugin": set()}
        both = {"metrics": {"runtime": {"claude": "2.1.0", "models": "haiku", "plugin": "1.0.0"},
                            "roles": {"builder": {"model": "opus"}}}}  # fmt: skip
        assert ran(both) == {"claude": {"2.1.0"}, "models": {"haiku"}, "plugin": {"1.0.0"}}
        assert ran({"metrics": None}) == {"claude": set(), "models": set(), "plugin": set()}


    # ---------------------------------------------------------------- the report (R12)


    def _part(text: str) -> str:
        return text.split("## Tests", 1)[1].split("\n## ", 1)[0]


    def test_the_report_renders_the_failures_in_each_state(tmp_path: Path, capsys) -> None:
        """811 R12: after the times, the failures under `FAILURES_HEAD` then the note, rebuilt from the
        cases kept for the report's day; one "Nothing recorded" sentence with no `retro.test_times`,
        no cases kept that day, or no gate attempt."""
        template = "## Tests\n\n{{tests}}\n"
        day = date.today()
        root = _repo(tmp_path)
        cfg = sdlc.load_config(root)[0]
        view = sdlc.retro._report_failures(root, cfg, day)
        unset = _part(sdlc.retro.render_report(template, {"process": {}}, failures=view))
        assert sdlc.retro.FAILURES_UNSET in unset and "|" not in unset
        junit = _junit(tmp_path / "junit.xml", [("tests.test_drafts", "test_a", 2.0)])
        _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n')
        cfg = sdlc.load_config(root)[0]
        unkept = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
        assert unkept == sdlc.retro.FAILURES_UNKEPT.format(day=day.isoformat())
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        none = sdlc.retro._failures_text(sdlc.retro._report_failures(root, cfg, day))
        assert none == sdlc.retro.FAILURES_NO_GATES
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
        text = _part(sdlc.retro.retro_report(root, cfg, day))
        head = "| " + " | ".join(sdlc.retro.FAILURES_HEAD) + " |"
        times = "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |"
        assert text.index(times) < text.index(head) < text.index(sdlc.retro.FAILURES_NOTE), text
        assert "| tests.test_drafts::test_a |  | 1 | 2026-10-02, 001-reopen-drafts | — | — |" in text
        assert sdlc.retro.FAILURES_HEAD != sdlc.retro.TESTS_HEAD
        for state in (unset, unkept, none):
            assert state.strip().startswith(("No test times", "Nothing recorded")), state
        assert not sdlc.retro._failures_text(sdlc.retro._report_failures(
            root, cfg, date(2026, 1, 1))).startswith("|")  # fmt: skip


    def test_the_times_read_back_the_same_beside_the_failures(tmp_path: Path) -> None:
        """811 R12: `_last_rows()` reads the times table of a report holding the failures table as it
        reads one without it."""
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        reading = {
            "version": 1, "day": "2026-10-24", "state": "ok", "tests": 3, "seconds": 15.0,
            "files": [{"file": "tests/test_drafts.py", "cases": 3, "seconds": 15.0, "share": 1.0}],
            "failed": [],
        }  # fmt: skip
        view = _failures(_failing_history(tmp_path / "h"))
        process = sdlc.retro.process_views([], [], [], {})
        found = []
        for failures in (None, view):
            text = sdlc.retro.render_report(
                template, {"process": process}, tests=reading, failures=failures
            )
            root = _repo(tmp_path, f"r{len(found)}")
            rel = sdlc.retro.report_rel(date(2026, 10, 24))
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", "Retrospective 2026-10-24")
            found.append(sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-24"})["tests"])
        assert found[0] == found[1] and found[0][("Cases",)] == 3, found


    # ---------------------------------------------------------------- the survey (R13)


    def _survey_report(root: Path, day: str, files: tuple[tuple[str, float, float], ...]) -> None:
        lines = [f"# Retrospective {day}", "", "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |",
                 "|---|---|---|---|", "| Cases | 100 | — | — |", "| Seconds | 200 | — | — |"]  # fmt: skip
        for name, seconds, share in files:
            lines += [f"| Seconds: {name} | {seconds} | — | — |", f"| Share: {name} | {share} | — | — |"]
        path = root / ".sdlc" / "retros" / f"{day}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Retrospective {day}")


    def test_the_survey_shows_each_test_file_s_recorded_failures(tmp_path: Path, capsys) -> None:
        """811 R13: each listed file gains `failures`, over its kept cases' failed attempts counted once
        each, and the preview says it, or `nothing recorded`, with one line on what the figures are;
        the preview stays under 40 lines and the survey writes nothing."""
        root = _failing_history(tmp_path)
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        (root / "tests").mkdir()
        (root / "tests" / "test_drafts.py").write_text("# drafts\n", encoding="utf-8")
        (root / "tests" / "test_sync.py").write_text("# sync\n", encoding="utf-8")
        _survey_report(root, "2026-10-20", (("tests/test_drafts.py", 15.0, 0.75),
                                            ("tests/test_sync.py", 5.0, 0.25)))  # fmt: skip
        before = (_git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD"))
        common = sorted(p.name for p in (root / ".git").iterdir())
        out = sdlc.retro.survey(root, sdlc.load_config(root)[0], today=date(2026, 10, 24))
        drafts, sync = out["tests"]
        assert drafts["failures"] == {"failed": 2, "last": {
            "change": "002-draft-titles", "closed": "2026-10-05", "claude": ["2.1.0"],
            "models": ["opus"]}}  # fmt: skip
        assert sync["failures"] is None
        preview = out["preview"]
        assert "tests/test_drafts.py" in preview and "failed in 2 recorded gates, last 2026-10-05" in preview
        assert "tests/test_sync.py: 5 s, 25.0% of the suite; nothing recorded" in preview, preview
        assert sdlc.retro.SURVEY_FAILURES_LINE in preview
        assert len(preview.splitlines()) <= 40
        assert (_git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")) == before
        assert sorted(p.name for p in (root / ".git").iterdir()) == common, "nothing written"


    # ---------------------------------------------------------------- a bare repo (R14)


    def test_a_repo_with_nothing_recorded_answers_plainly(tmp_path: Path, capsys) -> None:
        """811 R14: no factory record, no `retro.test_times`, no guard and no kept case: `records`,
        `retro` and `survey` exit 0 with "nothing recorded" where a figure would be."""
        root = _repo(tmp_path)
        code, out = _records(root, capsys, "select count(*) from failed_test")
        assert code == 0 and out["rows"] == [[0]] and out["names"] is None
        assert sdlc.retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        assert printed["tests"]["failures"]["state"] == "unset"
        assert printed["tests"]["failures"]["rows"] == []
        text = _part(sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date.today()))
        assert sdlc.retro.FAILURES_UNSET in text
        assert sdlc.retro.cmd_survey(root) == 0
        assert "Traceback" not in capsys.readouterr().out


    # ---------------------------------------------------------------- other repos (R8)


    SECRET = <redacted>, "quokka-unique-slug", "wombat/unique/path.py", "test_narwhal")


    def _own_plugin(tmp_path: Path) -> Path:
        root = _repo(tmp_path)
        (root / ".claude-plugin").mkdir()
        (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")
        (root / "scripts").mkdir()
        (root / "scripts" / "sdlc.py").write_text("# the script\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the plugin")
        assert sdlc._own_repo(root)
        return root


    def _host(tmp_path: Path) -> Path:
        host = _repo(tmp_path, "host")
        title, slug, path, test = SECRET
        _close(host, f"001-{slug}", {
            "decision.md": "DECISION: READY\n",
            "build/round-1.gate.md": _gate(("FAIL", 7.0, (f"FAILED {path}::{test} - {title}",)),
                                           ("PASS", 8.0, ())),
        }, title=title, trailers=("Sdlc-Mode: factory",))  # fmt: skip
        return host


    def test_another_repo_s_rows_hold_numbers_and_fixed_words_alone(tmp_path: Path, capsys) -> None:
        """811 R8: in the plugin's own repo with a host list, each host change is a `change` row
        labelled `host-<k>` and `host-<k>:<n>`, with its gate attempts, and no session, line or test
        row; no title, slug, path or test name of the host is anywhere in the file's bytes. Outside
        the plugin's own repo, the same list adds no row."""
        host = _host(tmp_path)
        root = _own_plugin(tmp_path)
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
        code, out = _records(root, capsys, "select name, host, tier, way, sha, close_at from change")
        assert code == 0, out
        assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None]], out["rows"]
        code, out = _records(root, capsys, "select change, kind, n, attempt, verdict, exit, seconds, "
                             "scope, record from gate_attempt order by id")  # fmt: skip
        assert out["rows"] == [["host-1:1", "round", 1, 1, "FAIL", 1, 7.0, "full", None],
                               ["host-1:1", "round", 1, 2, "PASS", 0, 8.0, "full", None]]  # fmt: skip
        assert (out["tables"]["failed_line"], out["tables"]["failed_test"]) == (0, 0)
        assert out["tables"]["session"] == 0
        raw = (root / ".git" / sdlc.retro.RECORDS_FILE).read_bytes()
        for secret in (*SECRET, host.name, host.as_posix()):
            assert secret.encode() not in raw, secret
        plain = _repo(tmp_path, "plain")
        (plain / ".sdlc").mkdir()
        (plain / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
        code, out = _records(plain, capsys, "select count(*) from change")
        assert code == 0 and out["rows"] == [[0]]
    EOF
    uv run --group dev ruff format -q tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    >       env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
                  ^^
    E       NameError: name 'os' is not defined. Did you forget to import 'os'

    tests/test_change_records.py:328: NameError
    =========================== short test summary info ============================
    FAILED tests/test_change_records.py::test_records_rebuilds_its_file_in_the_git_common_dir
    FAILED tests/test_change_records.py::test_records_refuses_a_query_that_writes
    FAILED tests/test_change_records.py::test_records_schema_prints_each_create
    FAILED tests/test_change_records.py::test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them
    FAILED tests/test_change_records.py::test_a_guard_names_a_case_by_its_id_or_the_start_of_it
    FAILED tests/test_change_records.py::test_each_slow_test_and_guard_shows_the_gates_it_failed_in
    FAILED tests/test_change_records.py::test_the_figures_never_list_the_tests_that_never_failed
    FAILED tests/test_change_records.py::test_the_report_renders_the_failures_in_each_state
    FAILED tests/test_change_records.py::test_the_times_read_back_the_same_beside_the_failures
    FAILED tests/test_change_records.py::test_the_survey_shows_each_test_file_s_recorded_failures
    FAILED tests/test_change_records.py::test_a_repo_with_nothing_recorded_answers_plainly
    FAILED tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone
    12 failed, 16 passed in 0.30s
    [This command modified 1 file you've previously read: tests/test_change_records.py. Call Read before editing.]

### Call 61

Command:
    sed -n 8,22p tests/test_change_records.py
Exit: 0
Output:
    from __future__ import annotations

    import hashlib
    import importlib.util
    import sqlite3
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location(
            "sdlc_change_records", ROOT / "scripts" / "sdlc.py"

### Call 62

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E         'test_drafts::' is contained here:
    E           ests.test_drafts::test_a", "file": "tests/test_drafts.py", "seconds": 2.0, "share": 1.0}], "slow": [], "files": [{"file": "tests/test_drafts.py", "cases": 1, "seconds": 2.0, "share": 1.0}]}
    E         ?           +++++++++++++)
    tests/test_change_records.py:475: AssertionError
    E       KeyError: 'window'
    scripts/retro.py:4792: KeyError
                "failed": [],
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-8129/test_the_times_read_back_the_s0/h/repo'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError
    E       AssertionError: assert [['host-1:1',...S', '0', ...]] == [['host-1:1',...ASS', 0, ...]]
    E
    E         At index 0 diff: ['host-1:1', 'round', 1, 1, 'FAIL', '1', 7.0, 'full', None] != ['host-1:1', 'round', 1, 1, 'FAIL', 1, 7.0, 'full', None]
    E         Use -v to get more diff
    tests/test_change_records.py:788: AssertionError
    FAILED tests/test_change_records.py::test_records_schema_prints_each_create
    FAILED tests/test_change_records.py::test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them
    FAILED tests/test_change_records.py::test_the_report_renders_the_failures_in_each_state
    FAILED tests/test_change_records.py::test_the_times_read_back_the_same_beside_the_failures
    FAILED tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone
    5 failed, 23 passed in 5.00s

### Call 63

Command:
    grep -n "def _views" -A8 tests/test_retro.py; grep -n "sys.argv\|sdlc.main(" tests/test_retro.py | head -3
Exit: 0
Stages: 0 0
Output:
    2996:def _views(changes: list[dict]) -> dict:
    2997-    rework = [{"change": "003-c", "reworks": "001-a", "via": ["reworks"], "days": 1}]
    2998-    since = {"sha": "x", "date": "2026-10-01"}
    2999-    return sdlc.retro.process_views(changes, [], rework, [{}, {}], BUGS, since, date(2026, 10, 24))
    3000-
    3001-
    3002-def test_the_process_views_count_cycle_throughput_time_and_load() -> None:
    3003-    """R1: a and b overlap each other, c runs alone, and d, a week on, is unmeasured."""
    3004-    out = _views([
    1716:    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    1717:    assert sdlc.main() == 0
    2290:        monkeypatch.setattr("sys.argv", ["sdlc.py", command])

### Call 64

Command:
    python3 - <<'EOF'
    p='tests/test_change_records.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert old in s, old[:70]
        s=s.replace(old,new,count)
    rep('''def test_records_schema_prints_each_create(capsys) -> None:
        """811 R2: `--schema` prints the five `CREATE TABLE` statements."""
        assert sdlc.main(["records", "--schema"]) == 0''','''def test_records_schema_prints_each_create(capsys, monkeypatch) -> None:
        """811 R2: `--schema` prints the five `CREATE TABLE` statements."""
        monkeypatch.setattr("sys.argv", ["sdlc.py", "records", "--schema"])
        assert sdlc.main() == 0''')
    import re
    i=s.index('    assert "cases" not in printed["tests"]')
    j=s.index('\n', s.index('["times"])', i))
    s=s[:i]+'    assert "cases" not in printed["tests"]'+s[j:]
    rep('''    view = _failures(_failing_history(tmp_path / "h"))
        process = sdlc.retro.process_views([], [], [], {})''','''    (tmp_path / "h").mkdir()
        view = _failures(_failing_history(tmp_path / "h"))
        process = _process()''')
    rep('''    unset = _part(sdlc.retro.render_report(template, {"process": {}}, failures=view))''','''    unset = _part(sdlc.retro.render_report(template, {"process": _process()}, failures=view))''')
    rep('''def _part(text: str) -> str:''','''def _process() -> dict:
        return sdlc.retro.process_views([], [], [], [{}, {}], None, None, date(2026, 10, 24))


    def _part(text: str) -> str:''')
    rep('''["host-1:1", "round", 1, 1, "FAIL", 1, 7.0, "full", None]''','''["host-1:1", "round", 1, 1, "FAIL", "1", 7.0, "full", None]''')
    rep('''["host-1:1", "round", 1, 2, "PASS", 0, 8.0, "full", None]''','''["host-1:1", "round", 1, 2, "PASS", "0", 8.0, "full", None]''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format -q tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E         'test_drafts::' is contained here:
    E           ests.test_drafts::test_a", "file": "tests/test_drafts.py", "seconds": 2.0, "share": 1.0}], "slow": [], "files": [{"file": "tests/test_drafts.py", "cases": 1, "seconds": 2.0, "share": 1.0}]}
    E         ?           +++++++++++++)
    tests/test_change_records.py:475: AssertionError
    E       KeyError: 'window'
    scripts/retro.py:4792: KeyError
                "failed": [],
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-8130/test_the_times_read_back_the_s0/h/repo'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError
    E       AssertionError: assert [['host-1:1',...S', '0', ...]] == [['host-1:1',...ASS', 0, ...]]
    E
    E         At index 0 diff: ['host-1:1', 'round', 1, 1, 'FAIL', '1', 7.0, 'full', None] != ['host-1:1', 'round', 1, 1, 'FAIL', 1, 7.0, 'full', None]
    E         Use -v to get more diff
    tests/test_change_records.py:788: AssertionError
    FAILED tests/test_change_records.py::test_records_schema_prints_each_create
    FAILED tests/test_change_records.py::test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them
    FAILED tests/test_change_records.py::test_the_report_renders_the_failures_in_each_state
    FAILED tests/test_change_records.py::test_the_times_read_back_the_same_beside_the_failures
    FAILED tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone
    5 failed, 23 passed in 5.00s

### Call 65

Command:
    grep -n 'cases" not in printed\|sdlc.main(\["records\|tmp_path / "h"\|"process": {}\|"FAIL", 1, 7.0\|"PASS", 0, 8.0' tests/test_change_records.py; sed -n 470,478p tests/test_change_records.py
Exit: 0
Output:
    456:    assert sdlc.main(["records", "--schema"]) == 0
    475:    assert "cases" not in printed["tests"] and "test_drafts::" not in json.dumps(
    626:    unset = _part(sdlc.retro.render_report(template, {"process": {}}, failures=view))
    659:    view = _failures(_failing_history(tmp_path / "h"))
    788:    assert out["rows"] == [["host-1:1", "round", 1, 1, "FAIL", 1, 7.0, "full", None],
    789:                           ["host-1:1", "round", 1, 2, "PASS", 0, 8.0, "full", None]]  # fmt: skip
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
        junit = _junit(tmp_path / "junit.xml", [("tests.test_drafts", "test_a", 2.0)])
        _config(root, f'[retro]\ntest_times = ["cat {junit.as_posix()}"]\n')
        assert sdlc.retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        assert "cases" not in printed["tests"] and "test_drafts::" not in json.dumps(
            printed["tests"]["times"]
        )
        kept = json.loads(_cases_path(root).read_text(encoding="utf-8"))

### Call 66

Command:
    grep -n "process = sdlc.retro.process_views\|def _part" tests/test_change_records.py
Exit: 0
Output:
    612:def _part(text: str) -> str:
    660:    process = sdlc.retro.process_views([], [], [], {})

### Call 67

Command:
    uv run --group dev ruff format -q tests/test_change_records.py; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error|\.py:[0-9]+:" | head -30
Exit: 0
Stages: 1 0 0
Output:
    tests/test_change_records.py:629:
    tests/test_change_records.py:613: in _process
    E       AttributeError: 'NoneType' object has no attribute 'get'
    scripts/retro.py:3049: AttributeError
                "failed": [],
    tests/test_change_records.py:664:
    tests/test_change_records.py:613: in _process
    E       AttributeError: 'NoneType' object has no attribute 'get'
    scripts/retro.py:3049: AttributeError
            assert (out["tables"]["failed_line"], out["tables"]["failed_test"]) == (0, 0)
    E           AssertionError: host
    E           assert b'host' not in b"SQLite format 3\x00\x10\x00\x01\x01\x00@  \x00\x00\x00\x06\x00\x00\x00\x06\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x...00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0
    E            +  where b'host' = <built-in method encode of str object at 0x1014bd170>()
    E            +    where <built-in method encode of str object at 0x1014bd170> = 'host'.encode
    tests/test_change_records.py:798: AssertionError
    FAILED tests/test_change_records.py::test_the_report_renders_the_failures_in_each_state
    FAILED tests/test_change_records.py::test_the_times_read_back_the_same_beside_the_failures
    FAILED tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone
    3 failed, 25 passed in 5.88s

### Call 68

Command:
    sed -n 3040,3052p scripts/retro.py; grep -n "^BUGS = " -A6 tests/test_retro.py
Exit: 0
Output:
                "reworked": len({r["reworks"] for r in rework}),
                "per_change": round(len(rework) / len(changes), 2) if changes else None,
                "questions": len(questions),
                **(splits or {}),
            },
            "escapes": {
                # Null where GitHub held the reports and couldn't be read: never 0 (590 R18).
                "reported": None
                if bugs and bugs.get("reported") is None
                else sum((bugs.get("reported") or {}).values()),
                "fixed": sum((bugs.get("fixed") or {}).values()),
                "days_to_fix": (bugs.get("days_to_fix") or {}).get("median"),
                "rate": ((bugs.get("rate") or {}).get("window") or {}).get("rate"),
    2990:BUGS = {
    2991-    "reported": {"high": 1}, "fixed": {"high": 1}, "days_to_fix": {"median": 2},
    2992-    "rate": {"window": {"rate": 0.25}, "previous": {"rate": 0.0}, "trend": "up"},
    2993-}  # fmt: skip
    2994-
    2995-
    2996-def _views(changes: list[dict]) -> dict:

### Call 69

Command:
    python3 - <<'EOF'
    p='tests/test_change_records.py'
    s=open(p).read()
    old='''    return sdlc.retro.process_views([], [], [], [{}, {}], None, None, date(2026, 10, 24))'''
    new='''    since = {"sha": "x", "date": "2026-10-01"}
        return sdlc.retro.process_views([], [], [], [{}, {}], {}, since, date(2026, 10, 24))'''
    assert old in s; s=s.replace(old,new)
    old='''    host = _repo(tmp_path, "host")'''
    new='''    host = _repo(tmp_path, "tern-unique-repo")'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error|\.py:[0-9]+:" | head -30
Exit: 0
Stages: 0 0 0
Output:
    28 passed in 6.20s

### Call 70

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_modules.py tests/test_feature_map.py tests/test_registry.py tests/test_tune.py tests/test_windows.py tests/test_nothing_local.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_modules.py::test_the_docs_point_to_the_new_modules - Assert...
    FAILED tests/test_modules.py::test_every_write_saying_so_is_listed[no-wait]
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - Asserti...
    3 failed, 752 passed in 26.48s

### Call 71

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_modules.py::test_the_docs_point_to_the_new_modules "tests/test_modules.py::test_every_write_saying_so_is_listed" tests/test_windows.py::test_every_script_is_a_windows_script 2>&1 | grep -E "^E  " | head -20; grep -n "def test_the_docs_point_to_the_new_modules" -A30 tests/test_modules.py | head -45
Exit: 0
Stages: 0 0
Output:
    967-                         ("register_github", REGISTER_GITHUB_PY)):  # fmt: skip
    968-        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
    969-        functions = set(_functions(_tree(path))) - _reached(script, modvar)
    970-        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
    971-        assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"
    972-    rowless = [
    973-        p.name for p in sorted((ROOT / "scripts").glob("*.py"))
    974-        if f"| `scripts/{p.name}` |" not in layout
    975-    ]  # fmt: skip
    976-    assert not rowless, f"CONTRIBUTING.md's Layout has no row for {rowless}"
    977-
    978-
    979-# The files a landing's code lives in, each held to the 100-line cap (690).
    980-LANDING_WAYS = (CLOSING_PY, LAND_CHANGE_PY, LAND_RELEASE_PY, LAND_RECORD_PY)
    981-
    982-
    983-def _too_long(tree: ast.Module) -> dict[str, int]:
    984-    """Each top-level function of `tree` over 100 lines, with its length."""
    985-    return {
    986-        name: node.end_lineno - node.lineno + 1

### Call 72

Command:
    grep -n "def test_every_script_is_a_windows_script" -A25 tests/test_windows.py | head -35; grep -n "WINDOWS_SCRIPTS\|SCRIPTS = " tests/test_windows.py | head
Exit: 0
Stages: 0 0
Output:
    618-        *(REPO / ".sdlc").glob("*.py"),
    619-    }
    620-    assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))
    621-
    622-
    623-def test_every_core_module_is_a_windows_script() -> None:
    624-    """312 R9: the modules split out of `sdlc.py` are held to the Windows rules by name, so one
    625-    dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
    626-    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py",
    627-               "register_file.py", "register_github.py", "land_change.py",
    628-               "land_release.py", "land_record.py")  # fmt: skip
    629-    missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
    630-    assert not missing, f"SCRIPTS lacks {missing}"
    631-
    632-
    633-def test_every_factory_script_is_checked_for_windows() -> None:
    634-    """491 R7: every script in `plugins/factory/scripts/`, each module split out of `factory.py`
    635-    included, is in `SCRIPTS`, so the encoding and top-level-import checks never skip one."""
    636-    found = sorted((REPO / "plugins" / "factory" / "scripts").glob("*.py"))
    26:SCRIPTS = [

### Call 73

Command:
    sed -n 26,60p tests/test_windows.py
Exit: 0
Output:
        REPO / "scripts" / "indicators.py",
        REPO / "scripts" / "board.py",
        REPO / "scripts" / "run_records.py",
        *sorted((REPO / "scripts" / "trackers").glob("*.py")),
        REPO / "plugins" / "factory" / "scripts" / "factory.py",
        REPO / "plugins" / "factory" / "scripts" / "landing.py",
        REPO / "plugins" / "factory" / "scripts" / "evidence.py",
        REPO / "plugins" / "factory" / "scripts" / "parking.py",
        REPO / "plugins" / "factory" / "scripts" / "holding.py",
        REPO / "plugins" / "factory" / "scripts" / "machine_pool.py",
        REPO / "plugins" / "factory" / "scripts" / "run_state.py",
        REPO / "plugins" / "factory" / "scripts" / "autopilot.py",
        REPO / "plugins" / "factory" / "scripts" / "train.py",
        REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
        REPO / "plugins" / "factory" / "scripts" / "tuning.py",
        REPO / "plugins" / "factory" / "scripts" / "trial.py",
        # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
        # anywhere.
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "comment-health.py",

### Call 74

Command:
    grep -n "def _loads_of\|def _named\|def _reached\|def _strings\|def _docstrings\|def _defined\|def _load(\|def _tree\|def _binds_at_top" tests/test_modules.py; sed -n "$(grep -n 'def _loads_of' tests/test_modules.py | cut -d: -f1),+15p" tests/test_modules.py
Exit: 0
Output:
    2434:def _loads_of(tree: ast.AST, name: str) -> list[int]:
    2450:def _docstrings(tree: ast.AST) -> set[int]:
    2467:def _strings(tree: ast.AST) -> list[ast.Constant]:
    2489:def _binds_at_top(tree: ast.Module, name: str) -> int:
    2650:def _defined_twice(records: ast.Module, scripts: dict[str, ast.Module]) -> set[tuple[str, str]]:
    4064:def _reached_from(path: Path, entry: str) -> dict[str, ast.AST]:
    def _loads_of(tree: ast.AST, name: str) -> list[int]:
        """The lines of every `spec_from_file_location` call naming `name` in a constant."""
        return [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "spec_from_file_location"
            and any(
                isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
                for arg in node.args
                for c in ast.walk(arg)
            )
        ]

### Call 75

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_modules.py -k "change_records or no-wait or each_write_with_no_wait" tests/test_windows.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 697 deselected in 1.57s

### Call 76

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_retro.py tests/test_windows.py tests/test_skills.py tests/test_sdlc.py -k "not browser" > /tmp/b811/retro-run.log 2>&1; tail -30 /tmp/b811/retro-run.log | grep -E "^FAILED|passed|failed"
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b9ze6h8jt. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-811-query-change-records/87c9cbfc-e15f-487d-84dd-19c336cd96f2/tasks/b9ze6h8jt.ou

### Call 77

Command:
    grep -n "| \`scripts/indicators.py\` |\|| \`scripts/run_records.py\` |\|| \`scripts/retro.py\` |" docs/CONTRIBUTING.md | cut -c1-300; grep -n "survey\b\|\`survey\`\|test_times\|retro.test_paths\|\`retro\`" docs/FEATURES.md | cut -c1-250 | head -20
Exit: 0
Stages: 0 0 0
Output:
    572:| `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
    587:| `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output; pure, as `metrics.py` is |
    588:| `scripts/run_records.py` | the one reader of a factory run's records and the lifecycle tables, loaded by both `sdlc.py` and `factory.py`; pure, as `metrics.py` is |
    70:- **`validation`**: did we build the right thing: the milestones and the product's outcomes, which the retro judges. Never a check of the code. Specified: `guide/process.md`. Depends on: `retro`, `direction`, `outcome`.
    79:- **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `Retrospective` commit. Specified: `guide/process.md`. Depends on: `change`, `direction`.
    84:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and proposes config edi
    116:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    117:- **`/sdlc:survey`**: reads the costliest test files and the code units they pay for, from the last committed retrospective report's rows and git (`sdlc.py survey`, which runs no host command), behind one question that prices the agent
    248:- **`retire candidate`**: an item unused in each of the last windows that measured it. Specified: `docs/REFERENCE.md`. Depends on: `surface`, `retro`.
    252:- **`subtraction`**: what could go, `simplicity.subtraction`: the paths patched again and again, the declared rework chains, and the rules at each end of the window, each added and removed by name. Specified: `docs/REFERENCE.md`. Depend
    253:- **`hosts`**: the counts from the host repos listed in the plugin's own repo's gitignored `.sdlc/hosts.local` (changes closed and dropped, by way and tier, stops and time, escapes, version lag, the plugin's names they use), never a hos
    254:- **`harness snapshot`**: what this Claude Code install offers, recorded by `sdlc.py harness` in the main checkout's `.sdlc/reports/harness-<date>.json`, never committed: its version, commands, flags and plugins, and, with `--probe` (on
    260:- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in the one shape `re

### Call 78

Command:
    grep -n "def test_" tests/test_feature_map.py | head -40; grep -n "commands\|config key\|CONFIG_KEYS" tests/test_feature_map.py | head -20
Exit: 0
Stages: 0 0
Output:
    85:def test_every_fixed_term_has_an_entry() -> None:
    95:def test_the_feature_map_points_at_real_things() -> None:
    116:def test_every_overlap_marker_parses() -> None:
    141:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    157:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    172:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    181:def test_every_vocabulary_term_has_an_entry() -> None:
    315:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    350:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    373:def test_agents_md_fits_100_columns() -> None:
    384:def test_agents_md_architecture_stays_a_map() -> None:
    422:def test_docs_spell_each_constant_as_the_code_does() -> None:
    443:def test_tell_and_amend_are_on_both_maps() -> None:
    454:def test_instruct_is_on_both_maps() -> None:
    466:def test_allow_auto_merge_is_on_the_feature_map() -> None:
    178:    assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]
    413:    "READS_CONFIG": "tests/test_skills.py's, the config keys each skill must name; AGENTS.md's "

### Call 79

Command:
    grep -n "^- \*\*\`docs.reviewed\`\|^- \*\*\`sdlc.py\|^- \*\*\`retro\.\|^## \|^### " docs/FEATURES.md | cut -c1-260 | head -40
Exit: 0
Stages: 0 0 0
Output:
    52:## Vocabulary
    98:## Skills
    134:## Stages
    145:## Tiers
    151:## Impacts
    158:## Nits
    165:## Review passes
    176:- **`docs.reviewed`**: the further docs, beside `docs.context`, that the docs review reads, from the base branch's config: a folder when it ends in `/`, else a glob. Specified: `docs/REFERENCE.md`. Depends on: `context`.
    178:## The board
    193:## Tracking documents
    208:## Trailers
    244:## The retro's figures

### Call 80

Command:
    sed -n 244,275p docs/FEATURES.md | cut -c1-400
Exit: 0
Stages: 0 0
Output:
    ## The retro's figures

    - **`surface`**: every skill, script command and config key, built from the code, with its use in the window. Specified: `scripts/retro.py`. Depends on: `Sdlc-Skill`, `Sdlc-Tool`.
    - **`share used`**: the items used over those used or unused, per kind; an unmeasured item is in neither. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
    - **`retire candidate`**: an item unused in each of the last windows that measured it. Specified: `docs/REFERENCE.md`. Depends on: `surface`, `retro`.
    - **`footprint`**: what setup left in a host: the files it created, the keys set, and the lines under `.sdlc/`. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    - **`growth`**: the surface's size at each release, in the plugin's own repo. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
    - **`rework`**: what a later change declares it reworks of an earlier one. Specified: `docs/REFERENCE.md`. Depends on: `change`.
    - **`subtraction`**: what could go, `simplicity.subtraction`: the paths patched again and again, the declared rework chains, and the rules at each end of the window, each added and removed by name. Specified: `docs/REFERENCE.md`. Depends on
    - **`hosts`**: the counts from the host repos listed in the plugin's own repo's gitignored `.sdlc/hosts.local` (changes closed and dropped, by way and tier, stops and time, escapes, version lag, the plugin's names they use), never a host's
    - **`harness snapshot`**: what this Claude Code install offers, recorded by `sdlc.py harness` in the main checkout's `.sdlc/reports/harness-<date>.json`, never committed: its version, commands, flags and plugins, and, with `--probe` (one pa
    - **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`); in the plugin's own repo the retrospec
    - **`origins`**: the window's closed changes by their `origin:`, `host`, `self` or `unknown`, the host-found ones read as evidence from another repo. Specified: `scripts/retro.py`. Depends on: `origin:`.
    - **`lead time`**: how long changes took from opened to close, by part. Specified: `docs/REFERENCE.md`. Depends on: `Sdlc-Lead`.
    - **`stops`**: the window's stops against the gates its changes owed. Specified: `docs/REFERENCE.md`. Depends on: `Sdlc-Totals`.
    - **`prose`**: each skill's size, what every session that runs it reads. Specified: `scripts/retro.py`. Depends on: `/sdlc:retro`.
    - **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in the one shape `retro-
    - **`sdlc:insight`**: the read-only agent `/sdlc:retro` spawns once per synthesis question, given that question's figures and nothing of the session's reasoning. Specified: `agents/insight.md`. Depends on: `/sdlc:retro`.

### Call 81

Command:
    grep -n "sdlc.py survey\b\|sdlc.py survey\`\|^## \|^### A survey" docs/REFERENCE.md | sed -n 1,200p | grep -n "survey\|Retrospectives\|^[0-9]*:.*## .*[Rr]etro" | head; sed -n 86,100p docs/REFERENCE.md
Exit: 0
Output:
    14:2895:## Retrospectives
    15:3654:### A survey of tests and structure: `/sdlc:survey`
    16:3658:look, or when you choose. Its reading list is `sdlc.py survey`, which reads the last committed
    version_files = ["reader/package.json"]     # its own, shared with no other unit
    tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}

    [retro]
    after_releases = 2                          # the default: releases before status says Retro due; 0 = only a major one
    evidence = ["./scripts/usage-summary.sh"]   # optional: what users did, printed for the product pass; only with a product doc
    indicators = ["./scripts/complexity.sh"]    # optional: measures only a language can tell, as JSON rows; a table in the report
    test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, for the report's Tests table
    test_paths = ["checks/"]                    # optional: the paths that are tests, replacing the conventions; `dir/` prefixes or globs
    doc_paths = ["handbook/"]                   # optional: the paths that are docs, replacing the conventions

    [metrics]
    transcripts = true                          # the default: close reads this repo's transcripts, numbers only
    idle_minutes = 30                           # the default: a longer wait is the person away, not answering
    stop_allowance = 1                          # the default: stops beyond a change's approvals its person should expect

### Call 82

Command:
    sed -n 3204,3225p docs/REFERENCE.md; sed -n 3655,3700p docs/REFERENCE.md
Exit: 0
Output:
    - `runs`: a reader and a checker for each test file, unit and the harness; `question` and
      `preview`, the skill's one question and what it shows, worded by the script; `why`, when
      `question` is null: nothing to read, or no base branch.

    `--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    are; a bare path is taken the same way, joined to any `--paths` names. `survey-report` makes `.sdlc/reports/`, ignoring itself, and prints a fresh
    `.sdlc/reports/survey-<date>-<n>.md` for the report, writing none. The skill runs it after its
    yes, then writes its report there: a `## Tests` and a `## Code` list, each finding with its
    verdict and corrected figure, and the themes, each printed as an `/sdlc:idea` line for you to
    type. It files and commits nothing, and neither command is in the allow list a setup proposes.

    ## Metrics

    `/sdlc:close` measures the change it lands and writes the numbers as `Sdlc-*` trailers on its
    `Close` commit (a dropped change's on its `Drop` commit), so history keeps them after the
    transcripts are gone. By default it reads this repo's Claude Code session transcripts on the
    machine, for numbers only: never message text, a path or a session id
    (`metrics.transcripts = false` turns it off). Per stage it records four clocks:

    - **elapsed**: calendar time, never effort;

### Call 83

Command:
    grep -n "retrospective report and git, at the base branch, and runs no host command" docs/REFERENCE.md
Exit: 0
Output:
    3714:retrospective report and git, at the base branch, and runs no host command: never

### Call 84

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    start=s.index("### The change records: `sdlc.py records`")
    end=s.index("the harness asks each time.\n", start)+len("the harness asks each time.\n")
    block=s[start:end]
    s=s[:start]+s[end+1:]  # drop the block and the blank line after it
    anchor="\n## Metrics\n"
    i=s.index(anchor)
    s=s[:i]+"\n"+block+s[i:]
    old="retrospective report and git, at the base branch, and runs no host command: never"
    new="retrospective report, git at the base branch and the test cases `sdlc.py retro` kept, and runs\nno host command: never"
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s, ) if False else open(p,'w',newline="\n").write(s)
    EOF
    grep -n "### The change records\|^## Metrics\|the harness asks each time\|A suite that runs near" docs/REFERENCE.md; sed -n 3712,3720p docs/REFERENCE.md
Exit: 0
Output:
    3237:A suite that runs near the 600-second limit is better read from a report it already left: name a
    3720:### The change records: `sdlc.py records`
    3750:neither `READ_ONLY` nor a setup's allow list, and no skill runs it: the harness asks each time.
    3752:## Metrics

    `--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    are; a bare path is taken the same way, joined to any `--paths` names. `survey-report` makes `.sdlc/reports/`, ignoring itself, and prints a fresh
    `.sdlc/reports/survey-<date>-<n>.md` for the report, writing none. The skill runs it after its
    yes, then writes its report there: a `## Tests` and a `## Code` list, each finding with its
    verdict and corrected figure, and the themes, each printed as an `/sdlc:idea` line for you to
    type. It files and commits nothing, and neither command is in the allow list a setup proposes.

    ### The change records: `sdlc.py records`

### Call 85

Command:
    sed -n 190,200p skills/retro/SKILL.md; grep -n "## Step 0" -A30 skills/survey/SKILL.md | head -45
Exit: 0
Stages: 0 0
Output:
    36-report and git, never the suite. Its `tests` are ranked by the report's seconds, which
    37-`retro.test_times` gives, or are the drifted tests; its `code` units by the `--unit` rows
    38-`retro.indicators` gives; `cost` says which is unmeasured. When `question` is null, say `why` and
    39-stop.
    40-
    41-## Step 1 — Show what would be read
    42-
    43-Show `preview` as printed. When `code` is empty and `units` isn't, say that `--unit <unit>` ranks
    44-code units by one of them.
    45-
    46-## Step 2 — WAIT for explicit approval
    47-
    48-Ask `question` as `survey` printed it:
    49-
    50-> `Survey <test files> and the test harness, <code units> by <unit>, at most <runs> agent runs? (yes / change the scope / no)`
    51-
    52-Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in
    53-them an option in that order, labelled as written, `header` the skill's name, and `survey`'s
    54-`preview` as printed as the `preview` of each yes option. A preview past 40 lines keeps its
    55-approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no

### Call 86

Command:
    sed -n 200,206p skills/retro/SKILL.md
Exit: 0
Output:
      `drifted` names each test whose code moved without it over the same 30 changes as
      `architecture`: the change that last touched it (`last_change`), the `code` files beside it
      there that it loads and that changed since, and in how many `later` changes; a golden or
      fixture loads nothing and never drifts; null with no base branch. `due` is
      true when any test is `slow` or `drifted`.
    - `direction`: the current direction doc's goals, milestones and proposed intents by id (`items`, each `open`,
      `done`, `dropped` or `revised`, with `serves`: the outcomes a goal's line ends with, `(O1, O3)`,

### Call 87

Command:
    uv run --quiet --script scripts/sdlc.py checks 811 2>&1 | head -30
Exit: 0
Stages: 0 0
Output:
          "timeout_set": false
        },
        {
          "name": "Records asks first",
          "command": "grep -qF 'ALLOW_RULES = [f\"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)\" for c in READ_ONLY]' scripts/sdlc.py\nsed -n '/^READ_ONLY = (/,/^)/p' scripts/sdlc.py | grep -cF '\"records\"' | grep -qx 0\ngrep -rhoF 's
          "timeout": 300,
          "timeout_set": false
        },
        {
          "name": "The docs name it",
          "command": "grep -qF 'sdlc.py records' docs/REFERENCE.md\ngrep -qF 'sdlc-records.sqlite' docs/REFERENCE.md\ngrep -qF 'retro.guards' docs/REFERENCE.md",
          "timeout": 300,
          "timeout_set": false
        }
      ],
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name it: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 88

Command:
    uv run --quiet --script scripts/sdlc.py checks 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['warnings'], d['problems'])"; uv run --quiet --script scripts/sdlc.py accept 811 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    [] []
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "66b679bc45cdbfc283f3aa8be1565b18e91a7bd4",
      "problems": [],
      "warnings": []
    }

### Call 89

Command:
    cat /tmp/b811/retro-run.log | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 90

Command:
    for i in $(seq 90); do grep -qE "passed|failed" /tmp/b811/retro-run.log 2>/dev/null && break; sleep 10; done; grep -E "^FAILED|passed|failed" /tmp/b811/retro-run.log | head -30
Exit: 0
Output:
            failed one: one sentence, no table and no old figure; a failure's sentence names each kind of

### Call 91

Command:
    for i in $(seq 85); do tail -3 /tmp/b811/retro-run.log | grep -qE "[0-9]+ (passed|failed)" && break; sleep 10; done; grep -E "^FAILED|[0-9]+ passed|[0-9]+ failed" /tmp/b811/retro-run.log | head -30
Exit: 0
Output:
    FAILED tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite
    FAILED tests/test_retro.py::test_render_report_takes_the_figures_whole - Asse...
    FAILED tests/test_retro.py::test_tests_without_figures_is_one_sentence - Asse...
    FAILED tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds
    FAILED tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured
    5 failed, 2080 passed, 2 deselected in 175.30s (0:02:55)

### Call 92

Command:
    grep -nE "^E  " /tmp/b811/retro-run.log | cut -c1-300 | head -30; grep -n "def test_the_tests_block_stays_small_however_large_the_suite\|def test_render_report_takes_the_figures_whole" -A25 tests/test_retro.py | head -70
Exit: 0
Stages: 0 0
Output:
    7499-    assert [(p.name, p.kind.name) for p in params.values()] == [
    7500-        ("template", "POSITIONAL_OR_KEYWORD"), ("figures", "POSITIONAL_OR_KEYWORD"),
    7501-        ("indicators", "KEYWORD_ONLY"), ("insights", "KEYWORD_ONLY"),
    7502-        ("experience", "KEYWORD_ONLY"),  # 190
    7503-        ("tests", "KEYWORD_ONLY"),  # 674
    7504-    ]  # fmt: skip
    7505-
    7506-
    7507-def test_every_null_scorecard_row_names_its_reason(tmp_path: Path) -> None:
    7508-    """189 R11 (2026-11-19-64): a window that closed changes, none measured and none built by the
    7509-    factory: every null row says why, never `none in the window`."""
    7510-    root = _repo(tmp_path)
    7511-    _close(root, "001-reopen-drafts", tier=1, trailers=("Sdlc-Mode: manual",))
    7512-    _close(root, "002-draft-titles", tier=2, trailers=("Sdlc-Mode: manual",))
    7513-    rows = _retro(root)["scorecard"]["rows"]
    7514-    null = {r["figure"]: r["note"] for r in rows if r["value"] is None}
    7515-    assert {"Median response, tier 1", "Questions answered per factory change",
    7516-            "Escape rate, factory", "Register entries restored"} <= set(null), null  # fmt: skip
    7517-    assert [f for f, note in null.items() if note == sdlc.retro.NONE_NOTE] == []
    7518-    assert null["Questions answered per factory change"] == "built by hand"

### Call 93

Command:
    grep -n "^def retro(\|^@_memoised\|\"tests\": _tests(home, cfg, lookback)" scripts/retro.py | grep -B1 "def retro(\|_tests(home" ; sed -n "$(grep -n '^def _memoised' scripts/retro.py | cut -d: -f1),+20p" scripts/retro.py
Exit: 0
Output:
    6504:        "tests": _tests(home, cfg, lookback),
    def _memoised(fn):
        """`fn` run under `sdlc.git_memo()` (429 R11), so one call reads each record once: worn by
        `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as
        the call starts, so a test's stand-in reaches it."""

        @functools.wraps(fn)
        def call(*args, **kwargs):
            global _HISTORY
            outer = _HISTORY is None
            if outer:
                _HISTORY = {}
            try:
                with sdlc.git_memo():
                    return fn(*args, **kwargs)
            finally:
                if outer:
                    _HISTORY = None

        return call

### Call 94

Command:
    cat > /tmp/b811/cases_out.py <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new,1)
    rep('''def _tests(home: Path, cfg: dict, lookback: tuple | None) -> dict:''','''def _tests(home: Path, cfg: dict, lookback: tuple | None, cases: list | None = None) -> dict:''')
    rep('''    recorded gates the slowest tests and the guards failed in (`_failures()`, 811 R10); and
        `cases`, the reading's test cases, which the JSON run keeps and `_lean_out()` never prints."""
        times = _times(home, cfg["retro"]["test_times"])
        cases = times.pop("cases", None)''','''    recorded gates the slowest tests and the guards failed in (`_failures()`, 811 R10). The
        reading's test cases go to `cases` when given, for the JSON run to keep (811 R7), and never
        into the block, which holds aggregates alone (674 R6)."""
        times = _times(home, cfg["retro"]["test_times"])
        read = times.pop("cases", None)
        if cases is not None and read:
            cases.extend(read)''')
    rep('''        "failures": _failures(home, cfg, cases, times.get("slowest") or []), "cases": cases,
        }  # fmt: skip''','''        "failures": _failures(home, cfg, read, times.get("slowest") or []),
        }  # fmt: skip''')
    rep('''def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
        """What the retrospective counts: everything since the last one, from history. Read-only."""''','''def retro(home: Path, cfg: dict, today: date | None = None, cases: list | None = None) -> dict:
        """What the retrospective counts: everything since the last one, from history. Read-only.
        `retro.test_times`' test cases go to `cases` when given (`_tests()`)."""''')
    rep('''        "tests": _tests(home, cfg, lookback),''','''        "tests": _tests(home, cfg, lookback, cases),''')
    rep('''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
        _keep_cases(home, counted["tests"]["cases"], date.today())''','''    cases: list[dict] = []
        counted = retro(home, cfg, cases=cases)
        _keep_tests(home, counted["tests"]["times"], date.today())
        _keep_cases(home, cases, date.today())''')
    rep('''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`,
        and never the test cases the JSON run keeps (811 R7)."""
        out["tests"] = {k: v for k, v in out["tests"].items() if k != "cases"}
    ''','''    """`retro()`'s output as `retro` prints it: each change's own numbers only with `metrics`."""
    ''')
    open(p,'w').write(s)
    EOF
    python3 /tmp/b811/cases_out.py && grep -n '"cases"' scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    384:        row = {k: ran[k] for k in ("command", "exit", "error", "truncated")} | {"cases": None}
    391:                row["cases"] = len(read["cases"])
    392:                cases += read["cases"]
    414:        "cases": [{k: c[k] for k in CASE_FIELDS} for c in cases],
    454:    read = times.pop("cases", None)
    3900:            "cases": [{k: c.get(k) for k in CASE_FIELDS} for c in cases]}  # fmt: skip
    3918:    cases = data.get("cases")
    5318:OWN_REPO_COMMANDS = ("cases", "run-cases")

### Call 95

Command:
    grep -n '"loads": \["src/b.py"\]},\|"path": False, "loads": \[\]},\|"path": True, "loads": \[\]},\|k not in ("path", "loads")\|assert "\\n" not in part.strip(), "one sentence"\|("tests", "KEYWORD_ONLY"),  # 674' tests/test_retro.py
Exit: 0
Output:
    7503:        ("tests", "KEYWORD_ONLY"),  # 674
    8199:    assert "\n" not in part.strip(), "one sentence"
    10089:         "loads": ["src/b.py"]},
    10090:        {"file": "Drafts.Saving", "seconds": 40, "share": 0.2, "path": False, "loads": []},
    10091:        {"file": "tests/test_c.py", "seconds": 30, "share": 0.15, "path": True, "loads": []},
    10107:    drifted = {k: v for k, v in out["tests"][0].items() if k not in ("path", "loads")}

### Call 96

Command:
    uv run --group dev ruff format -q scripts tests/test_retro.py tests/test_change_records.py tests/test_modules.py && uv run --group dev ruff check scripts tests/test_retro.py tests/test_change_records.py tests/test_modules.py tests/test_windows.py | tail -2; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite tests/test_retro.py::test_render_report_takes_the_figures_whole tests/test_retro.py::test_tests_without_figures_is_one_sentence tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured tests/test_retro.py::test_retro_keeps_a_reading_of_the_test_times_and_no_output 2>&1 | grep -E "^E  |^FAILED|[0-9]+ passed|[0-9]+ failed" | head
Exit: 0
Stages: 1 0 0
Output:
    Found 1 error.
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    E       TypeError: 'function' object is not iterable
    FAILED tests/test_change_records.py::test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them
    [This command modified 1 file you've previously read: tests/test_retro.py. Call Read before editing.]

### Call 97

Command:
    sed -n 448,470p scripts/retro.py; uv run --group dev ruff check scripts tests/test_retro.py tests/test_change_records.py tests/test_modules.py tests/test_windows.py 2>&1 | grep -A4 -E "^[A-Z]+[0-9]+" | head
Exit: 0
Stages: 1 0 0
Output:
            cases.extend(read)
        drifted = None
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {
            "times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted),
            "failures": _failures(home, cfg, read, times.get("slowest") or []),
        }  # fmt: skip


    def _product(
        home: Path,
        cfg: dict,
    E501 Line too long (102 > 100)
       --> tests/test_change_records.py:686:101
        |
    684 | def _survey_report(root: Path, day: str, files: tuple[tuple[str, float, float], ...]) -> None:
    685 |     lines = [f"# Retrospective {day}", "", "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |",

### Call 98

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    read = times.pop("cases", None)
        if cases is not None and read:
            cases.extend(read)'''
    new='''    named = times.pop("cases", None)
        if cases is not None and named:
            cases.extend(named)'''
    assert old in s; s=s.replace(old,new,1)
    old='''        "failures": _failures(home, cfg, read, times.get("slowest") or []),'''
    new='''        "failures": _failures(home, cfg, named, times.get("slowest") or []),'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    sed -n 684,692p tests/test_change_records.py
Exit: 0
Output:
    def _survey_report(root: Path, day: str, files: tuple[tuple[str, float, float], ...]) -> None:
        lines = [f"# Retrospective {day}", "", "| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |",
                 "|---|---|---|---|", "| Cases | 100 | — | — |", "| Seconds | 200 | — | — |"]  # fmt: skip
        for name, seconds, share in files:
            lines += [
                f"| Seconds: {name} | {seconds} | — | — |",
                f"| Share: {name} | {share} | — | — |",
            ]
        path = root / ".sdlc" / "retros" / f"{day}.md"

### Call 99

Command:
    uv run --group dev ruff format -q scripts tests/test_change_records.py && uv run --group dev ruff check scripts tests/test_retro.py tests/test_change_records.py tests/test_modules.py tests/test_windows.py | tail -1; uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite tests/test_retro.py::test_render_report_takes_the_figures_whole tests/test_retro.py::test_tests_without_figures_is_one_sentence tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured tests/test_retro.py::test_retro_keeps_a_reading_of_the_test_times_and_no_output 2>&1 | grep -E "^E  |^FAILED|[0-9]+ passed|[0-9]+ failed" | head
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    34 passed in 9.85s

### Call 100

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_a_guard_names_a_case_by_its_id_or_the_start_of_it 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 2.42s

### Call 101

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_each_row_is_what_the_readers_give "tests/test_change_records.py::test_a_query_that_would_write_or_reach_out_is_refused" tests/test_change_records.py::test_a_long_answer_shows_the_first_rows_and_counts_the_rest tests/test_change_records.py::test_a_failed_attempt_names_the_cases_on_its_lines tests/test_modules.py::test_change_records_is_pure_and_loaded_by_retro_alone 2>&1 | grep -E "^E  +(Assert|assert)|^FAILED|^E       [A-Z][a-z]+Error|[0-9]+ passed|[0-9]+ failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [('001-reopen... 'PASS', ...)] == [('001-reopen... 'PASS', ...)]
    E       AssertionError: {'columns': [], 'rows': [], 'more': 0}
    E       assert None
    E       AssertionError: (201, 0)
    E       assert (201 == 200)
    E       AssertionError: the module runs no process
    E       assert 'subprocess' not in {'ATTEMPT_COLUMNS', 'CHANGE_COLUMNS', 'HAND_KIND', 'Path', 'RECORD_NUMBER_RE', 'ROWS_SHOWN', ...}
    FAILED tests/test_change_records.py::test_each_row_is_what_the_readers_give
    FAILED tests/test_change_records.py::test_a_query_that_would_write_or_reach_out_is_refused[attach 'x' as y]
    FAILED tests/test_change_records.py::test_a_long_answer_shows_the_first_rows_and_counts_the_rest
    FAILED tests/test_modules.py::test_change_records_is_pure_and_loaded_by_retro_alone
    4 failed, 9 passed in 1.07s

### Call 102

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_a_failed_attempt_names_the_cases_on_its_lines 2>&1 | grep -E "^E  +(Assert|assert)|^FAILED|[0-9]+ passed|[0-9]+ failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: test_z[1] is its own
    E       assert [{'test': 'te...t_drafts.py'}] == []
    FAILED tests/test_change_records.py::test_a_failed_attempt_names_the_cases_on_its_lines
    1 failed in 0.15s

### Call 103

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_modules.py::test_change_records_is_pure_and_loaded_by_retro_alone 2>&1 | tail -1; git diff --stat scripts/change_records.py; git status --short scripts
Exit: 0
Output:
    29 passed in 6.84s
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
    ?? scripts/change_records.py

### Call 104

Command:
    grep -n '        os.replace(tmp, path)$\|    _keep_cases(home, cases, date.today())\|out.append({"change": row | {"name": f"{label}:{n}", "host": label},\|    return test == entry or test.startswith\|"ORDER BY c.close_at DESC, g.id DESC LIMIT 1",\|    if cases is None or kept_day != day.isoformat():\|        lines.append(SURVEY_FAILURES_LINE)\|    if not cfg\["retro"\]\["test_times"\]:\|    if not values\["models"\]:\|"These are minimums: a failure fixed' scripts/retro.py scripts/change_records.py
Exit: 0
Output:
    scripts/retro.py:2916:    if not values["models"]:
    scripts/retro.py:3772:        os.replace(tmp, path)
    scripts/retro.py:3803:    if not cfg["retro"]["test_times"]:
    scripts/retro.py:3870:    "These are minimums: a failure fixed before a gate, or found outside one, leaves no record, a "
    scripts/retro.py:3904:        os.replace(tmp, path)
    scripts/retro.py:3983:        out.append({"change": row | {"name": f"{label}:{n}", "host": label},
    scripts/retro.py:4002:    return test == entry or test.startswith(f"{entry}::") or test.startswith(f"{entry}[")
    scripts/retro.py:4012:    if not cfg["retro"]["test_times"]:
    scripts/retro.py:4041:    if not cfg["retro"]["test_times"]:
    scripts/retro.py:4044:    if cases is None or kept_day != day.isoformat():
    scripts/retro.py:4108:        os.replace(tmp, path)
    scripts/retro.py:8564:    _keep_cases(home, cases, date.today())
    scripts/retro.py:8992:        lines.append(SURVEY_FAILURES_LINE)
    scripts/change_records.py:202:            "ORDER BY c.close_at DESC, g.id DESC LIMIT 1",

### Call 105

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py -k "rebuilds or keeps_the_cases or another_repo or guard_names or gates_it_failed or never_list or role_models or each_state or survey_shows or nothing_recorded" 2>&1 | grep -E "^E  +(Assert|assert)|^FAILED|^E       [A-Z][a-z]+Error|[0-9]+ passed|[0-9]+ failed" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       assert [{'test': 'te...': None, ...}] == [{'test': 'te...': None, ...}]
    E               AssertionError: ('quiet', "These are quiet minimums: a failure fixed before a gate, or found outside one, leaves no record, a gate kee...nd a test another test's output names is counted too. A test with no recorded failure m
    E               assert 'quiet' not in 'these are q...ng mistakes.'
    E       AssertionError: assert {'claude': se...lugin': set()} == {'claude': se...lugin': set()}
    E       assert not True
    E       AssertionError: assert {'failed': 2,...'models': []}} == {'failed': 2,...s': ['opus']}}
    E       AssertionError: assert 'none' == 'unset'
    E       AssertionError: [['001-quokka-unique-slug', 'host-1', '2', 'factory', None, None]]
    E       assert [['001-quokka..., None, None]] == [['host-1:1',..., None, None]]
    FAILED tests/test_change_records.py::test_records_rebuilds_its_file_in_the_git_common_dir
    FAILED tests/test_change_records.py::test_the_json_run_keeps_the_cases_and_a_failed_reading_leaves_them
    FAILED tests/test_change_records.py::test_a_guard_names_a_case_by_its_id_or_the_start_of_it
    FAILED tests/test_change_records.py::test_each_slow_test_and_guard_shows_the_gates_it_failed_in
    FAILED tests/test_change_records.py::test_the_figures_never_list_the_tests_that_never_failed
    FAILED tests/test_change_records.py::test_a_change_before_the_runtime_line_gives_its_role_models
    FAILED tests/test_change_records.py::test_the_report_renders_the_failures_in_each_state
    FAILED tests/test_change_records.py::test_the_survey_shows_each_test_file_s_recorded_failures
    FAILED tests/test_change_records.py::test_a_repo_with_nothing_recorded_answers_plainly
    FAILED tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone
    10 failed, 18 deselected in 4.61s

### Call 106

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_the_survey_shows_each_test_file_s_recorded_failures 2>&1 | grep -E "^E  +(Assert|assert)|^FAILED|[0-9]+ passed|[0-9]+ failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Failures are from gate records alone, a minimum: one fixed before a gate left no record' in 'Report: .sdlc/retros/2026-10-20.md, 2026-10-20, 4 days old\nTest files, by seconds:\n- tests/test_drafts.py: 15 s,
    FAILED tests/test_change_records.py::test_the_survey_shows_each_test_file_s_recorded_failures
    1 failed in 1.77s

### Call 107

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_windows.py 2>&1 | grep -E "^E  +(Assert|assert)|^FAILED|[0-9]+ passed|[0-9]+ failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: retro.py: a text write without newline= at [3903]
    E       assert [3903] == []
    FAILED tests/test_windows.py::test_every_file_written_is_lf[retro.py] - Asser...
    1 failed, 458 passed in 5.36s

### Call 108

Command:
    git diff --stat && uv run --group dev ruff format --check -q scripts tests && uv run --group dev ruff check -q scripts tests && uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_windows.py tests/test_modules.py::test_change_records_is_pure_and_loaded_by_retro_alone 2>&1 | tail -1
Exit: 1
Stages: 1
Output:
     docs/REFERENCE.md      |  63 +++++-
     scripts/retro.py       | 517 +++++++++++++++++++++++++++++++++++++++++++++----
     scripts/run_records.py |  14 +-
     scripts/sdlc.py        |  20 +-
     skills/retro/SKILL.md  |   7 +-
     skills/survey/SKILL.md |   7 +-
     tests/test_modules.py  |  51 +++++
     tests/test_retro.py    |  15 +-
     tests/test_windows.py  |   1 +
     11 files changed, 641 insertions(+), 58 deletions(-)
    unformatted: File would be reformatted
       --> tests/test_change_records.py:512:49
        |
    511 |     cfg, warnings, _ = sdlc.load_config(root)
        -     assert cfg["retro"]["guards"] == [] and any("retro.guards must be a list of test ids" in w for w in warnings)
    512 +     assert cfg["retro"]["guards"] == [] and any(
    513 +         "retro.guards must be a list of test ids" in w for w in warnings
    514 +     )
    515 |     guards = sdlc.retro._guards
        |

### Call 109

Command:
    uv run --group dev ruff format -q tests/test_change_records.py && uv run --group dev ruff check -q scripts tests && uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_windows.py tests/test_modules.py::test_change_records_is_pure_and_loaded_by_retro_alone 2>&1 | tail -1; grep -c "quiet\|startswith(entry)$\|fetchmany(limit + 1)\|ASC, g.id" scripts/retro.py scripts/change_records.py
Exit: 0
Output:
    488 passed in 12.24s
    scripts/retro.py:4
    scripts/change_records.py:0
    [This command modified 1 file you've previously read: tests/test_change_records.py. Call Read before editing.]

### Call 110

Command:
    grep -n "quiet\|startswith(entry)$\|fetchmany(limit + 1)\|ASC, g.id" scripts/retro.py | cut -c1-160
Exit: 0
Stages: 0 0
Output:
    7331:        # A section that no longer parses is said, never quietly one finding fewer.
    7457:                 "-c", "maintenance.auto=false", "fetch", "--quiet", "--no-tags",
    8530:    quiet = {**cfg, "retro": {**cfg["retro"], **{k: [] for k in HOST_COMMANDS}}}
    8531:    out = _lean_out(retro(home, quiet, today), metrics=False)

### Call 111

Command:
    git grep -n "survey-report" -- README.md docs AGENTS.md plugins/factory/README.md | cut -c1-180; echo ---; git grep -n "sdlc-retro-tests.json\|TESTS_READING" -- README.md docs AGENTS.md plugins/factory/README.md scripts/*.py | cut -c1-200; echo ---; git grep -n "test_paths" -- README.md docs AGENTS.md | cut -c1-160; echo ---; git grep -n "indicators.py\b" -- AGENTS.md docs/CONTRIBUTING.md README.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    docs/PROCESS.md:98:  retro --> survey["/sdlc:survey<br/>calls: config, survey, survey-report<br/>when tests are due: Explore agents read the costliest tests and the code they pay f
    docs/REFERENCE.md:3714:are; a bare path is taken the same way, joined to any `--paths` names. `survey-report` makes `.sdlc/reports/`, ignoring itself, and prints a fresh
    ---
    docs/REFERENCE.md:3203:(`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
    scripts/retro.py:3725:TESTS_READING = "sdlc-retro-tests.json"
    scripts/retro.py:3753:    return where / TESTS_READING if where else None
    scripts/retro.py:3757:    """Keep `_times()`'s reading as `TESTS_READING` for `day` (674 R6): its state, counts, files
    scripts/retro.py:3769:    tmp = path.with_name(f"{TESTS_READING}.{os.getpid()}.tmp")
    scripts/retro.py:3854:# apart from `TESTS_READING`, which holds aggregates alone; a write with no WAIT, state like the
    ---
    docs/REFERENCE.md:95:test_paths = ["checks/"]                    # optional: the paths that are tests, replacing the conventions; `dir/` prefixes or globs
    docs/REFERENCE.md:3142:`.txt` or sits under `docs/`; code otherwise. `retro.test_paths` and `retro.doc_paths` replace
    ---
    docs/CONTRIBUTING.md:587:| `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output; pure, as `metrics.py` is |

### Call 112

Command:
    git grep -n "in the git common dir" -- docs/REFERENCE.md README.md docs/CONTRIBUTING.md | cut -c1-200 | head -20; echo ---; git grep -n "its commands" scripts/retro.py | head -3; git grep -n "READ_ONLY\b" -- docs/REFERENCE.md | cut -c1-200 | head -5
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:193:  `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
    docs/REFERENCE.md:455:`sdlc-pull-requests.json` in the git common dir, in no checkout. The board writes nothing: it uses
    docs/REFERENCE.md:476:`sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    docs/REFERENCE.md:668:ref. A register move (`/sdlc:setup register`) goes the same way, on `sdlc-register-<hex>`. How far each got is in `sdlc-records.json` in the git common dir, and `/sdlc:status` sa
    docs/REFERENCE.md:774:  head, into `sdlc-review/<n>/` in the git common dir. Nothing is checked out, no branch, index or
    docs/REFERENCE.md:793:marker in its body. `sdlc-reviews.json` in the git common dir records each, so a second run on the
    docs/REFERENCE.md:875:`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    docs/REFERENCE.md:1541:`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir, once every write is done; only that
    docs/REFERENCE.md:1635:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending` and
    docs/REFERENCE.md:1971:`gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
    docs/REFERENCE.md:2201:builds them on its branch behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
    docs/REFERENCE.md:2596:is cached in `sdlc-ci.json` in the git common dir, in no checkout: `status` reads again at most
    docs/REFERENCE.md:2603:words to `sdlc-upstream-input.md` in the git common dir, `upstream --render` builds the issue
    docs/REFERENCE.md:2613:key, and records it in `sdlc-upstream.json` in the git common dir, so a rerun never files it
    docs/REFERENCE.md:3202:`sdlc.py retro`'s JSON run also keeps that reading in the git common dir
    ---
    scripts/retro.py:9:the report's path, for `/sdlc:survey`), `hosts` and `harness` are its commands. The tests
    scripts/retro.py:230:    their branch applies, are its `branches`, and its commands are counted across them all. And
    scripts/retro.py:5589:# Each key's readers and when its commands read it, by the plugin's folder, whether the factory
    docs/REFERENCE.md:3750:neither `READ_ONLY` nor a setup's allow list, and no skill runs it: the harness asks each time.

### Call 113

Command:
    git grep -nE "[0-9]+ (commands|subcommands|config keys|keys)\b" -- README.md docs AGENTS.md | cut -c1-160 | head; git grep -n "help_order\|HELP_ORDER" -- docs README.md | head -3
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 114

Command:
    uv run --group dev ruff format -q scripts tests && uv run --group dev ruff check -q scripts tests && uv run --quiet --script scripts/sdlc.py vet 811 2>&1 | tail -15
Exit: 0
Stages: 2 0
Output:
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,pull-base,resolve,close,
                   ...
    sdlc.py: error: unrecognized arguments: 811

### Call 115

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -B2 -A8 "811" | head -30
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 116

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 811 > /tmp/b811/check.log 2>&1; echo "exit $?"; tail -25 /tmp/b811/check.log
Exit: 0
Output:
    remote-gate-time 12.520 tests/test_proposal_lifecycle.py
    remote-gate-time 99.172 tests/test_pull_request.py
    remote-gate-time 4.495 tests/test_register_move.py
    remote-gate-time 4.363 tests/test_registry.py
    remote-gate-time 9.098 tests/test_release.py
    remote-gate-time 11.762 tests/test_round_gate.py
    remote-gate-time 0.047 tests/test_run_records.py
    remote-gate-time 0.453 tests/test_ship_ledger.py
    remote-gate-time 0.741 tests/test_short_questions.py
    remote-gate-time 0.244 tests/test_spawn_git.py
    remote-gate-time 15.373 tests/test_stage_lifecycle.py
    remote-gate-time 1.828 tests/test_stalled.py
    remote-gate-time 0.890 tests/test_suite_cost.py
    remote-gate-time 6.034 tests/test_trial.py
    remote-gate-time 1.593 tests/test_tune.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_config_resolution.py::test_retro_after_releases_is_a_whole_number - AssertionError: assert {'after_relea...mes': [], ...} == {'after_relea...mes': [], ...}
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sd
    Remote gate red (red at gate (3): pytest, gate (4): pytest): run 53065703314

### Call 117

Command:
    grep -n "def test_retro_after_releases_is_a_whole_number" -A14 tests/test_config_resolution.py; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -30
Exit: 0
Stages: 0 0
Output:
          "what": "config",
          "where": "retro.guards",
          "class": "new",
          "default": [],
          "detail": "new since 2.4.0; docs/REFERENCE.md says what it does"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/811-query-change-records/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/811-query-change-records/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",

### Call 118

Command:
    grep -n "def test_this_repos_setup_record_is_current" -A20 tests/test_defaults.py | head -25; git diff --stat .sdlc/setup.json
Exit: 0
Output:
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
    417-
    418-def test_drift_lines_name_each_fix() -> None:
    419-    unknown = {"what": "config", "where": "commands.foo", "class": "unknown", "detail": "unread"}
    420-    retired = {"what": "config", "where": "metrics.x", "detail": "retired", "fix": "Delete it."}

### Call 119

Command:
    grep -n "def cmd_record\b\|def cmd_record(" -A20 scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    16930-    """Write `.sdlc/setup.json`: this plugin's version, its config keys, and a hash of each block
    16931-    of each default behind a host doc, as of now. Writes nothing else. Setup runs it after every
    16932-    write, so the next drift compares against what the host was last offered.
    16933-
    16934-    The process and review docs hold only the host's answers to the guide: each gets
    16935-    `layout: answers` and a hash of the whole guide, so drift can say when the guide changed,
    16936-    and no block hashes, since nothing of the guide's is in it."""
    16937-    if not (root / HOST_DIR / "config.toml").is_file():
    16938-        print(f"⚠  no {HOST_DIR}/config.toml: run /sdlc:setup first", file=sys.stderr)
    16939-        return 1
    16940-    bad = [p for p in created if Path(p).is_absolute() or ".." in Path(p).parts]
    16941-    if bad:
    16942-        print(f"⚠  --created takes paths inside the repo: {', '.join(bad)}", file=sys.stderr)
    16943-        return 1
    16944-    cfg = load_config(root)[0]
    16945-    before = read_manifest(root)[0] or {}
    16946-    docs = {}
    16947-    for key in HOST_DOCS:
    16948-        rel = cfg["docs"][key]
    16949-        if not rel or not (root / rel).is_file():

### Call 120

Command:
    uv run --quiet --script scripts/sdlc.py record; git status --short .sdlc/setup.json; git diff .sdlc/setup.json | head -30; uv run --group dev pytest -q -p no:xdist tests/test_defaults.py::test_this_repos_setup_record_is_current tests/test_config_resolution.py::test_retro_after_releases_is_a_whole_number 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index a5bc80eb..9a8c0f7b 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -1,5 +1,5 @@
     {
    -  "version": "2.4.0",
    +  "version": "2.5.0",
       "config_keys": [
         "archive.command",
         "archive.target",
    @@ -62,6 +62,7 @@
         "retro.after_releases",
         "retro.doc_paths",
         "retro.evidence",
    +    "retro.guards",
         "retro.indicators",
         "retro.test_paths",
         "retro.test_times",
    2 passed in 0.30s

### Call 121

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 811 > /tmp/b811/check2.log 2>&1; echo "exit $?"; grep -E "FAILED|passed|failed|green|red|Remote gate|error" /tmp/b811/check2.log | tail -15
Exit: 0
Stages: 0 0
Output:
    exit 0
    8 passed, 785 deselected in 1.58s
    Remote gate run 53066548357 dispatched
    Remote gate passed: run 53066548357
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

## Run 2

Session: 87c9cbfc-e15f-487d-84dd-19c336cd96f2
Task: fix

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py checks 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['warnings'], d['problems'])"; uv run --quiet --script scripts/sdlc.py accept 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"; grep -czE 'READ_ONLY = \([^)]*"groom"' scripts/sdlc.py
Exit: 0
Output:
    [] []
    False [('The readers are reused', True), ('Records asks first', False), ('The docs name it', True)]
    0

### Call 2

Command:
    grep -n "READ_ONLY = (" scripts/sdlc.py; grep -czE 'READ_ONLY = \(' scripts/sdlc.py; grep -czE 'READ_ONLY = \([^)]*status' scripts/sdlc.py; grep --version | head -1
Exit: 0
Stages: 0 0
Output:
    16356:READ_ONLY = (
    1
    0
    ugrep 7.8.4 aarch64-apple-macosx +neon/AArch64; -P:pcre2jit; -z:zlib,bzip2,zstd,brotli,7z,tar/pax/cpio/zip

### Call 3

Command:
    sh -c 'command -v grep; grep -czE "READ_ONLY = \([^)]*\"groom\"" scripts/sdlc.py; grep -czE "READ_ONLY = \([^)]*\"records\"" scripts/sdlc.py; grep -czE "READ_ONLY = \([^)]*\"status\"" scripts/sdlc.py'
Exit: 1
Output:
    /usr/bin/grep
    0
    0
    0

### Call 4

Command:
    sh -c 'grep -czE "READ_ONLY = \(" scripts/sdlc.py; grep -czE "READ_ONLY = \([[:space:]]+\"status\"" scripts/sdlc.py; grep -czE "READ_ONLY = \([^)]{0,400}\"groom\"" scripts/sdlc.py; grep -czE "xx[^)]*yy" /dev/null; printf "a\nb)" | grep -czE "a[^)]*b"'; sed -n 16356,16360p scripts/sdlc.py
Exit: 0
Output:
    1
    1
    grep: maximum repetition exceeds 255
    0
    0
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
        "tune", "groom",
    )  # fmt: skip

### Call 5

Command:
    sh -c 'printf "a\nb)" | grep -czE "a([^)]|[[:space:]])*b"; grep -czE "READ_ONLY = \(([^)]|[[:space:]])*\"groom\"" scripts/sdlc.py; grep -czE "READ_ONLY = \(([^)]|[[:space:]])*\"status\"" scripts/sdlc.py; grep -czE "READ_ONLY = \(([^)]|[[:space:]])*\"records\"" scripts/sdlc.py; grep -czE "READ_ONLY = \(([^)]|[[:space:]])*\"survey\"" scripts/sdlc.py'
Exit: 1
Output:
    1
    1
    1
    0
    0

### Call 6

Command:
    mkdir -p /tmp/b811/ro && cd <path-to-clone>/.claude/worktrees/811-query-change-records && python3 -c "
    s=open('scripts/sdlc.py').read(); open('/tmp/b811/ro/sdlc.py','w').write(s.replace('\"tune\", \"groom\",\n)', '\"tune\", \"groom\", \"records\",\n)',1))" && sh -c 'grep -czE "READ_ONLY = \(([^)]|[[:space:]])*\"records\"" /tmp/b811/ro/sdlc.py'
Exit: 0
Output:
    1

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py checks 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['warnings'], d['problems'])"; uv run --quiet --script scripts/sdlc.py accept 811 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"; git status --short | grep -v "^?? .sdlc/work" 
Exit: 0
Stages: 0 0
Output:
    [] []
    True [('The readers are reused', True), ('Records asks first', True), ('The docs name it', True)]
     M .sdlc/setup.json
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M skills/survey/SKILL.md
     M tests/test_config_resolution.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? scripts/change_records.py
    ?? tests/test_change_records.py

