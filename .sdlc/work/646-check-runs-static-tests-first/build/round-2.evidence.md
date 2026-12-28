# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1792664f-2077-40fe-bab4-131d3862b81a
Task: rework

### Call 1

Command:
    cat .sdlc/work/646-check-runs-static-tests-first/reviews/round-1/verified.md | head -30; grep -n "def test_.*tmp_path" tests/test_feature_map.py tests/test_nothing_local.py | head -3; sed -n 1,30p tests/test_static_gate.py
Exit: 0
Output:
    from pathlib import Path
    from types import SimpleNamespace

    import pytest
    import static_gate

    ROOT = Path(__file__).resolve().parents[1]


    def _pytest(*args: str) -> subprocess.CompletedProcess:
        """A real pytest run here with `args`, in a process of its own, with no xdist."""
        left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
        base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
            cwd=ROOT, env=base, capture_output=True, text=True, encoding="utf-8",
        )  # fmt: skip


    def test_static_collects_exactly_the_set() -> None:

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_static_gate.py'
    s=open(p).read()
    a='''def _pytest(*args: str) -> subprocess.CompletedProcess:
        """A real pytest run here with `args`, in a process of its own, with no xdist."""
        left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
        base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
            cwd=ROOT, env=base, capture_output=True, text=True, encoding="utf-8",
        )  # fmt: skip
    '''
    b='''def _pytest(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
        """A real pytest run here with `args`, in a process of its own, with no xdist, `env` over
        the caller's."""
        left = ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT", "SDLC_CHANGED", "SDLC_FAILED_IDS")
        base = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_") and k not in left}
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
            cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
        )  # fmt: skip


    # A plugin that adds one id to the set before collection, as a renamed or fixture-taking test
    # would come to be named there.
    PLANT = """import sys

    sys.path.insert(0, {tests!r})
    import static_gate

    static_gate.STATIC = (*static_gate.STATIC, {planted!r})
    """


    @pytest.mark.parametrize(
        "planted",
        [
            "tests/test_skills.py::test_no_such_test_here",
            "tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing",
        ],
        ids=["missing", "takes-tmp_path"],
    )
    def test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test(
        tmp_path: Path, planted: str
    ) -> None:
        """`--static` itself refuses, as a usage error naming the id, a set holding an id nothing
        collects or a test that takes `tmp_path`."""
        (tmp_path / "plant_static.py").write_text(
            PLANT.format(tests=str(ROOT / "tests"), planted=planted), encoding="utf-8", newline="\\n"
        )
        pythonpath = os.pathsep.join(p for p in (str(tmp_path), os.environ.get("PYTHONPATH")) if p)
        run = _pytest("-p", "plant_static", "--static", "--collect-only", env={"PYTHONPATH": pythonpath})
        assert run.returncode == 4, run.stdout + run.stderr
        assert planted in run.stderr, run.stderr
    '''
    assert a in s
    s=s.replace(a,b,1)
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff format tests/test_static_gate.py >/dev/null; uv run --quiet --group dev ruff check tests && uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py -k refuses_a_set 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    ..                                                                       [100%]
    2 passed, 7 deselected in 0.40s
    [This command modified 1 file you've previously read: tests/test_static_gate.py. Call Read before editing.]

### Call 3

Command:
    grep -n "if gone := \|if bad := " tests/conftest.py
Exit: 0
Output:
    188:    if gone := static_gate.missing(items):
    191:    if bad := static_gate.offenders(kept):

### Call 4

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py -k refuses_a_set 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert 0 == 4
    E       assert 0 == 4
    FAILED tests/test_static_gate.py::test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test[missing]
    FAILED tests/test_static_gate.py::test_static_refuses_a_set_naming_a_missing_or_fixture_taking_test[takes-tmp_path]
    2 failed, 7 deselected in 0.42s

### Call 5

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 646 > /tmp/646check.log 2>&1; echo "exit $?"; tail -3 /tmp/646check.log
Exit: 0
Output:
    9 passed in 2.69s
    exit 0

    ✔ Validation passed
    646-check-runs-static-tests-first: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $150 would carry it there

