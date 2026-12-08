# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 81e37d6c-b429-461a-b1e1-bb1f17fa4165
Task: train-resolve

### Call 1

Command:
    git show 55f778b4c605b81a99d75fcefa9caefba839130f -- tests/ .sdlc/work/324-test-gaps-gate-popen/intent.md
Exit: 0
Output:
         assert bad == [], f"{script.name}: shell= at {bad}"


    +def test_a_popen_breaking_a_rule_is_caught() -> None:
    +    """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    +    `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=`, fails."""
    +    source = (
    +        "subprocess.Popen(argv, text=True)\n"
    +        'subprocess.Popen(argv, text=True, encoding="utf-8")\n'
    +        "subprocess.Popen(argv, stdout=out_f)\n"
    +        'subprocess.Popen("echo hi", shell=True)\n'
    +        "Popen(argv, universal_newlines=True)\n"
    +    )
    +    assert _unencoded_text_calls(source) == [1, 5]
    +    assert _shell_calls(source) == [4]
    +
    +
     def _unlf_writes(source: Path | str) -> list[int]:
         """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
         text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes

### Call 2

Command:
    git show c877b5c8760402be6cf6b6198be83ecbdcd46c69 -- tests/test_windows.py .sdlc/work/315-encoding-on-windows/intent.md
Exit: 0
Output:
    +        '    open(p, "w", encoding="utf-8")\n'
    +        "@pytest.fixture(autouse=True)\n"
    +        "def env(p):\n"
    +        "    p.read_text()\n"
    +    )
    +    assert _helper_findings(source, shared) == [
    +        "_git:2",
    +        "_read:7",
    +        "_write:4",
    +        "base:19",
    +        "conftest.py:_shared:2",
    +        "conftest.py:env:5",
    +        "plugin:16",
    +    ]
    +    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []
    +
    +
     def test_every_script_is_a_windows_script() -> None:
         """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
         rules, so a module split out later fails here until it is listed."""

### Call 3

Command:
    git show --stat b242919591fc1ba1a8c7cb1062c95337a8581212 df605691dc81f503dd99e8e8003ccf7e5afbc598
Exit: 0
Output:
     plugins/factory/agents/reviewer-ui.md              |    4 +-
     plugins/factory/agents/reviewer-ux.md              |    4 +-
     plugins/factory/scripts/factory.py                 |  118 +-
     plugins/factory/skills/build/SKILL.md              |    3 +-
     round-check.sh                                     |   37 +
     scripts/factory_records.py                         |   22 +-
     scripts/retro.py                                   |   50 +-
     scripts/sdlc.py                                    |    3 +
     tests/test_config_resolution.py                    |   14 +
     tests/test_factory.py                              |   12 +
     tests/test_factory_docs.py                         |   12 +
     tests/test_factory_gate.py                         |  182 ++
     tests/test_hand_gate.py                            |   23 +-
     tests/test_land.py                                 |    5 +-
     tests/test_modules.py                              |   30 +-
     tests/test_retro.py                                |   70 +-
     tests/test_round_tests.py                          |  397 +++
     tests/test_skills.py                               |   11 +-
     tests/test_windows.py                              |    1 +
     74 files changed, 7902 insertions(+), 104 deletions(-)

### Call 4

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 90%]
    ......................                                                   [100%]
    238 passed in 3.74s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 2.18s

### Call 6

Command:
    uv run --group dev ruff check tests/test_windows.py && uv run --group dev ruff format --check tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 7

Command:
    ! grep -nE "^(<<<<<<<|=======|>>>>>>>)" tests/test_windows.py
Exit: 0
Output:
    (Bash completed with no output)

