# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 154f6d34-e416-477f-b833-5be3c6b8a276
Task: rework

### Call 1

Command:
    grep -n "def test_a_hosts_note_naming_its_run_keeps_it" -A8 tests/test_host_cases.py
Exit: 0
Output:
    426:def test_a_hosts_note_naming_its_run_keeps_it(tmp_path, monkeypatch, capsys) -> None:
    427-    """R12: a note with its own `run:` part is taken as it is."""
    428-    h = _host(tmp_path, monkeypatch)
    429-    note = "Skill evals: ran, 2 of 2; run: elsewhere/run-7"
    430-    code, out = _run(h, capsys, monkeypatch, note + "\n")
    431-    assert (code, out["note"]) == (0, note)
    432-
    433-
    434-def test_full_in_a_host_runs_nothing(tmp_path, monkeypatch, capsys) -> None:

### Call 2

Command:
    uv run --group dev pytest -q tests/test_host_cases.py -k "inconclusive_note_naming" 2>&1 | grep -E "^(E  |[0-9]+ )" | head -5
Exit: 0
Output:
    E       AssertionError: assert 'Skill evals:...esults/latest' == 'Skill evals:...-2026-12-08-1'
    E
    E         Skipping 38 identical leading characters in diff, use -v to show
    E         - ults/latest; run: .sdlc/reports/cases-2026-12-08-1
    E         + ults/latest

### Call 3

Command:
    grep -n '"note": line if note\["run"\]' -B6 -A3 scripts/sdlc.py
Exit: 0
Output:
    4697-    line = said.group(0).lstrip("> ").strip() if said else last
    4698-    lists = {k: note[k] for k in CASES_NOTE_LISTS.values()}
    4699-    inconclusive = code == 1 and not lists["failed"]
    4700-    record |= {
    4701-        **lists, "passed": code == 0 and not lists["failed"],
    4702-        **({"inconclusive": True} if inconclusive else {}),
    4703:        "note": line if note["run"] else f"{line}; run: {rel}",
    4704-    }  # fmt: skip
    4705-    write()
    4706-    return say({"run": rel, **record}, 1 if code == 1 or lists["failed"] else 0)

### Call 4

Command:
    grep -n "run-cases\` adds \`; run: <its folder>\`" -A1 docs/REFERENCE.md; grep -n "def _run_host_cases" -A8 scripts/sdlc.py | grep -n "last" 
Exit: 0
Output:
    156:  `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own. A
    157-  `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case passed, 1
    5:4641-    only its last non-empty line, and only a `Skill evals:` note. The exit makes a verdict

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); s = p.read_text()
    o = '''  `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own. A
      `Skill evals: skipped, <why>` line'''
    n = '''  `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own, and always
      after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
      read). A `Skill evals: skipped, <why>` line'''
    assert s.count(o) == 1; p.write_text(s.replace(o, n))
    EOF
    awk 'NR>=150 && NR<=165 && length>100' docs/REFERENCE.md
Exit: 0
Output:
      read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case passed, 1

### Call 6

Command:
    uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    .....................................................................    [100%]
    213 passed in 183.48s (0:03:03)

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    404 files already formatted

### Call 8

Command:
    sed -n 155,162p docs/REFERENCE.md
Exit: 0
Output:
      `passed on rerun: d` that has a case (an empty list is left out, never `none`), joined by `; `.
      `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own, and always
      after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
      read). A `Skill evals: skipped, <why>` line is a skip with that why. It exits 0 when every case passed, 1
      on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as
      its own finding and signal), and 2 when `{out}` already held an earlier run; any other exit,
      or a last line that isn't the note, is a skip, never a pass.

### Call 9

Command:
    uv run --group dev pytest -q tests/test_host_cases.py::test_the_docs_name_a_hosts_cases tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 4.42s

