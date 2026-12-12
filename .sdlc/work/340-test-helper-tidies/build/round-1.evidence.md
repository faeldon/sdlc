# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b5b46385-0eba-486b-81fc-4831c8a78e5b
Task: build

### Call 1

Command:
    ls .sdlc/work/340-test-helper-tidies && cat .sdlc/work/340-test-helper-tidies/*.md && git status --short
Exit: 0
Output:
    ## Constraints

    - Change no script under `scripts/` or `plugins/`. If the docs pass's note doesn't read as the
      others do, that is a finding for a seed, not a fix here.
    - Keep each test's assertions as strong as they are now.

    ## Open questions

    - ~~Should `_rows()` keep `closes` rows or drop them?~~ Resolved: keep them. The filter exists
      only to drop evidence records, so its own count stays the gate's.

    ## Approach

    Three edits. In `test_decision_alternatives.py`, drop the local `EVIDENCE` and import it from
    `factory_helpers`, as `test_evidence_record.py` imports its helpers (the tests directory is on
    `sys.path`). In `test_records_ledger.py`, change `_rows()`'s filter to
    `row.get("record", "")`, so a row with no `record` is kept. In `test_findings.py`, add
    `("Docs review", "docs")` to the parametrize list of `test_the_note_says_whether_each_pass_ran`.
    Run the three files, then `./check.sh`.
    ?? .sdlc/work/340-test-helper-tidies/

### Call 2

Command:
    grep -n "EVIDENCE\|^import\|^from\|sys.path" tests/test_decision_alternatives.py | head -30; grep -n "EVIDENCE" tests/factory_helpers.py | head; grep -n "factory_helpers" tests/test_evidence_record.py | head -3; grep -n "_rows" -A8 tests/test_records_ledger.py | head -20; grep -n "test_the_note_says_whether_each_pass_ran" -B12 -A25 tests/test_findings.py; grep -n "PASS_LINES\|DOCS_RE" scripts/sdlc.py | head
Exit: 0
Output:
    613-        "why": "no current screenshots",
    614-    }
    615-    if key != "behaviour":
    616-        assert said(f"> {line}: ran\n")[key] == {"ran": True}
    617-    others = [k for k in sdlc.PASS_LINES if k != key]
    618-    assert all(said(f"> {line}: ran\n")[k] is None for k in others)
    619-
    620-
    621-EVIDENCE = """\
    622-
    623-## Evidence
    624-
    625-$ python -c "import drafts; drafts.save('a', 'b'); print(drafts.reopen('a'))"
    626-b
    1486:DOCS_RE = re.compile(r"^>?\s*Docs review:\s*(ran|skipped)\b,?\s*(.*)$")
    1487:PASS_LINES = {"security": SECURITY_RE, "behaviour": BEHAVIOUR_RE, "ui": UI_RE, "ux": UX_RE,
    1488:              "docs": DOCS_RE}  # fmt: skip
    1515:                 "fix": [], "fresh": None, "cases": None, "passes": dict.fromkeys(PASS_LINES),
    1532:    out["passes"] = {name: _note_says(text, line_re) for name, line_re in PASS_LINES.items()}
    9925:# Each pass's note lines (`PASS_LINES`), and how ship's refusal and question name each.

### Call 3

Command:
    sed -n 1,25p tests/test_decision_alternatives.py; grep -n "EVIDENCE" tests/test_decision_alternatives.py; sed -n 1,30p tests/factory_helpers.py; sed -n 110,120p tests/factory_helpers.py
Exit: 0
Output:
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

    NAME = "008-reopen-drafts"
    INTENT = """\
        if role == "behaviour":
            _recorded(folder / f"{role}.md")


    # What a builder report and a behaviour check end with: each command it cites, on a `$ ` line.
    # The output and `exit:` after it are a reply's old form, never read (evidence.py, 244): the
    # verdict comes from the session's own record, which `_recorded()` writes.
    EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    FULL = ["code", "security", "test", "behaviour"]

### Call 4

Command:
    sed -n 1,64p tests/test_records_ledger.py; grep -n '"closes"' plugins/factory/scripts/*.py | head
Exit: 0
Output:
    def test_gate_vouches_for_its_record(tmp_path, capsys) -> None:
        """R1: `factory.py gate` appends the hash of each version it writes, before it writes it."""
        root = _change(tmp_path)
        _gate_config(root, "echo ok")
        _build_report(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.gate.md"
        assert _gate(root, capsys)[0] == 0
        first = _digest(record)
        assert _gate(root, capsys)[0] == 0
    plugins/factory/scripts/autopilot.py:1187:        values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
    plugins/factory/scripts/landing.py:870:    if (pre.get("closes") or {}).get("closes") or factory.intent_closes(folder):
    plugins/factory/scripts/factory.py:2870:    value = frontmatter(text).get("closes", "").strip()
    plugins/factory/scripts/factory.py:4302:# started on it, `{"change", "closes"}`. With no `record` or `sha256` it never vouches for a
    plugins/factory/scripts/factory.py:4310:    return json.dumps({"change": change, "closes": value}) + "\n"
    plugins/factory/scripts/factory.py:4330:        if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
    plugins/factory/scripts/factory.py:4331:            found.append(str(row["closes"]))
    plugins/factory/scripts/factory.py:8506:        "closes": closes,
    plugins/factory/scripts/factory.py:8656:        closes += [n for n in e["closes"] or [] if n not in closes]
    plugins/factory/scripts/factory.py:8661:        "closes": closes,

### Call 5

Command:
    sed -n 4295,4335p plugins/factory/scripts/factory.py; grep -n "^def test_" tests/test_records_ledger.py | head -5
Exit: 0
Output:
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
        except (OSError, UnicodeDecodeError):
            return []
        found = []
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
                found.append(str(row["closes"]))
        return found


    def record_closes(root: Path, folder: Path) -> None:
    55:def test_gate_vouches_for_its_record(tmp_path, capsys) -> None:
    77:def test_vouched_reads_the_ledger_alone(tmp_path, capsys) -> None:
    119:def test_a_crlf_record_stays_vouched(tmp_path, capsys) -> None:
    139:def test_no_writer_appends_to_an_unvouched_record(tmp_path, capsys) -> None:
    165:def test_a_record_forged_while_the_gate_ran_is_never_appended_to(tmp_path, capsys) -> None:

### Call 6

Command:
    uv run --group dev pytest -q tests/test_records_ledger.py::test_rows_keeps_a_closes_row "tests/test_findings.py::test_the_note_says_whether_each_pass_ran" 2>&1 | tail -8
Exit: 0
Output:
    >       return [row for row in rows if not row["record"].endswith(".evidence.md")]
                                               ^^^^^^^^^^^^^
    E       KeyError: 'record'

    tests/test_records_ledger.py:45: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_records_ledger.py::test_rows_keeps_a_closes_row - KeyError:...
    1 failed, 5 passed in 1.47s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py
Exit: 0
Output:
    .......................................................................  [100%]
    71 passed in 19.47s

### Call 8

Command:
    uv run --group dev ruff check tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py && uv run --group dev ruff format --check tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 9

Command:
    grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M tests/test_decision_alternatives.py
     M tests/test_findings.py
     M tests/test_records_ledger.py
    ?? .sdlc/work/340-test-helper-tidies/

