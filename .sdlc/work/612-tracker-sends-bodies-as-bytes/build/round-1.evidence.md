# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b5f23df7-3e25-4d0c-9582-65423ebdc72d
Task: build

### Call 1

Command:
    ls .sdlc/work/612-tracker-sends-bodies-as-bytes && cat .sdlc/work/612-tracker-sends-bodies-as-bytes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `scripts/trackers/` is a `[review] sensitive` path.
    - No caller of `_gh()` may change: the return value keeps its `str` fields.
    - Output is decoded as UTF-8 as today; where today's text mode would turn a `\r\n` in `gh`'s output
      into `\n`, the decoded output does the same, so nothing reading it sees a difference.

    ## Open questions

    None.

    ## Approach

    In `_gh()`, pass `input=stdin.encode("utf-8")` (or `None`) with no `encoding=`, then decode
    `stdout` and `stderr` as UTF-8 and translate `\r\n` to `\n` as text mode does, returning a
    `CompletedProcess` with the same `args`, `returncode` and `str` output. Test it with a fake `gh`
    on `PATH`, in the style of the tracker's existing tests, checking the bytes the fake received; mark
    it `portable`.
    ?? .sdlc/work/612-tracker-sends-bodies-as-bytes/
    7cb077bd Close 607-piped-runs-count-as-evidence
    eef1098c A builder's piped test runs count as evidence
    13d6dfd6 Close 594-landing-scans-every-pushed-file

### Call 2

Command:
    grep -n "_gh\b\|def _gh\|subprocess" scripts/trackers/github.py | head -30 && grep -rln "trackers/github\|github.py" tests | head; grep -n "test_every_text_subprocess_names_its_encoding" -A40 tests/test_windows.py | head -70
Exit: 0
Stages: 0 0
Output:
    280-        "Popen(argv, universal_newlines=True)\n"
    281-    )
    282-    assert _unencoded_text_calls(source) == [1, 5]
    283-    assert _shell_calls(source) == [4]
    284-
    285-
    286-def _unlf_writes(source: Path | str | ast.AST) -> list[int]:
    287-    """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
    288-    text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes
    289-    flags, never a mode string, so it is passed over."""
    290-    bad = [c.lineno for c in _calls(source, "write_text") if "newline" not in _keywords(c)]
    291-    for c in _calls(source, "open"):
    292-        # The mode is `open(p, mode)`'s second argument, and `p.open(mode)`'s first.
    293-        positional = c.args[1:2] if isinstance(c.func, ast.Name) else c.args[:1]
    294-        given = [k.value for k in c.keywords if k.arg == "mode"] or positional
    295-        mode = given[0].value if given and isinstance(given[0], ast.Constant) else ""
    296-        writes = isinstance(mode, str) and set(mode) & set("wax+") and "b" not in mode
    297-        if writes and "newline" not in _keywords(c):
    298-            bad.append(c.lineno)
    299-    return sorted(bad)

### Call 3

Command:
    sed -n 1,40p scripts/trackers/github.py && sed -n 215,240p scripts/trackers/github.py && grep -n "portable\|fake_gh\|def _load\|importlib\|^def \|PATH" tests/test_windows.py | head -50
Exit: 0
Stages: 0 0
Output:
    353:    """The lines where a portable test reads or writes text with no encoding named: a `read_text`
    356:    return sorted(line for fn in _portable_tests(ast.parse(source)) for line in _unencoded_in(fn))
    359:def _unencoded_in(node: ast.AST) -> list[int]:
    377:def _module_functions(tree: ast.Module) -> dict[str, ast.FunctionDef]:
    382:def _names_used(node: ast.AST) -> set[str]:
    387:def _params(fn: ast.FunctionDef) -> set[str]:
    393:def _fixture_of(fn: ast.FunctionDef) -> str:
    400:def _helper_findings(source: str, shared: str = "") -> list[str]:
    402:    tests' `conftest.py`), where a module-level helper a portable test in `source` reaches, by
    406:    parameter of a portable test or of a fixture reached, or by `autouse=True` once the file has a
    407:    portable test. A helper in `source` shadows one of the same name in `shared`, as Python's
    415:    portable = _portable_tests(tree)
    416:    todo = [name for test in portable for name in _names_used(test) | _params(test)]
    417:    if portable:
    444:def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    445:    """214: a portable test runs on Windows, where text with no `encoding=` is cp1252: a template's
    451:def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
    452:    """214: the check sees each shape, in a test marked portable alone."""
    454:        "@pytest.mark.portable\n"
    468:    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [

### Call 4

Command:
    grep -n "trackers\|portable\|^def _\|GitHubTracker\|class \w*Tracker" tests/test_archive.py | head -40; grep -n "^class\|def __init__" scripts/trackers/github.py | head
Exit: 0
Stages: 0 0
Output:
    1476:def _put(state: dict) -> None:
    1480:def _set(folder: Path, old: str, new: str) -> None:
    1485:def _sync(root: Path, capsys, ident: str) -> tuple[int, dict]:
    1644:def _with_project(root: Path, text: str = PROJECT_DOC) -> None:
    1651:def _field_edits(gh) -> list[list[str]]:
    1757:def _filed(gh, n: int, labels: tuple[str, ...] = (), author: str = "ana", parent=None) -> None:
    1771:def _issue(gh, n: int) -> dict:
    1775:def _github(root: Path):
    1883:def _shipped_closing(root: Path, closes: str) -> str:
    1945:def _register(root: Path, text: str, commit: bool = True) -> None:
    1954:def _json(capsys, call) -> tuple[int, dict]:
    2390:def _base_refs(root: Path) -> list[str]:
    2499:def _row(role: str, started: str | None, ended: str | None, session: str = "s") -> str:
    2523:def _opened(tree_folder: Path, opened: str | None) -> None:
    2533:def _lead_shipped(root: Path, monkeypatch, opened: str | None, files: dict | None = None) -> str:
    2552:def _lead(lines: list[str]) -> dict | None:
    2558:def _measure(root: Path, name: str) -> tuple[dict, list[str]]:
    2635:def _split_shipped(root: Path, monkeypatch, waits: str = "") -> tuple[str, str, str]:
    206:class Tracker:
    209:    def __init__(self, home: Path, cfg: dict) -> None:

### Call 5

Command:
    sed -n 1,46p tests/test_archive.py; sed -n 206,214p scripts/trackers/github.py; grep -rn "trackers\" / \"github.py\"\|trackers/github.py\|\"github.py\"" tests/*.py | grep -v "^tests/test_archive.py:\(393\|646\)" | head
Exit: 0
Stages: 0 0 0
Output:
    class Tracker:
        numbers = True

        def __init__(self, home: Path, cfg: dict) -> None:
            self.home = home
            self.cfg = cfg
            # Set by `archive()`: the line the Close commit carries so GitHub closes the issue on the
            # push, or why close closed it itself.
            self.closes: str | None = None
    tests/test_base_ci.py:6:`ci_reading.py` and `trackers/github.py` by 339."""
    tests/test_base_ci.py:31:github = _load("sdlc_github_ci", ROOT / "scripts" / "trackers" / "github.py")
    tests/test_factory_seed.py:2586:    assert ROOT / "scripts" / "trackers" / "github.py" in files
    tests/test_pull_request.py:484:    path = ROOT / "scripts" / "trackers" / "github.py"
    tests/test_pull_request.py:510:        if name != "github.py":
    tests/test_pull_request.py:522:    assert named == {("github.py", "review"), ("github.py", "reviewed")}, named
    tests/test_pull_request.py:523:    assert written == {("github.py", "review")}, written
    tests/test_modules.py:1716:GIT_EXEMPT = {("github.py", "remote"), ("github.py", "fetch")}
    tests/test_modules.py:1832:    ("github.py", "_fetch"): ["{**os.environ, 'GIT_TERMINAL_PROMPT': '0'}"],
    tests/test_run_records.py:57:            " the diff touches sensitive paths (`scripts/trackers/github.py`,"

### Call 6

Command:
    sed -n 1,66p tests/test_windows.py; sed -n 25,35p tests/test_base_ci.py
Exit: 0
Output:
    ]
    GIT_ID = {
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }


        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load("sdlc_base_ci", ROOT / "scripts" / "sdlc.py")
    github = _load("sdlc_github_ci", ROOT / "scripts" / "trackers" / "github.py")


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(

### Call 7

Command:
    grep -n "^def test_status_prints_utf8" -B2 -A14 tests/test_windows.py
Exit: 0
Output:
    201-
    202-@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    203:def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
    204-    """R5: a console in cp1252 has no `■`; the script writes UTF-8 anyway, and exits 0."""
    205-    root = _repo(tmp_path)
    206-    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    207-    ran = subprocess.run(
    208-        ["uv", "run", "--quiet", "--script", str(SDLC_PY), "status"],
    209-        cwd=root,
    210-        capture_output=True,
    211-        env=env | {"PYTHONIOENCODING": "cp1252"},
    212-    )
    213-    assert ran.returncode == 0, ran.stderr.decode("utf-8", "replace")
    214-    assert "■" in ran.stdout.decode("utf-8")
    215-
    216-
    217-def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:

### Call 8

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 16ms
    .                                                                        [100%]
    1 passed in 0.50s

### Call 9

Command:
    sed -n 196,206p scripts/trackers/github.py
Exit: 0
Output:
            page, at = decoder.raw_decode(text, at)
            if not isinstance(page, list):
                raise ValueError("a page that isn't a list")
            out += page


    def _url(made: subprocess.CompletedProcess) -> str:
        return made.stdout.strip().splitlines()[-1] if made.returncode == 0 and made.stdout else ""


    class Tracker:

### Call 10

Command:
    grep -n "TimeoutExpired" -A4 scripts/trackers/github.py | grep -n "\.stdout\|\.stderr\|\.output\|as " ; uv run --group dev pytest -q tests/test_windows.py -k "github_tracker or names_its_encoding" && uv run --group dev ruff check scripts/trackers/github.py tests/test_windows.py && uv run --group dev ruff format --check scripts/trackers/github.py tests/test_windows.py
Exit: 0
Output:
    3:290-                said = re.search(r"^hostname (\S+)$", out.stdout, re.M)
    9:310-        except OSError as e:
    15:338-        except OSError as e:
    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed, 215 deselected in 2.43s
    All checks passed!
    2 files already formatted

### Call 11

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert b'Filed on th...3\xafcode\r\n' == b'Filed on th...xc3\xafcode\n'
    E
    E         At index 18 diff: b'\r' != b'\n'
    E         Use -v to get more diff
    1 failed in 0.07s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'next\rlast' == 'next\nlast'
    E
    E         - next
    E         ?     ^
    E         + next

### Call 13

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.06s

### Call 14

Command:
    echo "cpus=$SDLC_CPUS" && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_pull_request.py tests/test_register_github.py tests/test_base_ci.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    cpus=1
    ........................................................................ [ 95%]
    ...................................................................      [100%]
    1362 passed, 1 skipped in 485.33s (0:08:05)

