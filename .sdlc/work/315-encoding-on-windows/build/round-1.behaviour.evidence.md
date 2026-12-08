# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: db1f2ed2-778b-46b7-b38f-b3c91a071600
Task: review

### Call 1

Command:
    cd .sdlc/work/315-encoding-on-windows; ls -R .; git -C ../../.. log --oneline -5; git -C ../../.. status --short; git -C ../../.. diff main...HEAD --stat
Exit: 0
Output:
     M tests/test_adoption.py
     M tests/test_autopilot.py
     M tests/test_bugs.py
     M tests/test_evals.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_gate_queue.py
     M tests/test_modules.py
     M tests/test_next_up.py
     M tests/test_readiness.py
     M tests/test_register_lands.py
     M tests/test_sdlc.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
    ?? .sdlc/work/315-encoding-on-windows/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && cat .sdlc/work/315-encoding-on-windows/{intent.md,plan.md,notes.md,build/round-1.md,build/round-1.gate.md}; ls .sdlc/work/315-encoding-on-windows
Exit: 0
Output:
        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/315-encoding-on-windows/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    build
    intent.md
    notes.md
    plan.md
    runs

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/315-encoding-on-windows && git diff
Exit: 0
Output:
    -        return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    -
         try:
             if (folder / SPEC_DRAFT).is_file():
                 return True
    -        if (read_step(text_of(folder / STEP)) or {}).get("step") == "spec":
    +        if (read_step(_text_or_empty(folder / STEP)) or {}).get("step") == "spec":
                 return True
    -        ids = text_of(folder / SPEC_SESSIONS).split()
    +        ids = _text_or_empty(folder / SPEC_SESSIONS).split()
             if not ids:
                 return False
    -        text = text_of(folder / COSTS)
    +        text = _text_or_empty(folder / COSTS)
         except OSError:
             return False
         return ids[-1] not in {row.get("session") for row in _json_rows(text)}
    @@ -538,15 +542,11 @@ def reading(folder: Path) -> dict:
    ...
    </persisted-output>

### Call 4

Command:
    git diff -- scripts/factory_records.py tests/test_windows.py tests/test_modules.py tests/conftest.py
Exit: 0
Output:
    +        "def test_a(p):\n"
    +        "    _git(p)\n"
    +        "    _write(p)\n"
    +        "    _fine(p)\n"
    +        "    _shared(p)\n"
    +        "def test_b(p):\n"
    +        "    _unreached(p)\n"
    +    )
    +    shared = 'def _shared(p):\n    open(p, "w", encoding="utf-8")\n'
    +    assert _helper_findings(source, shared) == [
    +        "_git:2",
    +        "_read:7",
    +        "_write:4",
    +        "conftest.py:_shared:2",
    +    ]
    +
    +
     def test_every_script_is_a_windows_script() -> None:
         """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
         rules, so a module split out later fails here until it is listed."""

### Call 5

Command:
    grep -n "read_text\|read_bytes\|open(" scripts/factory_records.py; grep -n "def _git\b" -A8 tests/test_sdlc.py; grep -n "def test_mark_spec_records" -B3 -A25 tests/test_sdlc.py
Exit: 0
Output:
    3251-    rel = f".sdlc/work/{UPGRADE_NAME}/spec.md"
    3252-    blob = _git(root, "hash-object", rel)
    3253-    assert (code, out) == (0, {"change": UPGRADE_NAME, "spec_hash": blob, "refusals": []})
    3254-    assert _git(root, "cat-file", "blob", blob) == MARKED_SPEC.strip()
    3255-    after = (folder / "intent.md").read_text(encoding="utf-8")
    3256-    assert after == before.replace("depends_on: [003]\n", f"depends_on: [003]\nspec_hash: {blob}\n")
    3257-    assert "id: 012\n" in after
    3258-
    3259-    (folder / "spec.md").write_text(
    3260-        MARKED_SPEC + "2. **R2.** So does this.\n", encoding="utf-8", newline="\n"
    3261-    )
    3262-    code, out = _mark(root, capsys)
    3263-    again = _git(root, "hash-object", rel)
    3264-    assert code == 0 and out["spec_hash"] == again != blob
    3265-    text = (folder / "intent.md").read_text(encoding="utf-8")
    3266-    assert text == before.replace("depends_on: [003]\n", f"depends_on: [003]\nspec_hash: {again}\n")
    3267-
    3268-
    3269-@pytest.mark.portable
    3270-@pytest.mark.parametrize(

### Call 6

Command:
    env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev python -c "import locale; print(locale.getpreferredencoding(False))"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ISO8859-1

### Call 7

Command:
    env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 61.98s (0:01:01)

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "helper"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 93%]
    .....                                                                    [100%]
    77 passed, 139 deselected in 3.67s

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.20s

### Call 10

Command:
    uv run --group dev python -B -c "
    import subprocess, sys
    sys.path.insert(0, 'tests')
    import test_windows as w
    show = lambda p: subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True, encoding='utf-8', check=True).stdout
    found = w._helper_findings(show('tests/test_sdlc.py'), show('tests/conftest.py'))
    print(len(found), found)
    "
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    9 ['_change:194', '_change:196', '_first_build:268', '_first_build:272', '_git:738', '_repo:752', '_repo:753', '_repo:756', '_upgraded_build:334']

### Call 11

Command:
    git status --short | grep -v '^ M'
Exit: 0
Output:
    ?? .sdlc/work/315-encoding-on-windows/

