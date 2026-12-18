# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c90e4441-e895-41bd-b740-d9fc688df547
Task: land-fix

### Call 1

Command:
    grep -n "verdicts = _verdicts(root, capsys)" -B8 -A8 tests/test_factory_decisions.py | sed -n 1,40p
Exit: 0
Output:
    624-    `decisions` JSON, `verdicts` and landing signals."""
    625-    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    626-    keys = ("added", "pending", "assumed", "bare", "reraised", "superseded", "decisions")
    627-    seen = []
    628-    for name, reasons in (("with", True), ("without", False)):
    629-        root = _change(tmp_path / name)
    630-        _reasoned_run(root, reasons)
    631-        out = _run(capsys, factory.cmd_decisions, root, "008")[1]
    632:        verdicts = _verdicts(root, capsys)
    633-        folder = root / ".sdlc" / "work" / NAME
    634-        cfg = factory.load_config(root)[0]
    635-        signals = factory.landing.land_signals(folder, root, "READY", cfg)
    636-        seen.append(([out[k] for k in keys], verdicts, signals))
    637-    assert "  - REASON: spec" in _ledger_text(tmp_path / "with" / "repo")
    638-    assert "- REASON:" not in _ledger_text(tmp_path / "without" / "repo")
    639-    assert seen[0] == seen[1]
    640-

### Call 2

Command:
    grep -n '"head"' plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8173:        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    plugins/factory/scripts/factory.py:9476:    head = prompt_part("common", "head", rel=rel, root=root) + " "
    plugins/factory/scripts/factory.py:9855:    head = prompt_part("common", "head", rel=rel, root=root) + " "
    plugins/factory/scripts/factory.py:10776:    out["from"] = out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    plugins/factory/scripts/factory.py:10780:        out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    plugins/factory/scripts/factory.py:10815:    out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    plugins/factory/scripts/factory.py:11996:    head = prompt_part("common", "head", rel=rel, root=main)
    plugins/factory/scripts/factory.py:12532:    out: dict = {"seed": seed, "change": None, "worktree": None, "head": None, "issue": None,
    plugins/factory/scripts/run_state.py:202:    out: dict = {"change": folder.name, "rounds": rounds, "decision": decision, "head": tip}

### Call 3

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.15s

### Call 4

Command:
    uv run --group dev ruff format --check tests/test_factory_decisions.py && uv run --group dev ruff check tests/test_factory_decisions.py
Exit: 0
Output:
    1 file already formatted
    All checks passed!

