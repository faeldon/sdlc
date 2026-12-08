# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea186b94-3861-4b7d-9342-d8cae57dd223
Task: train-resolve

### Call 1

Command:
    git show 55f778b4c605b81a99d75fcefa9caefba839130f -- .sdlc/work/324-test-gaps-gate-popen/intent.md tests/test_windows.py && git show --stat 55f778b4c605b81a99d75fcefa9caefba839130f
Exit: 0
Output:
     .../324-test-gaps-gate-popen/build/round-1.files   |   2 +
     .../324-test-gaps-gate-popen/build/round-1.gate.md |  94 ++++++
     .../work/324-test-gaps-gate-popen/build/round-1.md |  32 ++
     .sdlc/work/324-test-gaps-gate-popen/decision.md    |  15 +
     .sdlc/work/324-test-gaps-gate-popen/findings.md    |  28 ++
     .sdlc/work/324-test-gaps-gate-popen/intent.md      |  71 +++++
     .../reviews/round-1/behaviour.md                   |  39 +++
     .../reviews/round-1/code.md                        |  22 ++
     .../reviews/round-1/docs.md                        |  13 +
     .../runs/approver.sessions                         |   1 +
     .../324-test-gaps-gate-popen/runs/builder.sessions |   1 +
     .../work/324-test-gaps-gate-popen/runs/costs.jsonl |   5 +
     .../324-test-gaps-gate-popen/runs/land-step.md     |   6 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/324-test-gaps-gate-popen/runs/step.md   |   6 +
     tests/test_land.py                                 |  25 ++
     tests/test_windows.py                              |  43 ++-
     21 files changed, 1010 insertions(+), 7 deletions(-)

### Call 2

Command:
    git show --stat df605691dc81f503dd99e8e8003ccf7e5afbc598 && git show df605691dc81f503dd99e8e8003ccf7e5afbc598 -- tests/test_windows.py plugins/factory/scripts && git show --stat b242919591fc1ba1a8c7cb1062c95337a8581212 && git show b242919591fc1ba1a8c7cb1062c95337a8581212 -- tests/test_windows.py
Exit: 0
Output:
     .../runs/arbiter.sessions                          |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |  16 +
     .../316-accept-stops-counted-right/runs/held.md    |   6 +
     .../runs/land-step.md                              |   6 +
     .../runs/mend-causes                               |   1 +
     .../316-accept-stops-counted-right/runs/mended     |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../316-accept-stops-counted-right/runs/step.md    |   6 +
     docs/REFERENCE.md                                  |  13 +-
     plugins/factory/scripts/factory.py                 |  27 +-
     plugins/factory/scripts/landing.py                 |  33 +-
     scripts/factory_records.py                         |  14 +-
     tests/test_land.py                                 |  55 ++
     tests/test_modules.py                              |   4 +-
     45 files changed, 2398 insertions(+), 27 deletions(-)

### Call 3

Command:
    git show 73c5df03 -- tests/test_windows.py && git log --oneline -8 HEAD && git log --oneline -6 73c5df03 && git log -p -S'ast.AST' --oneline -5 73c5df03 -- tests/test_windows.py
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
         """299: every Python script the plugin runs, core's and the factory's, and this repo's own
         the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split

### Call 4

Command:
    git show HEAD:tests/test_windows.py | grep -n "ast.AST\|def _unlf_writes\|def _calls" ; git show 73c5df03~1:tests/test_windows.py | grep -n "ast.AST\|def _unlf_writes\|def _calls"; grep -rn "_unlf_writes\|test_windows" tests/*.py .sdlc/*.py
Exit: 0
Output:
    207:def _calls(path: Path | str, name: str) -> list[ast.Call]:
    243:def _unlf_writes(source: Path | str) -> list[int]:
    207:def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
    210:    if isinstance(path, ast.AST):
    247:def _unlf_writes(source: Path | str | ast.AST) -> list[int]:
    320:def _unencoded_in(node: ast.AST) -> list[int]:
    343:def _names_used(node: ast.AST) -> set[str]:
    tests/test_hand_gate.py:876:    """Top-level function `name` in `path`, docstring dropped, as `test_windows.py` compares."""
    tests/test_round_tests.py:244:        "tests/test_modules.py", "tests/test_windows.py", "tests/test_suite_shape.py",
    tests/test_windows.py:259:def _unlf_writes(source: Path | str) -> list[int]:
    tests/test_windows.py:275:def _unlf_writes(source: Path | str | ast.AST) -> list[int]:
    tests/test_windows.py:295:    bad = _unlf_writes(script)
    tests/test_windows.py:311:    assert _unlf_writes(source) == [1, 2, 3, 8]
    .sdlc/round-tests.py:52:    "tests/test_windows.py",

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 45%]
    ........................................................................ [ 90%]
    ................                                                         [100%]
    160 passed in 21.92s

### Call 6

Command:
    git show 55f778b4c605b81a99d75fcefa9caefba839130f -- tests/test_land.py
Exit: 0
Output:
    +    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    +    _git(root, "add", "elsewhere.txt")
    +    _git(root, "commit", "-q", "-m", "main moves on")
    +    out = _stack(root, tree, capsys)
    +    assert (out["state"], out["round"]) == ("stacked", 1), out
    +    record = factory.land_gate_path(_folder(tree), 1)
    +    _forge(record, "GATE", factory.landed_build(tree))
    +    forged = record.read_bytes()
    +    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    +    assert code == 1, out
    +    assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    +    assert not marker.exists(), "the check never ran"
    +    assert record.read_bytes() == forged, "never appended to"
    +    record.unlink()
    +    assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0 and marker.exists()
    +
    +
     @needs_uv
     @pytest.mark.parametrize("how", ["failed", "held", "stale", "edited"])
     def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:

### Call 7

Command:
    ! grep -nE "^(<<<<<<<|=======|>>>>>>>)|ast\.AST \||\| ast\.AST" tests/test_windows.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    git log --oneline HEAD..73c5df03
Exit: 0
Output:
    73c5df03 Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    7caf84b9 A build round's gate runs only what the round's diff can affect
    cdedf5c0 Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks
    ae64db8d Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 20.88s

### Call 10

Command:
    uv run --group dev ruff check --no-cache tests/test_windows.py && uv run --group dev ruff format --no-cache --check tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

