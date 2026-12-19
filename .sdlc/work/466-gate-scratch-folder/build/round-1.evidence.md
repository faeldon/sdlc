# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f45c30d6-ec73-4ba2-857b-09fc1d6c3211
Task: build

### Call 1

Command:
    ls .sdlc/work/466-gate-scratch-folder && cat .sdlc/work/466-gate-scratch-folder/*.md && git status --short && echo "CPUS=$SDLC_CPUS"
Exit: 75
Output:
    466-gate-scratch-folder: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/466-gate-scratch-folder && cat .sdlc/work/466-gate-scratch-folder/*.md
Exit: 0
Output:
    - No fixed `--basetemp`: concurrent gates must never wipe one another's folders.
    - Naming no machine's layout: the docs use placeholders (`/Volumes/Scratch`, `<path>`), never a
      home directory.

    ## Approach

    In `check.sh`, after the argument check and before ruff: when `${SDLC_SCRATCH:-}` is non-empty,
    refuse (exit 2, one line to stderr naming the variable and path) unless it is a directory that can
    be written, then `export TMPDIR="$SDLC_SCRATCH"` for the rest of the script, so pytest's
    `tmp_path_factory` makes its numbered folders there (`tempfile.gettempdir()` reads `TMPDIR`). With
    it unset, nothing is exported. A test runs `check.sh`'s scratch block the way the existing tests
    read `check.sh`, or runs pytest's temp-path logic under the exported `TMPDIR`, and checks the three
    cases in the Outcome without running the whole suite. CONTRIBUTING.md's *The gate* gains one
    short section with each platform's setup, written with placeholders.

    ## Open questions

    - Should the refusal for a bad `SDLC_SCRATCH` be exit 2, as the argument refusal is, or 1?
    - Does the test run a stub `check.sh` (its scratch block alone), or `check.sh` with ruff and
      pytest stubbed on `PATH`?

### Call 3

Command:
    cat check.sh; grep -rln "check.sh" tests | head; grep -n "^## \|^### " docs/CONTRIBUTING.md | head -50
Exit: 0
Output:
    claude plugin validate --strict plugins/factory
    tests/test_release.py
    tests/conftest.py
    tests/test_evidence_record.py
    tests/test_metrics.py
    tests/factory_helpers.py
    tests/round_gate.py
    tests/test_factory_agent.py
    tests/test_patch_round.py
    tests/test_preflight.py
    tests/test_factory_depth.py
    9:## Working from a clone
    40:### When a change lands
    76:## The gate
    149:## The skills' cases
    191:## How a change is made here
    227:## Design philosophy
    259:## Layout
    283:## Writing a tracker
    359:## Releasing

### Call 4

Command:
    grep -rln "check\.sh" tests | xargs grep -ln "read_text\|subprocess" | head; grep -rn "check.sh" tests/test_round_gate*.py tests/conftest.py 2>/dev/null | head -20; ls tests | grep -i "round\|check"; sed -n 76,148p docs/CONTRIBUTING.md
Exit: 0
Output:
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves
    nothing out, so a fault only those tests find is found at the landing, never missed.
    `tests/test_round_gate.py` fails when a trigger path no longer exists, or when one of those files
    comes to import or load repo code that is neither its trigger nor in `UNTRIGGERED`, where each is
    named with why a change to it needn't bring the tests back.

    The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
    `dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
    Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    Without it those tests skip, with the reason in `pytest -rs`, and `./check.sh` stays green; CI's
    Linux job installs it, so they always run there.

    Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`.

### Call 5

Command:
    sed -n 1,30p tests/test_round_gate.py; sed -n 120,160p tests/test_round_gate.py
Exit: 0
Output:
        tests out for good."""
        named = {*round_gate.TRIGGERS, *round_gate.UNTRIGGERED}
        named |= {p for paths in round_gate.TRIGGERS.values() for p in paths}
        assert sorted(p for p in named if not (ROOT / p).is_file()) == []
        for path, paths in round_gate.TRIGGERS.items():
            assert path in paths, f"{path} brings its own tests back"


    def _local(name: str, tests: Path) -> Path | None:
        """The test helper module `name` imports, when it is one of `tests`."""
        found = tests / f"{name}.py"
        return found if found.is_file() else None


    def _paths_named(node: ast.AST) -> list[str]:
        """The string parts of a `/` chain (`ROOT / "scripts" / "sdlc.py"`), joined."""
        parts: list[str] = []
        while isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, str):
                parts.insert(0, node.right.value)

### Call 6

Command:
    sed -n 1,12p .sdlc/templates/plan.md 2>/dev/null || sed -n 1,12p templates/plan.md; grep -n "PYTEST_DEBUG_TEMPROOT\|TMPDIR" tests/conftest.py | head
Exit: 0
Output:
    ---
    id: NNN
    slug: SLUG
    kind: plan
    created: YYYY-MM-DD
    updated: YYYY-MM-DD
    ---

    # NNN — TITLE · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_round_gate.py'
    s=open(p).read()
    s=s.replace('''    for env in ({}, {"SDLC_SCRATCH": ""}):
            run, steps = _scratch_run(tmp_path, **env)
            assert run.returncode == 0, run
            assert _pytest_temp(steps) == (tmp_path / "sys").resolve()
            for made in ("gate", "bin", "sys", "steps.log"):
                target = tmp_path / made
                (target.unlink() if target.is_file() else __import__("shutil").rmtree(target))
    ''','''    for name, env in (("unset", {}), ("empty", {"SDLC_SCRATCH": ""})):
            run, steps = _scratch_run(tmp_path / name, **env)
            assert run.returncode == 0, run
            assert _pytest_temp(steps) == (tmp_path / name / "sys").resolve()
    ''')
    s=s.replace('''        run, steps = _scratch_run(tmp_path / bad.name.replace("-", ""), SDLC_SCRATCH=str(bad))''','''        run, steps = _scratch_run(tmp_path / f"run-{bad.name}", SDLC_SCRATCH=str(bad))''')
    s=s.replace('''    for folder in (gate, stubs, system):
            folder.mkdir()''','''    for folder in (gate, stubs, system):
            folder.mkdir(parents=True)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_round_gate.py -k "scratch"
Exit: 1
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2638/test_check_refuses_an_sdlc_scr0')

        def test_check_refuses_an_sdlc_scratch_that_is_no_folder(tmp_path: Path) -> None:
            """466: an `SDLC_SCRATCH` that isn't a writable folder is refused before any step runs,
            naming the variable and the path, never run somewhere else unseen."""
            a_file = tmp_path / "a-file"
            a_file.write_text("", newline="\n")
            for bad in (tmp_path / "missing", a_file):
                run, steps = _scratch_run(tmp_path / f"run-{bad.name}", SDLC_SCRATCH=str(bad))
    >           assert run.returncode == 2, run
    E           AssertionError: CompletedProcess(args=['bash', '<tmp>/pytest-of-<user>/pytest-2638/test_check_refuses_an_sdlc_scr0/run-missing/gate/check.sh'], returncode=0, stdout='', stder
    E           assert 0 == 2
    E            +  where 0 = CompletedProcess(args=['bash', '<tmp>/pytest-of-<user>/pytest-2638/test_check_refuses_an_sdlc_scr0/run-missing/gate/check.sh'], returncode=0, stdout='', stderr=

    tests/test_round_gate.py:199: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_gate.py::test_check_puts_the_suite_temp_files_under_sdlc_scratch
    FAILED tests/test_round_gate.py::test_check_refuses_an_sdlc_scratch_that_is_no_folder
    2 failed, 1 passed, 9 deselected in 2.03s

### Call 8

Command:
    git status --short; git diff --stat
Exit: 0
Output:
     M check.sh
     M tests/test_round_gate.py
    ?? .sdlc/work/466-gate-scratch-folder/
     check.sh                 | 13 ++++++++++
     tests/test_round_gate.py | 65 ++++++++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 78 insertions(+)

### Call 9

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_round_gate.py
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 4.21s

### Call 10

Command:
    python3 - <<'EOF'
    p='docs/CONTRIBUTING.md'
    s=open(p).read()
    start=s.index('### A scratch folder for the suite')
    end=s.index('Off the machine, `.github/workflows/check.yml`')
    sec=s[start:end]
    s=s[:start]+s[end:]
    sec=sec.replace('''- **macOS:** a volume of its own, made once with Disk Utility or `diskutil apfs addVolume disk3
      APFS Scratch` (the container `diskutil list` shows), with its file events and Spotlight off:
      `sudo touch /Volumes/Scratch/.fseventsd/no_log` (make the `.fseventsd` folder first, then
      unmount and mount the volume) and `sudo mdutil -i off /Volumes/Scratch`. Then
      `export SDLC_SCRATCH=/Volumes/Scratch`.''','''- **macOS:** an APFS volume of its own, made once (Disk Utility, or `diskutil apfs addVolume
      <container> APFS Scratch`, the container `diskutil list` shows), with its file events and
      Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
      touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
      `sudo mdutil -i off /Volumes/Scratch`. Then `export SDLC_SCRATCH=/Volumes/Scratch`.''')
    anchor='## The skills\' cases'
    i=s.index(anchor)
    s=s[:i]+sec+s[i:]
    open(p,'w').write(s)
    EOF
    sed -n 140,185p docs/CONTRIBUTING.md
Exit: 0
Output:
      <container> APFS Scratch`, the container `diskutil list` shows), with its file events and
      Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
      touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
      `sudo mdutil -i off /Volumes/Scratch`. Then `export SDLC_SCRATCH=/Volumes/Scratch`.
    - **Linux:** a folder on disk, when `/tmp` is a tmpfs (`findmnt /tmp` says so):
      `mkdir -p <path> && export SDLC_SCRATCH=<path>`.
    - **Windows:** a Dev Drive (Settings → System → Storage → Disks & volumes), which Defender scans
      in its performance mode, and `SDLC_SCRATCH` set to a folder on it.

    ## The skills' cases

    The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    question by hand. `evals/` holds a `claude plugin eval` suite for that: each case builds a fixture
    repo and checks, from the run's trace, that its skill wrote nothing before asking and ended at its
    own question. Every run is a paid model call, so nothing runs it unasked:

    ```bash
    uv run --quiet --script scripts/sdlc.py cases               # the cases and the last runs
    uv run --quiet --script scripts/sdlc.py run-cases 053       # the cases a change's diff calls for (≤ $5)
    uv run --quiet --script scripts/sdlc.py run-cases --full    # every case, three runs each (≤ $20)

### Call 11

Command:
    uv run --group dev ruff check tests/test_round_gate.py && uv run --group dev ruff format --check tests/test_round_gate.py
Exit: 1
Output:
    E501 Line too long (108 > 100)
       --> tests/test_round_gate.py:142:101
        |
    140 | # environment the step got, the root pytest's `tmp_path_factory` numbers its folders under.
    141 | STUB_UV = """#!/bin/sh
    142 | printf '%s|%s\\n' "$*" "$("$STUB_PYTHON" -c 'import tempfile; print(tempfile.gettempdir())')" >> "$STUB_LOG"
        |                                                                                                     ^^^^^^^^
    143 | """
        |

    Found 1 error.

### Call 12

Command:
    grep -rln "CONTRIBUTING" tests | head
Exit: 0
Output:
    tests/test_registry.py
    tests/test_board_browser.py
    tests/test_round_gate.py
    tests/test_archive.py
    tests/test_modules.py

### Call 13

Command:
    grep -n "CONTRIBUTING" tests/test_round_gate.py tests/test_modules.py tests/test_registry.py | head
Exit: 0
Output:
    tests/test_round_gate.py:38:    assert round_gate.left_out("README.md\ndocs/CONTRIBUTING.md") == every
    tests/test_modules.py:516:    names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
    tests/test_modules.py:522:    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
    tests/test_modules.py:526:        assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
    tests/test_registry.py:148:    """304: CONTRIBUTING's sentence on a change's own script names exactly the commands
    tests/test_registry.py:150:    text = " ".join((ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8").split())
    tests/test_registry.py:152:    assert sentence, "CONTRIBUTING's own-script sentence is missing"

### Call 14

Command:
    uv run --group dev ruff check tests/test_round_gate.py && uv run --group dev ruff format --check tests/test_round_gate.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 15

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_round_gate.py
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 40.03s

### Call 16

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_nothing_local.py
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed in 0.47s

