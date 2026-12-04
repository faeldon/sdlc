# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 742c7b2d-d9e8-431d-ad05-6c274fdae844
Task: rework

### Call 1

Command:
    grep -n "_on_main\|UI_TOML\|^UI\|paths = " tests/test_factory_ui.py | head -15; sed -n 804,812p plugins/factory/scripts/factory.py
Exit: 0
Output:
    23:    _on_main,
    35:UI = '[ui]\nserve = "serve {port}"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'
    40:    _on_main(root, '[ui]\nserve = "serve {port}"\npaths = ["web/"]\n')
    51:    _on_main(root, UI)
    76:    _on_main(root, UI)
    211:    _on_main(root, toml)
    295:    _on_main(root, toml)
    300:    _on_main(root, toml.replace('fixture = "fixtures/drafts"\n', ""))
    330:    _on_main(root, toml)
        return out, warnings


    def _ui(root: Path) -> tuple[dict, list[str]]:
        """`[ui]` as the base branch holds it: the dev server a UI review starts runs unasked once the
        run is approved, so a change can't name its own."""
        return _ui_table(_base_factory(root).get("ui", {}))

### Call 2

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    @pytest.mark.portable
    def test_an_answer_added_to_an_unvouched_record_records_nothing(tmp_path, capsys, monkeypatch):
        """257 R2: a record whose ledger line is gone is no record the script wrote: the next answer
        leaves it as it was, so the round reads in full."""
        root = _change(tmp_path)
        folder = _answering(root, monkeypatch)
        _decide(root, capsys, "D1")
        record = folder / "build" / "round-2.answered.md"
        before = record.read_text(encoding="utf-8")
        ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
        kept = [x for x in ledger.read_text(encoding="utf-8").splitlines() if ".answered.md" not in x]
        ledger.write_text("".join(f"{x}\n" for x in kept), encoding="utf-8")
        assert not factory.vouched(root, folder, record)
        out = _decide(root, capsys, "D2")
        assert out["answered"] is False
        assert record.read_text(encoding="utf-8") == before
    EOF
    cat >> tests/test_factory_loop.py <<'EOF'


    UI_TOML = '[ui]\nserve = "serve {port}"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'


    @pytest.mark.parametrize(
        "earlier, answered, joins",
        [([], "web/page.html", True), (["web/page.html"], "src/b.py", False)],
        ids=["on-ui-paths", "off-ui-paths"],
    )
    def test_the_ui_reviewers_join_an_answer_round_by_its_delta(
        tmp_path, capsys, monkeypatch, earlier, answered, joins
    ) -> None:
        """257 R3: in a run the `[ui]` reviewers join, a narrowed round holds `ui` and `ux` when its
        delta touches `[ui] paths`, and neither when it doesn't."""
        root = _change(tmp_path)
        _on_main(root, UI_TOML)
        for path in earlier:
            _touch(root, path)
        _answered_round(root, capsys, monkeypatch, answered)
        out = _verdicts(root, capsys)
        assert {"ui", "ux"} <= set(out["reviewers"]), "the run's [ui] joins"
        assert out["answered"]["narrowed"] is True, out["answered"]
        held = {"ui", "ux"} & set(out["missing"])
        assert held == ({"ui", "ux"} if joins else set())
        assert "security" not in out["missing"]


    def test_an_answer_round_starting_a_restart_reviews_in_full(tmp_path, capsys, monkeypatch):
        """257 R4: an answer that wrote a restart's own round has round N-1 before the run's
        `first`, so it is no settled round of this run: the whole list."""
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        code, out = _restart(root, capsys)
        assert code == 0, out
        _run(capsys, factory.cmd_snapshot, root, "008", 3)
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        reply = "Answered it.\n" + EVIDENCE
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"] is True, out
        _run(capsys, factory.cmd_snapshot, root, "008", 4)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["first"]) == ("review", 4, 4)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "round 3 isn't a settled round of this run"
    EOF
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    s = s.replace("    _main_moves,\n", "    _main_moves,\n    _on_main,\n", 1)
    s = s.replace("    _step,\n", "    _step,\n    _touch,\n", 1)
    s = s.replace("from factory_helpers import (\n    ANSWER_LEDGER,\n", "from factory_helpers import (\n    ANSWER_LEDGER,\n    EVIDENCE,\n", 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check -q --fix tests; uv run --group dev ruff format -q tests; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py -k "ui_reviewers_join_an_answer or starting_a_restart or unvouched_record" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E       AssertionError: {'round': 2, 'narrowed': False, 'decisions': ['D1'], 'delta': ['web/page.html'], ...}
    E       assert False is True
    1 failed, 3 passed, 236 deselected in 5.94s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "on-ui-paths" 2>&1 | grep -E "why" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q -vv tests/test_factory_loop.py -k "on-ui-paths" 2>&1 | grep -E "'why'" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --group dev pytest -q -vv tests/test_factory_loop.py -k "on-ui-paths" 2>&1 | grep -iE "settled|besides|snapshot|sensitive|past|no reviewer" | head -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "ui_reviewers_join_an_answer" 2>&1 | grep -E "^E|FAILED" | head
Exit: 0
Output:
    E       AssertionError: {'round': 2, 'narrowed': False, 'decisions': ['D1'], 'delta': ['web/page.html'], ...}
    E       assert False is True
    FAILED tests/test_factory_loop.py::test_the_ui_reviewers_join_an_answer_round_by_its_delta[on-ui-paths]

### Call 7

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    old = '''    [([], "web/page.html", True), (["web/page.html"], "src/b.py", False)],'''
    assert old in s
    s = s.replace(old, '''    [(["web/index.html"], "web/page.html", True), (["web/index.html"], "src/b.py", False)],''')
    s = s.replace('''    delta touches `[ui] paths`, and neither when it doesn't."""''', '''    delta touches `[ui] paths`, and neither when it doesn't. Round 1 touches `web/` too, so the UI
        reviewers ran it and it is settled."""''')
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff format -q tests; uv run --group dev ruff check -q tests; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py -k "ui_reviewers_join_an_answer or starting_a_restart or unvouched_record"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 236 deselected in 4.24s

### Call 8

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory-257.bak && python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    a = '            calls.update(UI_REVIEWERS)\n'
    b = 'n - 1 < first or '
    assert a in s and b in s
    s = s.replace(a, '            pass\n').replace(b, '')
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "ui_reviewers_join_an_answer or starting_a_restart" 2>&1 | tail -4; cp /tmp/factory-257.bak plugins/factory/scripts/factory.py && git diff --stat plugins/factory/scripts/factory.py
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_the_ui_reviewers_join_an_answer_round_by_its_delta[on-ui-paths]
    FAILED tests/test_factory_loop.py::test_an_answer_round_starting_a_restart_reviews_in_full
    2 failed, 1 passed, 128 deselected in 2.99s
     plugins/factory/scripts/factory.py | 193 +++++++++++++++++++++++++++++++++++--
     1 file changed, 186 insertions(+), 7 deletions(-)

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 90%]
    ........................                                                 [100%]
    240 passed in 24.88s

### Call 10

Command:
    uv run --group dev ruff check tests plugins && uv run --group dev ruff format --check tests plugins && git log --oneline -1
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    162 files already formatted
    ada30d5 File 2026-12-04-31

## Run 2

Session: 742c7b2d-d9e8-431d-ad05-6c274fdae844
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py -k "ui_reviewers_join_an_answer or starting_a_restart or unvouched_record"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 236 deselected in 7.00s

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 90%]
    ........................                                                 [100%]
    240 passed in 71.12s (0:01:11)

### Call 3

Command:
    uv run --group dev ruff check tests plugins
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 4

Command:
    uv run --group dev ruff format --check tests plugins
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    162 files already formatted

