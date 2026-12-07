# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e38e837f-9944-4c44-8081-11bb283bcb6a
Task: build

### Call 1

Command:
    ls .sdlc/work/299-module-tidy-up && cat .sdlc/work/299-module-tidy-up/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `specifying()` and the two cache writers share a helper each, with no change in what they write.
    - The suite passes, and any rule the newly covered scripts break is fixed, not exempted.

    ## Approach

    Nits taken in: 2026-12-07-19, 2026-11-20-13, 2026-11-22-3.

    - Add the four scripts to `SCRIPTS` and a test that globs both script folders against it; fix
      whatever the Windows rules then find in them.
    - Add `evidence.py` and `parking.py` to `FILES`.
    - Strip control characters in both `read_park()` copies the same way, keeping the pinned copies
      equal (`tests/test_modules.py`), with a test feeding an ESC.
    - Reword the docstrings, the comment and AGENTS.md's sentence; no behaviour moves.
    - Factor the read-text-if-file helper inside `factory_records.py`, and one UTC-stamp helper in
      `sdlc.py` used by both caches.
    - **Moves O6:** the factory's modules are held to the same checks as the code they came from.
    ?? .sdlc/work/299-module-tidy-up/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    ls scripts scripts/trackers plugins/factory/scripts && grep -n "SCRIPTS" -A25 tests/test_windows.py | head -80 && grep -n "FILES" -A15 .sdlc/function-heat.py | head -30
Exit: 0
Output:
    37-    "plugins/factory/scripts/landing.py",
    38-]
    39-TOP = 15
    40-DEFAULT_BASE = "main"
    41-RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
    42-# A `--line-porcelain` header: the commit, its line in that commit, and the line in the file.
    43-HEADER_RE = re.compile(r"^([0-9a-f]{40}) \d+ (\d+)")
    44-
    45-
    46-def _git(root: Path, *args: str) -> str | None:
    47-    """stdout of a git command run in `root`, or None when it fails."""
    48-    try:
    --
    169:    files = argv or FILES
    170-    print(rows(heat(root, base, files)))
    171-    return 0
    172-
    173-
    174-if __name__ == "__main__":
    175-    sys.exit(main(sys.argv[1:]))

### Call 3

Command:
    grep -rn "function-heat\|function_heat" tests | head; sed -n 1,32p .sdlc/function-heat.py; sed -n 1,23p tests/test_windows.py; grep -n "^def test\|import\b" tests/test_windows.py | head -60
Exit: 0
Output:
    135:def test_a_lock_that_fails_for_another_reason_raises_rather_than_waits(
    153:def test_the_lock_is_a_file_in_the_git_dir_that_git_status_never_shows(tmp_path: Path) -> None:
    166:def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
    199:def test_every_text_subprocess_names_its_encoding(script: Path) -> None:
    210:def test_no_shell_true_anywhere(script: Path) -> None:
    233:def test_every_file_written_is_lf(script: Path) -> None:
    239:def test_a_write_mode_open_without_newline_is_caught() -> None:
    307:def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    314:def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
    336:def test_every_factory_module_is_a_windows_script() -> None:
    341:def test_no_script_imports_a_one_platform_module_at_the_top() -> None:
    342:    """R1: `fcntl` and `msvcrt` exist on one platform each, so only a branch may import them."""
    354:def test_the_shell_is_bin_sh_here_and_git_s_sh_on_windows(monkeypatch) -> None:
    366:def test_evidence_with_no_sh_is_a_row_saying_so(tmp_path: Path, monkeypatch) -> None:
    384:def test_the_command_tracker_s_shell_is_sdlc_s() -> None:
    385:    """R7: `trackers/command.py` can't import `sdlc.py`, so it keeps a copy, pinned here."""
    390:def test_the_factory_s_shell_is_sdlc_s() -> None:
    397:def test_the_factory_s_streams_are_sdlc_s() -> None:
    398:    """Nit 2026-11-04-14: the factory's cached copy has no `sdlc.py` to import, so it keeps a copy
    404:def test_paths_shown_are_posix(tmp_path: Path) -> None:

### Call 4

Command:
    sed -n 330,353p tests/test_windows.py; sed -n 1,40p tests/test_function_heat.py
Exit: 0
Output:
    heat = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(heat)

    _retro_spec = importlib.util.spec_from_file_location(
        "sdlc_retro_heat_test", ROOT / "scripts" / "retro.py"
    )
    retro = importlib.util.module_from_spec(_retro_spec)
    _retro_spec.loader.exec_module(retro)

    pytestmark = pytest.mark.portable

    ONE = """\
    def small():
        return 1


    def big(x):
        y = x
        y += 1
        return y

### Call 5

Command:
    grep -n "def read_park\|def capped_park\|def specifying\|parking.py\|factory.py" scripts/factory_records.py | head -40; grep -n "_park_deadline_at\|def _write_ci_cache\|UPDATE_CACHE\|strftime\|isoformat" scripts/sdlc.py | head -40; grep -n "def read_park" -A40 plugins/factory/scripts/parking.py
Exit: 0
Output:
    197-    return out
    198-
    199-
    200-def capped_park(park: dict, cfg: dict) -> dict:
    201-    """`park` with its deadline cut to `SINCE` plus the base branch's `[park] deadline`, whatever
    202-    the file says (R8), and its retry to that deadline."""
    203-    cap = factory._stamp_time(park["since"]) + timedelta(minutes=cfg["park"]["deadline"])
    204-    deadline = min(factory._stamp_time(park["deadline"]), cap)
    205-    retry = min(factory._stamp_time(park["retry"]), deadline)
    206-    return {**park, "deadline": factory._stamp_of(deadline), "retry": factory._stamp_of(retry)}
    207-
    208-
    209-def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    210-    """The change's park as it stands, for `start` and `park`: its fields with the deadline cut
    211-    to the base branch's (`capped_park()`), whether it is `expired` at `now`, and whether the
    212-    records ledger `vouched` for it; None without a record or for one that won't read."""
    213-    path = folder / factory.PARKED
    214-    try:
    215-        park = read_park(path.read_text(encoding="utf-8"))
    216-    except (OSError, UnicodeDecodeError):

### Call 6

Command:
    sed -n 140,160p scripts/factory_records.py; sed -n 236,300p scripts/factory_records.py; sed -n 425,455p scripts/factory_records.py; sed -n 3305,3335p scripts/sdlc.py; grep -n "read_park\|capped_park\|parking" tests/test_modules.py | head -20
Exit: 0
Output:
    27:PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"
    178:    "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
    246:        "parking",
    250:        id="parking",
    316:        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
    417:def test_the_park_and_readiness_live_in_parking() -> None:
    418:    """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
    423:def test_parking_defines_no_constant() -> None:
    454:def test_the_parking_docstring_holds_the_rules() -> None:
    460:    assert not missing, f"parking.py's docstring lacks {missing}"
    463:def test_the_docs_point_to_the_parking_module() -> None:
    464:    """293 R12: the factory README and AGENTS.md name `parking.py` and `child_env()`, and leave
    469:        assert "parking.py" in text, f"{path.name} doesn't name parking.py"
    472:        assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    563:    assert factory.parking.factory.__dict__ is vars(factory)
    589:        pytest.param(PARKING_PY, "factory", id="parking"),
    767:    "NOTE_RE", "read_park", "park",
    769:    "capped_park",
    1181:    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    1184:    assert records.read_park(text) == factory.parking.read_park(text)

### Call 7

Command:
    sed -n 1160,1215p tests/test_modules.py; grep -rn "control\|\\\\x1b\|_printable\|def _clean\|def sanitize\|isprintable" scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
        """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
        the base branch's `[park] deadline`."""
        records = _load("factory_records_cap", RECORDS_PY)
        factory = _load("factory_cap_theirs", FACTORY_PY)
        for text in PARK_RECORDS:
            park = records.read_park(text)
            if park is None:
                continue
            for deadline in ("2026-11-21T15:10:00Z", "2026-11-21T16:00:00Z", "2999-01-01T00:00:00Z"):
                given = {**park, "deadline": deadline}
                ours = records.capped_park(given, minutes)
                theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
                assert ours == theirs, given


    @pytest.mark.parametrize("text", GATE_RECORDS)
    def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    plugins/factory/scripts/parking.py:7:counting; each is made one line, every C0 and C1 control character dropped, its paths marked as
    plugins/factory/scripts/parking.py:101:    with every C0 and C1 control character dropped (it reaches a terminal, 229), marked
    plugins/factory/scripts/factory.py:4820:# What a busy line drops once its whitespace is folded: every C0 and C1 control character.

### Call 8

Command:
    sed -n 1,30p plugins/factory/scripts/parking.py; sed -n 95,130p plugins/factory/scripts/parking.py; sed -n 4815,4825p plugins/factory/scripts/factory.py; grep -n "CONTROL\|_CTRL\|\\\\x00-\|\\\\x7f" scripts/sdlc.py scripts/factory_records.py scripts/board.py | head
Exit: 0
Output:
    def _until(text: str | None, now: datetime) -> datetime | None:
        """A host's `UNTIL` as a time: a UTC stamp, or whole minutes from `now`; None for anything
        else."""
        if not text:
            return None
        if factory.UNTIL_RE.match(text):
            return factory._stamp_time(text)
        if text.isdigit() and len(text) <= 6:
            return now + timedelta(minutes=int(text))
    NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
    # What a busy host prints (R3), each line optional, the last of each counting: `UNTIL` is a UTC
    # time or whole minutes from now, and sets only the next retry, never the deadline.
    BUSY_RE = re.compile(r"^SDLC-BUSY-(RESOURCE|HOLDER|UNTIL):[ \t]*(.*?)[ \t\r]*$", re.M)
    BUSY_CUT = 200
    # What a busy line drops once its whitespace is folded: every C0 and C1 control character.
    CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    UNTIL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    # What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
    SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}

### Call 9

Command:
    sed -n 740,830p tests/test_modules.py; grep -n '\["notes"\]\|park\[.notes\|"notes"' scripts/sdlc.py scripts/board.py scripts/board.html | head
Exit: 0
Output:
    # R5: the factory's records by name. Kept here, so the module can't loosen it.
    RECORD_FILES = (
        "decision.md", "decisions.md", "stopped.md", "step.md", "verified.md", "costs.jsonl",
        "land-times.jsonl", "gate.md", "round-", ".sessions", "ejections.jsonl", "land-train.md",
        "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    )  # fmt: skip


    def _loads_of(tree: ast.AST, name: str) -> list[int]:
        """The lines of every `spec_from_file_location` call naming `name` in a constant."""
        return [
    scripts/sdlc.py:2665:        "notes": _shown(path / "notes.md", root),
    scripts/sdlc.py:7046:        "notes": "",
    scripts/sdlc.py:7097:        report["notes"] = release_notes(u["changes"], ids_mode(home, cfg) == "github")
    scripts/sdlc.py:7109:    tag, notes = report["tag"], report["notes"]
    scripts/sdlc.py:7208:        err = _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, tag)
    scripts/sdlc.py:7298:        home, "notes", "--ref", NOTES_REF, "merge", "-q", "-s", "cat_sort_uniq", NOTES_MIRROR
    scripts/sdlc.py:7402:        report["prepared"] = _git(home, "notes", "--ref", PREPARED_REF, "show", tag)
    scripts/sdlc.py:7429:        return "published" in (_git(home, "notes", "--ref", NOTES_REF, "show", tag) or "")
    scripts/sdlc.py:7442:        return _git_err(home, "notes", "--ref", NOTES_REF, "add", "-f", "-m", "published", tag)

### Call 10

Command:
    grep -n "^def test" tests/test_modules.py | sed -n 1,200p | head -80; grep -n "RECORD_NAMES\|def test_.*copies.*equal\|\.pattern ==" tests/test_modules.py | head
Exit: 0
Output:
    1099:def test_the_park_records_names_stay_pinned() -> None:
    1136:def test_sub_lines_is_the_factorys(lines) -> None:
    1144:def test_reconsider_section_is_the_factorys(text) -> None:
    1180:def test_both_park_readers_read_a_record_alike(text) -> None:
    1187:def test_park_records_read_back_what_the_factory_writes() -> None:
    1198:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1215:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    1229:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    1240:def test_spec_sessions_is_the_spec_writers_file() -> None:
    1250:def test_look_seen_is_the_decide_skills_answer() -> None:
    1270:def test_preview_cut_is_a_pinned_copy() -> None:
    1278:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    1303:def test_the_exit_rule_is_one_rule() -> None:
    1335:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1367:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    1395:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    1442:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    738:RECORD_NAMES = {
    943:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    945:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))

### Call 11

Command:
    sed -n 1080,1110p tests/test_modules.py
Exit: 0
Output:
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
        assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"


    def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of the pin."""
        records = _load("factory_records_park_pins", RECORDS_PY)
        factory = _load("factory_park_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
                "ATTEMPTS_RE", "NOTE_RE"}  # fmt: skip

### Call 12

Command:
    sed -n 10815,10845p scripts/sdlc.py; sed -n 11005,11030p scripts/sdlc.py; grep -n "_write_ci_cache\|_write_update_cache\|def _cache" tests/*.py | head
Exit: 0
Output:
        data = {"branch": branch, "sha": sha, "checked": checked, "reading": reading}
        with suppress(OSError):
            tmp = path.with_name(f"{CI_CACHE}.{os.getpid()}.tmp")
            tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
            os.replace(tmp, path)


    def base_ci(home: Path, cfg: dict, max_age: float) -> dict:
        """CI on the base branch's tip: `{"state", "branch", "sha", "runs", "failed", "url", "why"}`,
        `failed` the red runs' names and `url` the first one's. A reading under `max_age` seconds old
        for the same tip comes from `CI_CACHE`; else the tracker's `ci()` is called, given
        `CI_TIMEOUT`, and its reading cached. `unknown`, with why, and nothing called, without a base
        branch, its tracking ref, a tracker, a tracker that reads CI, or one that can run here. A
        tracker that raises is `unknown` too, and nothing is cached for it."""
        trunk, remote = cfg["git"]["base"], cfg["release"]["remote"]
        out = {"state": "unknown", "branch": trunk, "sha": None, "runs": [], "failed": [],
               "url": None, "why": None}  # fmt: skip
        if not trunk:
            return out | {"why": "no git.base"}
    tests/test_base_ci.py:366:    sdlc._write_ci_cache(plain, "main", "0" * 40, {"state": "green"})

### Call 13

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_every_script_is_a_windows_script 2>&1 | tail -5
Exit: 0
Output:
    tests/test_windows.py:343: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - Asserti...
    1 failed in 0.33s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_every_script_is_a_windows_script 2>&1 | grep "AssertionError:"
Exit: 0
Output:
    E       AssertionError: ['autopilot.py', 'board.py', 'factory_records.py', 'run_state.py']

### Call 15

Command:
    uv run --group dev pytest -q tests/test_windows.py 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 51%]
    ...................................................................      [100%]
    139 passed in 4.00s

### Call 16

Command:
    cat >> tests/test_function_heat.py <<'EOF'


    def test_heat_reads_every_factory_module() -> None:
        """299: every module split out of `factory.py` stays in the retrospective's heat indicator."""
        found = {
            p.relative_to(ROOT).as_posix() for p in (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
        }
        assert not found - set(heat.FILES), sorted(found - set(heat.FILES))
    EOF
    uv run --group dev pytest -q tests/test_function_heat.py::test_heat_reads_every_factory_module 2>&1 | grep -E "AssertionError:|passed|failed"
Exit: 0
Output:
    E       AssertionError: ['plugins/factory/scripts/autopilot.py', 'plugins/factory/scripts/evidence.py', 'plugins/factory/scripts/parking.py', 'plugins/factory/scripts/run_state.py']
    1 failed in 0.02s

### Call 17

Command:
    grep -n "four\|FILES" .sdlc/function-heat.py tests/test_function_heat.py tests/test_comment_health.py .sdlc/comment-health.py | head
Exit: 0
Output:
    tests/test_comment_health.py:321:    hot = [True, False, False] * health.HEAT.TOP * len(health.HEAT.FILES)
    .sdlc/function-heat.py:9:top-level function in the four scripts below, it counts the commits since the last retrospective
    .sdlc/function-heat.py:33:FILES = [
    .sdlc/function-heat.py:169:    files = argv or FILES
    tests/test_function_heat.py:120:    four files at its widest numbers, cut to the top, is still under it."""
    tests/test_function_heat.py:126:        for path in heat.FILES
    tests/test_function_heat.py:132:    assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
    tests/test_function_heat.py:161:    assert not found - set(heat.FILES), sorted(found - set(heat.FILES))
    .sdlc/comment-health.py:291:    print(rows(measured, hot(root, base, HEAT.FILES)))

### Call 18

Command:
    sed -n 112,135p tests/test_function_heat.py; grep -n "MAX\|limit\|bytes\|chars" scripts/retro.py | grep -i "indicator\|row" | head
Exit: 0
Output:
        """177 R10: output cut at the limit would be read as text, not rows. Every function of the
        four files at its widest numbers, cut to the top, is still under it."""
        by_file = {
            path: [
                {"name": name, "commits": 10**6, "lines": 10**6}
                for name, _, _ in heat.functions((ROOT / path).read_text(encoding="utf-8"))
            ]
            for path in heat.FILES
        }
        # The longest names, so whichever `rank()` keeps, the output is no longer than this.
        by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
                   for path, rows in by_file.items()}  # fmt: skip
        text = heat.rows(by_file)
        assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
        assert len(text) + 1 < retro.EVIDENCE_LIMIT


    192:    hangs is a row saying so, never a failed retrospective. The limits are `EVIDENCE_TIMEOUT` and
    215:        row["output"] = ran.stdout[:limit]
    216:        row["truncated"] = len(ran.stdout) > limit

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/function-heat.py"); t=p.read_text()
    t=t.replace('''    "plugins/factory/scripts/landing.py",
    ]''','''    "plugins/factory/scripts/landing.py",
        "plugins/factory/scripts/evidence.py",
        "plugins/factory/scripts/parking.py",
        "plugins/factory/scripts/run_state.py",
        "plugins/factory/scripts/autopilot.py",
    ]''',1)
    t=t.replace("top-level function in the four scripts below,","top-level function in the scripts below (every factory module among them),",1)
    p.write_text(t)
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_function_heat.py tests/test_comment_health.py 2>&1 | tail -5
Exit: 0
Output:
     .sdlc/function-heat.py      |  6 +++++-
     tests/test_function_heat.py |  8 ++++++++
     tests/test_windows.py       | 15 ++++++++++++---
     3 files changed, 25 insertions(+), 4 deletions(-)

    tests/test_function_heat.py:133: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 26 passed in 1.70s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit 2>&1 | grep -E "^E" | head -5; grep -n "EVIDENCE_LIMIT\s*=" scripts/retro.py; sed -n 60,110p .sdlc/function-heat.py | grep -n "def rows" -A20
Exit: 0
Output:
    E       assert (23039 + 1) < 20000
    E        +  where 23039 = len('{"name": "scripts/sdlc.py::_findings_from_text", "value": 1000000, "unit": "commits"}\n{"name": "scripts/sdlc.py::_fi..."unit": "commits"}\n{"name": "plugins/factory/scripts/autopilot.py::write_summary", "valu
    E        +  and   20000 = retro.EVIDENCE_LIMIT
    57:EVIDENCE_LIMIT = 20_000

### Call 21

Command:
    grep -n "^TOP\|TOP\b" .sdlc/function-heat.py | head; grep -rn "15" .sdlc/function-heat.py | head -3
Exit: 0
Output:
    43:TOP = 15
    149:def rank(rows: list[dict], top: int = TOP) -> list[dict]:
    .sdlc/function-heat.py:43:TOP = 15

### Call 22

Command:
    sed -i '' 's/    four files at its widest numbers/    files at its widest numbers/' tests/test_function_heat.py 2>/dev/null; grep -n "files at its widest" tests/test_function_heat.py; git status --short
Exit: 0
Output:
    120:    files at its widest numbers, cut to the top, is still under it."""
     M .sdlc/function-heat.py
     M tests/test_function_heat.py
     M tests/test_windows.py
    ?? .sdlc/work/299-module-tidy-up/
    [This command modified 1 file you've previously read: tests/test_function_heat.py. Call Read before editing.]

### Call 23

Command:
    sed -n 117,121p tests/test_function_heat.py && uv run --group dev pytest -q tests/test_function_heat.py tests/test_comment_health.py 2>&1 | tail -2
Exit: 0
Output:
    def test_this_repos_rows_stay_under_the_evidence_limit():
        """177 R10: output cut at the limit would be read as text, not rows. Every function of the
        files at its widest numbers, cut to the top, is still under it."""
        by_file = {
    ...........................                                              [100%]
    27 passed in 14.45s

### Call 24

Command:
    grep -rn "function-heat" --include=*.md . | grep -v "^./.sdlc/work/\|^./.sdlc/retros/" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 25

Command:
    git grep -n "function-heat" -- '*.md' ':!.sdlc/work' ':!.sdlc/retros' | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "control_characters or park" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Output:
    E           assert ('db\x1b[2J\x...\x9b31mh\x7f') == ('db[2J', '31mh')
    1 failed, 22 passed, 73 deselected in 1.99s

### Call 27

Command:
    sed -n 1112,1125p tests/test_modules.py
Exit: 0
Output:
    # Decisions as an approver writes them: one with the section, one without, and one where the
    # section is followed by another `## ` heading.
    DECISIONS = [
        "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 is untestable\n\n## Reconsider the approach\n\n"
        "R7 needs a person.\n  Split it.\n",
        "DECISION: READY\n\nThe build holds.\n",
        "DECISION: ESCALATE\n\n  ## Reconsider the approach  \nDrop R3.\n\n## Notes\n\nR9 too.\n",
    ]


    # A ledger line's indented alternatives: in order with a why, a why first, none, and a run a
    # line that is neither ends.

### Call 28

Command:
    grep -n '"ATTEMPTS_RE", "NOTE_RE"}' tests/test_modules.py
Exit: 0
Output:
    1110:            "ATTEMPTS_RE", "NOTE_RE"}  # fmt: skip

### Call 29

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_hand_gate.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 86%]
    ......................                                                   [100%]
    166 passed in 39.55s

### Call 30

Command:
    grep -n "_park()\|_ui_serve\|def cmd_shots\|\[ui\] serve\|serve\b.*_run_check\|def _serve\|def _shoot" plugins/factory/scripts/factory.py | head; grep -n "the only places it runs a host's command" -B2 -A8 AGENTS.md
Exit: 0
Output:
    272:    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
    4806:# `sdlc`'s `factory_records.py` keeps copies of these and of `parking.read_park()`, pinned by tests.
    8869:# Starts of `[ui] serve`, each on a new port, before a port lost to another process is a problem.
    9025:def _serve(
    9028:    """Start `[ui] serve` on a free port and wait until it answers, up to `SERVE_TRIES` times: a
    9137:def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:
    315-agent, only the files the conflict names, which `resolve --continue` checks), and no agent commits.
    316-`factory.py agent` is the one place the factory runs `claude`, and `factory.py gate` and `check`,
    317:through one function (`_run_check()`), the only places it runs a host's command, the base branch's
    318-`[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
    319-change calls for it (`build_due()`); but for `open-seed`, which runs the base branch's
    320-`[commands] worktree_setup` once, after build's yes alone, the question naming it, and never under
    321-autopilot (`_run_setup()`). Landing, in `scripts/landing.py`, is the one place it commits,
    322-through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
    323-(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
    324-committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own
    325-rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected by prefix, the change

### Call 31

Command:
    sed -n 9020,9060p plugins/factory/scripts/factory.py; sed -n 9137,9150p plugins/factory/scripts/factory.py; grep -n "shoot" plugins/factory/scripts/factory.py | head -8; grep -n "_run_setup\|_run_check\|own paragraph\|shots" tests/test_modules.py tests/test_*.py | grep -i "agents" | head
Exit: 0
Output:
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        ui = load_config(root)[0]["ui"]
        if not ui_complete(ui):
            return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
        paths, record = shots(root, folder, f"round-{n}", ui, role)
        out = {"change": folder.name, "shots": [p.relative_to(root).as_posix() for p in paths]}
        return emit({**out, **record}, 1 if record["problem"] else 0)


    @command(
    259:    # A repo's front end: the dev server to start (`{port}`), where it answers, the pages to shoot,
    265:        "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
    792:            "ui must be a table of serve, url, pages, paths, shoot, widths, timeout and fixture"
    803:        if key in ("serve", "url", "shoot") and text or key == "fixture" and _inside(value):
    838:    return bool(ui.get("serve") and ui.get("shoot") and ui.get("paths"))
    1491:    UI clause only when `[ui]` has `serve`, `shoot` and `paths`, since no UI review runs without
    1550:    if ui.get("serve") and ui.get("shoot") and ui.get("paths"):
    6841:            return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)

### Call 32

Command:
    grep -n "^def shots" plugins/factory/scripts/factory.py; git grep -n "factory.py\`'s \`read_park\|factory.py\`'s \`capped_park\|factory.py\`'s \`_park" -- scripts plugins AGENTS.md docs
Exit: 0
Output:
    9079:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:

### Call 33

Command:
    grep -n "if path.is_file() else\|def _text\|def _read" scripts/factory_records.py; grep -rln "specifying" tests | head; grep -rn "check_update\|read_update_cache" tests/*.py | cut -d: -f1 | sort | uniq -c
Exit: 0
Output:
    432:    return path.stat().st_mtime if path.is_file() else None
    444:        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    448:        ids = path.read_text(encoding="utf-8", errors="replace").split() if path.is_file() else []
    452:        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    521:        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    587:        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    617:        text = path.read_text(encoding="utf-8") if path.is_file() else ""
    672:    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    1410:        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    tests/test_board.py
    tests/test_modules.py
       1 tests/test_update.py

### Call 34

Command:
    sed -n 512,526p scripts/factory_records.py
Exit: 0
Output:
                 "specifying": False}  # fmt: skip
        lines: list[str] = []
        try:
            path = folder / DECISION_FILE
            if path.is_file():
                lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
                answer = opening(lines, DECISION_RE)
                found["decision"] = answer[1].group(1) if answer else None
            path = folder / LEDGER_FILE
            text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
        except OSError as e:
            found["problems"].append(str(e))
            return found
        given = reasons(lines)
        looked = {r["text"] for r in given if r["kind"] == "look"}

### Call 35

Command:
    grep -n "^def _ci_cache_path\|^def _update_cache_path\|^CI_CACHE\|^UPDATE_CACHE" scripts/sdlc.py; sed -n 10790,10800p scripts/sdlc.py
Exit: 0
Output:
    10622:UPDATE_CACHE = "sdlc-update.json"
    10795:def _update_cache_path(root: Path) -> Path | None:
    10976:CI_CACHE = "sdlc-ci.json"
    10986:def _ci_cache_path(root: Path) -> Path | None:
            return None
        named = ", ".join(f"{i['plugin']} {i['version']} at {i['scope']} scope" for i in stale)
        return f"sdlc {latest} is out ({named}): /sdlc:update"


    def _update_cache_path(root: Path) -> Path | None:
        where = _ledger_dir(root)
        return where / UPDATE_CACHE if where else None


    def read_update_cache(root: Path) -> dict | None:

### Call 36

Command:
    uv run --group dev ruff format scripts tests plugins .sdlc/function-heat.py && uv run --group dev ruff check scripts tests plugins .sdlc/function-heat.py && git status --short
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 194 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (125 > 100)
      --> .sdlc/function-heat.py:9:101
       |
     7 | Named in `.sdlc/config.toml` under `retro.indicators`, so only `sdlc.py retro` in this repo runs
     8 | it: a host's cached copy of the plugin carries the file, but no host's config names it. For each
     9 | top-level function in the scripts below (every factory module among them), it counts the commits since the last retrospective
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
    10 | that rewrote some of its lines and gives its size, ranked by commits then size, and prints the top
    11 | of each file as the retrospective's indicator rows, JSON Lines: two rows per function, its
       |

    Found 1 error.

### Call 37

Command:
    uv run --group dev ruff format --check scripts tests plugins .sdlc && uv run --group dev ruff check scripts tests plugins .sdlc
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    210 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (120 > 100)
      --> .sdlc/function-heat.py:11:101
       |
     9 | top-level function in the scripts below (every factory module among them), it counts the commits
    10 | since the last retrospective that rewrote some of its lines and gives its size, ranked by commits
    11 | then size, and prints the top of each file as the retrospective's indicator rows, JSON Lines: two rows per function, its
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    12 | `commits` and its `lines`, each named `<path>::<function>`, which the report sets against the last
    13 | retrospective's.
       |

    Found 1 error.

### Call 38

Command:
    uv run --group dev ruff format --check scripts tests plugins .sdlc && uv run --group dev ruff check scripts tests plugins .sdlc
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    210 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 39

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_function_heat.py tests/test_comment_health.py tests/test_modules.py tests/test_hand_gate.py tests/test_update.py tests/test_base_ci.py tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 35%]
    .......................................................................s [ 44%]
    s..............................s.sssss.ss.........................s..... [ 52%]
    ......................................s.............s.sssss............. [ 61%]
    ....ss......ss.s.s........s..........s.....s.....s...s.................. [ 70%]
    ........................................................................ [ 79%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ..........................                                               [100%]
    789 passed, 29 skipped in 27.55s

### Call 40

Command:
    uv run --quiet --script scripts/sdlc.py accept 299 --help >/dev/null 2>&1; uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -8
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the

### Call 41

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
Exit: 0
Output:
    (Bash completed with no output)

### Call 42

Command:
    grep -qF "A copy of \`parking.py\`'s \`read_park()\`" scripts/factory_records.py && grep -qF "A copy of \`parking.py\`'s \`capped_park()\`" scripts/factory_records.py && grep -qF "as \`parking.py\`'s \`_park()\` takes" scripts/sdlc.py && ! grep -qF "\`factory.py\`'s \`read_park()\`" scripts/factory_records.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 43

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict 2>&1 | tail -5 && git status --short
Exit: 0
Output:
    ■ Problems: 0
        none ✅
     M .sdlc/function-heat.py
     M AGENTS.md
     M plugins/factory/scripts/parking.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_function_heat.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/299-module-tidy-up/

## Run 2

Session: e38e837f-9944-4c44-8081-11bb283bcb6a
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 51%]
    ...................................................................      [100%]
    139 passed in 22.52s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_function_heat.py tests/test_comment_health.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................                                              [100%]
    27 passed in 5.09s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_hand_gate.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 43%]
    ........................................................................ [ 86%]
    ......................                                                   [100%]
    166 passed in 88.21s (0:01:28)

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

## Run 3

Session: e38e837f-9944-4c44-8081-11bb283bcb6a
Task: fix

### Call 1

Command:
    cat .sdlc/work/299-module-tidy-up/build/round-1.gate.md | tail -60
Exit: 0
Output:
        ........................................................................ [ 98%]
        ........................................................................ [ 99%]
        .....................                                                    [100%]
        =================================== FAILURES ===================================
        _______________________ test_agents_md_fits_100_columns ________________________
        [gw16] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/299-module-tidy-up/.venv/bin/python

            def test_agents_md_fits_100_columns() -> None:
                """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
                lines = _text(ROOT / "AGENTS.md").splitlines()
        >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
        E       assert [322] == []
        E
        E         Left contains one more item: 322
        E         Use -v to get more diff

        tests/test_feature_map.py:337: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
        1 failed, 4886 passed, 30 skipped in 473.06s (0:07:53)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F                                                               [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [323] == []
    E
    E         Left contains one more item: 323
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 9 passed in 50.44s

### Call 3

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.............................................................. [ 67%]
    ..................................                                       [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [324] == []
    E
    E         Left contains one more item: 324
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 105 passed in 27.65s

### Call 5

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md
Exit: 0
Output:
    12: 103
    327: 121

### Call 7

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md && sed -n 328,331p AGENTS.md
Exit: 0
Output:
    12: 103
    329: 116
    and each closed in order by `land --close`, which rebases it onto the base past the `Close` commits
    before it and past a move of the register alone, never gated again (`register_only()`); after the yes, `train --run`
    takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    and no other command), ejecting only a gate's fault and stopping at every other ejection, a red

### Call 8

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.............................................................. [ 67%]
    ..................................                                       [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [331] == []
    E
    E         Left contains one more item: 331
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 105 passed in 21.88s

### Call 9

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.............................................................. [ 67%]
    ..................................                                       [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [332] == []
    E
    E         Left contains one more item: 332
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 105 passed in 27.33s

### Call 11

Command:
    git diff AGENTS.md
Exit: 0
Output:
    -by `land --close`, which rebases it onto the base past the `Close` commits before it and past a
    -move of the register alone, never gated again (`register_only()`); after the yes, `train --run`
    -takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    -and no other command), ejecting only a gate's fault and stopping at every other ejection, a red
    -build, `accept` only for checks not cleared (`checks.md` changed since the yes and not cleared by
    +autopilot (`_run_setup()`), and `shots`, which starts the base branch's `[ui] serve` and runs its
    +`[ui] shoot` for a UI reviewer's screenshots (`shots()`). Landing, in `scripts/landing.py`, is the
    +one place it commits, through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`):
    +a batch lands as a train (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a
    +tree), each change committed by `land` (which no longer runs `base`), stacked on the one before it
    +by the factory's own rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected
    +by prefix, the change at fault ejected back to its pre-train commit (`--eject`, `reset --keep`),
    +and each closed in order by `land --close`, which rebases it onto the base past the `Close` commits
    +before it and past a move of the register alone, never gated again (`register_only()`); after the
    +yes, `train --run` takes those steps itself (`_run_loop()`, each a subprocess of the script,
    +`RUN_STEPS` and no other command), ejecting only a gate's fault and stopping at every other
    +ejection, a red build, `accept` only for checks not cleared (`checks.md` changed since the yes and not cleared by
     the approver and the read-only list together, `checks_clearance()`) and a refused push, under a run
     lock (`TRAIN_RUN_LOCK` in the git common dir, passed to its children by `TRAIN_RUN_ENV`) that a
     second `--run`, `--begin`, `--eject` and `--stop` refuse while held, and `--cancel` stops it between

### Call 12

Command:
    git diff AGENTS.md
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index c29091ad..8ed3a0af 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -318,7 +318,9 @@ through one function (`_run_check()`), the only places it runs a host's command,
     `[commands] check`, and `[commands] build` for `gate --land --build`, once at a train's tip when a
     change calls for it (`build_due()`); but for `open-seed`, which runs the base branch's
     `[commands] worktree_setup` once, after build's yes alone, the question naming it, and never under
    -autopilot (`_run_setup()`). Landing, in `scripts/landing.py`, is the one place it commits,
    +autopilot (`_run_setup()`), and `shots`, which starts the base branch's `[ui] serve` and runs its
    +`[ui] shoot` for a UI reviewer's screenshots (`shots()`). Landing, in `scripts/landing.py`, is the
    +one place it commits,
     through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
     (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
     committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own

### Call 13

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 67%]
    ..................................                                       [100%]
    106 passed in 14.01s

### Call 14

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
Exit: 0
Output:
    (Bash completed with no output)

