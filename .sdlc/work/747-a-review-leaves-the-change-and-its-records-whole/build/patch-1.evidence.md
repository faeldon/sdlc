# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 633c9703-a2d8-472d-a69d-0bde0b995a77
Task: patch

### Call 1

Command:
    grep -n "FAILED\|Error\|error" .sdlc/work/747-*/build/land-1.gate.md | head -40; wc -l .sdlc/work/747-*/build/land-1.gate.md
Exit: 0
Output:
    64:    tests/test_land_base.py:1078: AssertionError
    66:    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    74:    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    82:    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
    92:    ##[error]Process completed with exit code 1.
    94:    FAILED tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated - assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    95:    FAILED tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped - assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    96:    FAILED tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted - assert "Your command...tree's index." == 'Your command...ng before it.'
          98 .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/land-1.gate.md

### Call 2

Command:
    grep -n 'prompt_part("mend"\|endswith(told)\|"before"' tests/test_land_base.py tests/test_land.py; grep -n "^def test_a_landing_bare_changes\|^def test_a_landing_unrun_pass\|^def test_a_landing_reply_with_no_verdict" tests/test_land.py tests/test_land_base.py
Exit: 0
Output:
    tests/test_land_base.py:1000:    told = factory.prompt_part("mend", "no-verdict")
    tests/test_land_base.py:1013:    assert "Review landing round 1" in prompt and prompt.endswith(told), prompt
    tests/test_land_base.py:1038:    assert calls[0][calls[0].index("-p") + 1] == factory.prompt_part("mend", "no-change")
    tests/test_land_base.py:1078:    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
    tests/test_land.py:1993:@pytest.mark.parametrize("when", ["before", "between"])
    tests/test_land.py:2001:    if when == "before":
    tests/test_land_base.py:985:def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(
    tests/test_land_base.py:1020:def test_a_landing_bare_changes_is_mended_never_arbitrated(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land_base.py:1048:def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:

### Call 3

Command:
    sed -n 998,1006p tests/test_land_base.py; sed -n 1074,1079p tests/test_land_base.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
        told = factory.prompt_part("mend", "no-verdict")
        calls = _replies(monkeypatch, unread)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0, out
        assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to give its verdict"
        assert calls[0][calls[0].index("-p") + 1] == told
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0 and "unrun" not in out, out
        [(argv, commands, weight)] = seen
        assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
        assert commands is None and weight > 0, "held whole, with no per-command wrapper"

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land_base.py::test_a_landing_bare_changes_is_mended_never_arbitrated tests/test_land_base.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_land_base.py::test_a_landing_unrun_pass_is_mended_not_counted 2>&1 | tail -3; uv run --group dev ruff check tests/test_land_base.py && uv run --group dev ruff format --check tests/test_land_base.py
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 13.12s
    All checks passed!
    1 file already formatted

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 747 2>&1 | grep -E "FAILED|passed|failed|Validation|red|green" | tail -12
Exit: 0
Stages: 1 0 0
Output:
    8 passed, 783 deselected in 1.62s
                inputs = remote_gate.reduced_changed(changed)
    FAILED tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would - AssertionError:
    1 failed, 1812 passed, 26 skipped in 197.30s (0:03:17)
    FAILED tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would - AssertionError:
    Remote gate red (red at gate (1): pytest): run 52851714774

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would 2>&1 | tail -40
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.29s

### Call 7

Command:
    grep -n "def test_the_runner_leaves_out_what_the_round_would" -A40 tests/test_remote_gate.py | head -50
Exit: 0
Stages: 0 0
Output:
    574-        assert round_gate.left_out(runner) == round_gate.left_out(changed), changed
    575-        assert set(inputs[0].splitlines()) <= set(every), changed
    576-    assert len(remote_gate.reduced_changed("\n".join(mix))[0]) < 1000
    577-
    578-
    579-def test_the_dispatch_passes_the_four_inputs(world, capsys, fake_time) -> None:
    580-    """R8: the dispatch names the scratch commit, the gate's id and the cut `changed`."""
    581-    code, out = _gate(world, capsys, SDLC_CHANGED="README.md\nscripts/retro.py")
    582-    assert code == 0, out
    583-    [dispatch] = [c for c in _gh_calls(world) if c[:2] == ["workflow", "run"]]
    584-    fields = dict(a.split("=", 1) for a in dispatch if "=" in a)
    585-    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    586-    assert fields["ref"] == created[1] and created[2].endswith("/" + fields["id"])
    587-    assert fields["changed"] == "scripts/retro.py" and fields["changed_set"] == "true"
    588-    assert dispatch[dispatch.index("--ref") : dispatch.index("--ref") + 2] == ["--ref", "main"]
    589-
    590-
    591-# R9
    592-
    593-

### Call 8

Command:
    git status --short | grep -E "remote_gate|round_gate" ; grep -n "remote_gate\|round_gate\|CHANGED_MAX" plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    548:CHANGED_MAX = 16384
    1779:    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1790:    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1791:        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1812:    elif len(joined.encode("utf-8")) > CHANGED_MAX:

## Run 2

Session: 633c9703-a2d8-472d-a69d-0bde0b995a77
Task: patch-fix

### Call 1

Command:
    grep -n "FAILED\|Error\|error\|Scope\|From" .sdlc/work/747-*/build/patch-1.gate.md | head -40; wc -l .sdlc/work/747-*/build/patch-1.gate.md
Exit: 0
Output:
    7:Scope: round
    48:    E           AssertionError:
    70:    tests/test_remote_gate.py:574: AssertionError
    72:    FAILED tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would - AssertionError:
    97:    ##[error]Process completed with exit code 1.
    99:    FAILED tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would - AssertionError:
         100 .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/patch-1.gate.md

### Call 2

Command:
    sed -n 1,75p .sdlc/work/747-*/build/patch-1.gate.md
Exit: 0
Output:
        E                   'tests/test_close_lock.py',
        E                   'tests/test_land.py',
        E             -     'tests/test_land_base.py',
        E                   'tests/test_land_checks.py',
        E                   'tests/test_land_question.py',
        E                   'tests/test_retro.py',
        E                   'tests/test_train.py',
        E                   'tests/test_train_gate.py',
        E                   'tests/test_train_loop.py',
        E                   'tests/test_train_marshal.py',
        E                   'tests/test_train_patch.py',
        E                   'tests/test_train_resolve.py',
        E               ]

        tests/test_remote_gate.py:574: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would - AssertionError:
        assert ['tests/test_...rain.py', ...] == ['tests/test_...etro.py', ...]

          At index 2 diff: 'tests/test_land_checks.py' != 'tests/test_land_base.py'

### Call 3

Command:
    ls scripts/ tests/ | grep -E "round_gate|remote_gate"; grep -rn "def left_out\|def reduced_changed\|^TRIGGERS\|def shard_command" --include=*.py . | grep -v "/.venv/" | head
Exit: 0
Output:
    remote_gate.py
    round_gate.py
    test_remote_gate.py
    test_round_gate.py
    plugins/factory/scripts/landing.py:660:def left_out_reviewers(folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:16909:def left_out_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:16935:def left_out_of(root: Path, folder: Path, n: int | None) -> list[dict]:
    tests/remote_gate.py:259:def reduced_changed(changed: str | None) -> tuple[str, str]:
    tests/remote_gate.py:381:def shard_command(
    tests/round_gate.py:33:TRIGGERS: dict[str, tuple[str, ...]] = {
    tests/round_gate.py:88:def left_out(changed: str | None) -> list[str]:

### Call 4

Command:
    sed -n 1,130p tests/round_gate.py; sed -n 255,285p tests/remote_gate.py
Exit: 0
Output:
        return "\n".join(dict.fromkeys(line for line in changed.splitlines() if line in keep)), "true"


    def runner_changed(changed: str, changed_set: str) -> str | None:
        """`SDLC_CHANGED` on the runner, from the two inputs: None leaves it unset."""
        return changed if changed_set == "true" else None


    def suite_files(root: Path) -> list[tuple[str, int]]:
        """Every file pytest's default `python_files` patterns match under the `testpaths` of
        `root`'s `pyproject.toml`, by its repo path, with its size, sorted; a folder pytest never
        enters (a dot folder, `__pycache__`) is skipped."""
        config = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        paths = config.get("tool", {}).get("pytest", {}).get("ini_options", {}).get("testpaths", ["."])
        found: dict[str, int] = {}
        for top in paths:
            for pattern in ("test_*.py", "*_test.py"):
                for path in (root / top).rglob(pattern):
                    rel = path.relative_to(root)
                    if any(p.startswith(".") or p == "__pycache__" for p in rel.parts[:-1]):

### Call 5

Command:
    sed -n 375,440p tests/remote_gate.py
Exit: 0
Output:
            except ValueError:
                continue
            if case.get("file"):
                found[case.get("file")] = found.get(case.get("file"), 0.0) + seconds
        return found


    def head_message(root: Path) -> str:
        """The message of `root`'s `HEAD`, the scratch commit `actions/checkout` checked out; empty
        when git can't say."""
        done = subprocess.run(
            ["git", "log", "-1", "--format=%B"], cwd=root, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
        )  # fmt: skip
        return done.stdout if not done.returncode else ""


    def shard(i: int, n: int, root: Path, env: dict[str, str]) -> int:
        """Run shard `i` of `n`, pytest's exit its own; a shard with no files passes, never running
        the whole suite in their place. A scratch commit naming `Failed:` ids runs them alone, as

### Call 6

Command:
    sed -n 340,380p tests/remote_gate.py; grep -n "^IMPACT_PATH\|^TIMES_PATH" tests/remote_gate.py; ls .sdlc/work/747-*/build/
Exit: 0
Output:
        return m, changed


    165:TIMES_PATH = "tests/remote_gate_times.json"
    172:IMPACT_PATH = "tests/remote_gate_impact.json"
    base-shots.md
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 7

Command:
    head -20 .sdlc/work/747-*/intent.md | grep -in "impact"; grep -n "impact" .sdlc/work/747-*/spec.md | head; cat .sdlc/work/747-*/build/patch-1.ask.md | head -30
Exit: 0
Stages: 0 0
Output:
    5:impact: patch
    OPENED-BY: train 2026-12-30T19:07:21Z
    CAUSE: gate
    GATE: 747-a-review-leaves-the-change-and-its-records-whole/build/land-1.gate.md attempt 1
    BASE-TREE: cb8474ca47373938daec16de70b971976172d40e

### Call 8

Command:
    sed -n 545,553p tests/test_remote_gate.py; grep -n "^import\|^from\|^remote_gate\|^round_gate\|^ROOT" tests/test_remote_gate.py | head -20; grep -n "def shares" -A12 tests/impact_gate.py | head -16
Exit: 0
Stages: 0 0
Output:
    24:from types import SimpleNamespace
    26:import fake_gh
    27:import impact_gate
    28:import pytest
    29:import remote_gate
    30:import round_gate
    31:import yaml
    225:def shares(m: dict, changed: list[str]) -> dict[str, float]:
    226-    """For each file the map holds tests of, the share of their seconds `changed` keeps: 1.0 when
    227-    nothing is cut, 0.0 when everything is; by count where the seconds sum to nothing."""
    228-    out = cut(m, changed)
    229-    total: dict[str, float] = {}
    230-    kept: dict[str, float] = {}
    231-    counts: dict[str, list[int]] = {}
    232-    for test, record in m["tests"].items():
    233-        file = file_of(test)
    234-        total[file] = total.get(file, 0.0) + record["seconds"]
    235-        count = counts.setdefault(file, [0, 0])
    236-        count[1] += 1
    237-        if test not in out:

### Call 9

Command:
    mkdir -p /tmp/747-repro && cat > /tmp/747-repro/conftest_repro.py <<'EOF'
    import pytest
    import remote_gate

    @pytest.fixture(autouse=True)
    def _runner_map(monkeypatch):
        paths = ["tests/test_land_base.py", "plugins/factory/scripts/factory.py"]
        monkeypatch.setattr(remote_gate, "carried", lambda root, env: ({"tests": {}}, paths) if env.get("CHANGED_SET") == "true" else None)
    EOF
    uv run --group dev pytest -q -p no:cacheprovider -p conftest_repro --rootdir . tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would 2>&1 | grep -E "passed|failed|At index|Error" | head -5
Exit: 0
Stages: 1 0 0
Output:
    ModuleNotFoundError: No module named 'conftest_repro'
        raise ImportError(
    ImportError: Error importing plugin "conftest_repro": No module named 'conftest_repro'

### Call 10

Command:
    PYTHONPATH=/tmp/747-repro:tests uv run --group dev pytest -q -p no:cacheprovider -p conftest_repro tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would 2>&1 | grep -E "passed|failed|At index|Error" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'files'
    tests/impact_gate.py:205: KeyError
    1 failed in 0.08s

### Call 11

Command:
    sed -i '' 's/({"tests": {}}, paths)/({"tests": {}, "files": {}}, paths)/' /tmp/747-repro/conftest_repro.py && PYTHONPATH=/tmp/747-repro:tests uv run --group dev pytest -q -p no:cacheprovider -p conftest_repro tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would 2>&1 | grep -E "passed|failed|At index|Error" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError:
    E             At index 2 diff: 'tests/test_land_checks.py' != 'tests/test_land_base.py'
    tests/test_remote_gate.py:574: AssertionError
    1 failed in 0.07s

### Call 12

Command:
    PYTHONPATH=/tmp/747-repro:tests uv run --group dev pytest -q -p no:cacheprovider -p conftest_repro tests/test_remote_gate.py::test_the_runner_leaves_out_what_the_round_would 2>&1 | tail -1; uv run --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py 2>&1 | tail -1; uv run --group dev ruff check tests/test_remote_gate.py && uv run --group dev ruff format --check tests/test_remote_gate.py; rm -r /tmp/747-repro
Exit: 0
Output:
    1 passed in 0.29s
    141 passed in 47.89s
    All checks passed!
    1 file already formatted

### Call 13

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 747 2>&1 | grep -E "FAILED|passed|failed|Validation|Remote gate|nothing ran" | tail -10
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 783 deselected in 2.13s
    Remote gate run 52853229186 dispatched
    Remote gate passed: run 52853229186
    ✔ Validation passed
    ✔ Validation passed

