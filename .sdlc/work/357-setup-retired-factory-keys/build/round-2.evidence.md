# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 20a0e164-ae5c-4c89-b19b-f22e0f71bc14
Task: rework

### Call 1

Command:
    grep -n "test_a_release_that_changed_nothing_leaves_no_nudge" -A30 tests/test_setup_lifecycle.py | head -45; grep -n "scaffold\|def _scaffold\|_set_up_fixture" tests/test_setup_lifecycle.py | head
Exit: 0
Output:
    796-    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    797-    capsys.readouterr()
    798-    assert sdlc.cmd_readiness(repo) == 0
    799-    out = json.loads(capsys.readouterr().out)
    800-    assert out["complete"] is True, [i for i in out["items"] if i["status"] not in ("ok", "n/a")]
    801-    assert sdlc.setup_nudge(repo) is None
    802-    assert "■ Setup" not in _status(repo, capsys)
    803-
    804-
    805-def test_a_release_that_changed_a_default_nudges_until_setup_records(
    806-    repo: Path, plugin: Path, monkeypatch
    807-) -> None:
    808-    """R2, R4: a changed default under an older record keeps today's line until `record` runs;
    809-    no config, no record and an unreadable record keep their own."""
    810-    assert "no record" in sdlc.setup_nudge(repo)
    811-    _record(repo)
    812-    assert sdlc.setup_nudge(repo) is None
    813-    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    814-    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    791:        ["sh", str(ROOT / "evals" / "scaffold.sh"), "set-up"],

### Call 2

Command:
    grep -n "def test_a_deprecated_factory_key_is_reported" -A26 tests/test_setup_lifecycle.py
Exit: 0
Output:
    395-    _factory_on_main(repo, FACTORY_TEXT)
    396-    found = sdlc.drift(repo)
    397-    (entry,) = [e for e in found["report"] if e["what"] == "factory"]
    398-    assert entry["class"] == "deprecated" and entry["where"] == f"{FACTORY}: gate_jobs"
    399-    assert (entry["line"], entry["text"]) == (2, "gate_jobs = 3   # two gates swapped")
    400-    assert (entry["now"], entry["until"]) == ("[machine] slots", "1.16.0")
    401-    assert "1.16.0" in entry["detail"] and "[machine] slots" in entry["fix"]
    402-    assert not any(e["what"] == "factory" for e in found["breaking"])
    403-    capsys.readouterr()
    404-    assert sdlc.cmd_readiness(repo) == 0
    405-    assert json.loads(capsys.readouterr().out)["complete"] is False
    406-    _factory_on_main(repo, "gate_jobs = 1\n")
    407-    (entry,) = _factory_entries(sdlc.drift(repo))
    408-    assert "changes nothing" in entry["fix"], entry["fix"]
    409-
    410-
    411-def test_a_retired_factory_key_is_breaking(repo, plugin, monkeypatch) -> None:
    412-    """357 R3: at or past the key's `until`, the plugin no longer reads it: `breaking`, no
    413-    class."""
    414-    _factory_on_main(repo, FACTORY_TEXT)

### Call 3

Command:
    uv run python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_setup_lifecycle.py")
    s = p.read_text(encoding="utf-8")
    old = '''def test_a_deprecated_factory_key_is_reported(repo, plugin, capsys) -> None:
        """357 R2: a listed key the base branch's `factory.toml` sets, while the plugin is older than
        its `until`, is one `report` entry with its line, what replaces it and when it stops being
        read; and setup isn't `complete` while it stands."""
        _record(repo)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "record")
        _factory_on_main(repo, FACTORY_TEXT)
    '''
    new = '''def test_a_deprecated_factory_key_is_reported(repo, plugin) -> None:
        """357 R2: a listed key the base branch's `factory.toml` sets, while the plugin is older than
        its `until`, is one `report` entry with its line, what replaces it and when it stops being
        read."""
        _factory_on_main(repo, FACTORY_TEXT)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert not any(e["what"] == "factory" for e in found["breaking"])
        capsys.readouterr()
        assert sdlc.cmd_readiness(repo) == 0
        assert json.loads(capsys.readouterr().out)["complete"] is False
        _factory_on_main(repo, "gate_jobs = 1\\n")
        (entry,) = _factory_entries(sdlc.drift(repo))
        assert "changes nothing" in entry["fix"], entry["fix"]
    '''
    new = '''    assert not any(e["what"] == "factory" for e in found["breaking"])
        _factory_on_main(repo, "gate_jobs = 1\\n")
        (entry,) = _factory_entries(sdlc.drift(repo))
        assert "changes nothing" in entry["fix"], entry["fix"]


    def test_a_deprecated_factory_key_keeps_setup_incomplete(tmp_path, monkeypatch, capsys) -> None:
        """357 R2: on the setup case's fixture, which `readiness` calls complete, `gate_jobs`
        committed to the base branch's `factory.toml` makes it incomplete."""
        repo = tmp_path / "set-up"
        repo.mkdir()
        subprocess.run(
            ["sh", str(ROOT / "evals" / "scaffold.sh"), "set-up"],
            cwd=repo, check=True, capture_output=True, encoding="utf-8",
        )  # fmt: skip
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.1.0")
        _record(repo)

        def complete() -> bool:
            capsys.readouterr()
            assert sdlc.cmd_readiness(repo) == 0
            return json.loads(capsys.readouterr().out)["complete"]

        assert complete() is True
        _factory_on_main(repo, FACTORY_TEXT)
        assert complete() is False
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\\n")
    EOF
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "deprecated_factory" 2>&1 | tail -15
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 58, in <module>
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py", line 1047, in write_text
        with self.open(mode='w', encoding=encoding, errors=errors, newline=newline) as f:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py", line 1013, in open
        return io.open(self, mode, buffering, encoding, errors, newline)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ValueError: illegal newline value: \n

    no tests ran in 0.01s

### Call 4

Command:
    wc -l tests/test_setup_lifecycle.py && grep -c "def test_a_deprecated_factory_key" tests/test_setup_lifecycle.py
Exit: 0
Output:
           0 tests/test_setup_lifecycle.py
    0

### Call 5

Command:
    git checkout HEAD -- tests/test_setup_lifecycle.py && wc -l tests/test_setup_lifecycle.py && grep -n "# ── R8: reset" tests/test_setup_lifecycle.py
Exit: 0
Output:
         856 tests/test_setup_lifecycle.py
    364:# ── R8: reset ───────────────────────────────────────────────────────────────────────────────

### Call 6

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "factory or proposes_removing" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert '.sdlc/factory.toml' in []
    E        +  where [] = <function setup_uncommitted at 0x109889b20>(PosixPath('<tmp>/pytest-of-<user>/pytest-442/test_a_removed_factory_key_wai1/repo'))
    E        +    where <function setup_uncommitted at 0x109889b20> = sdlc.setup_uncommitted
    1 failed, 7 passed, 60 deselected in 2.90s

### Call 7

Command:
    uv run --group dev ruff format scripts/sdlc.py tests/test_setup_lifecycle.py && uv run --group dev ruff check scripts/sdlc.py tests/test_setup_lifecycle.py && git diff --stat tests/test_setup_lifecycle.py
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
     tests/test_setup_lifecycle.py | 161 ++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 161 insertions(+)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_round_tests.py tests/test_machine.py -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    ................................................                         [100%]
    264 passed in 112.16s (0:01:52)

