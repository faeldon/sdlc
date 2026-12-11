# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c6e4b4e6-302f-4560-8ed0-d4af427ae9bc
Task: review

### Call 1

Command:
    ls .sdlc/work/332-host-commands-without-plugin-env .sdlc/work/332-host-commands-without-plugin-env/build .sdlc/work/332-host-commands-without-plugin-env/reviews/*; git log --oneline | head -8; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    9842970c Close 330-agents-shell-on-windows
    0744e9d0 Factory agents get a shell on Windows when PowerShell is the primary shell
    ff6a2f40 File 2026-12-10-11
    6e8755e7 Close 327-round-selector-runs-script
    c8015fc5 The round gate runs a script's process tests only when a test really starts one
    50702519 Close 328-escapes-read-against-reviews
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/trackers/command.py
     M tests/test_adoption.py
     M tests/test_autopilot.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/332-host-commands-without-plugin-env/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/332-host-commands-without-plugin-env/.sdlc/work/332-host-commands-without-plugin-env && cat intent.md spec.md; cat build/round-2.gate.md; cat build/round-2.md; ls decisions.md checks.md reviews/round-1; cat reviews/round-1/behaviour.md reviews/round-1/verified.md
Exit: 0
Output:
    ## Problem

    Bug 2026-12-11-1, from issue #331. `sdlc.py` and `factory.py` both run under `uv run --script`,
    which puts the script's own environment's `bin` (on Windows, `Scripts`) directory first on `PATH`
    and sets `VIRTUAL_ENV`. Every host command they start inherits both. In the factory,
    `child_env()` (`plugins/factory/scripts/factory.py`) copies `os.environ` and drops only the loops'
    markers and `ROUND_ENV`, so the gate's `[commands] check` and `build`, the worktree setup, `[ui]
    serve` and `shoot`, and the agent sessions all get the plugin's environment; `UNSET_FOR_SDLC` drops
    `VIRTUAL_ENV` for calls to `sdlc.py` only, and never touches `PATH`. In core, `sdlc.py` passes
    `os.environ` on to the host commands it runs: `accept`'s checks, the host's cases `scope` and
    `run`, `close_cleanup`, and release's `after_bump` and `prepare`.

    So a host whose check calls a bare `python` gets the plugin's interpreter, with none of the host's
    packages: on a Windows host the first factory gate failed in 0.8 s with `No module named pytest`
    from an interpreter under uv's cache, on a build nothing was wrong with. `verdicts` then names
    `fix`, which resumes the builder (a paid run, and one of the round's two fixes) for a failure it
    can't fix, and a third red gate stops the change. Every gate of every change on such a host fails
    this way. It is not Windows-only: any host command that calls a bare `python` or `python3` meets
    ...
    </persisted-output>

### Call 3

Command:
    git diff docs/REFERENCE.md tests/test_hand_gate.py scripts/sdlc.py plugins/factory/scripts/factory.py scripts/closing.py scripts/retro.py scripts/trackers/command.py
Exit: 0
Output:
    +def test_a_path_with_only_python3_names_it(tmp_path) -> None:
    +    """332 R9: with no `python` on the check's `PATH`, the first `python3` is the one named."""
    +    found = tmp_path / ("python3.exe" if os.name == "nt" else "python3")
    +    found.write_text("#!/bin/sh\n", encoding="utf-8")
    +    found.chmod(0o755)
    +    for copy in (sdlc, factory):
    +        assert Path(copy.python_found({"PATH": str(tmp_path)})) == found, copy.__name__
    +
    +
    +@pytest.mark.portable
    +def test_a_path_with_no_python_says_so(tmp_path) -> None:
    +    """332 R9: with no `python` or `python3` on the check's `PATH`, the line says so."""
    +    for copy in (sdlc, factory):
    +        assert copy.python_found({"PATH": str(tmp_path)}) == "none on PATH"
    +        assert copy.python_found({}) == "none on PATH"
    +
    +
     def test_check_and_the_hand_gate_stay_full(repo, capsys, tmp_path) -> None:
         """321 R4: with `round_check` on the base branch, `factory.py check` and the hand gate both
         run `check`, and the hand gate's record has no `Scope:` line."""

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/332-host-commands-without-plugin-env
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds tests/test_hand_gate.py::test_a_path_with_only_python3_names_it tests/test_hand_gate.py::test_a_path_with_no_python_says_so tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 18.16s

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_adoption.py::test_a_host_command_finds_the_persons_python
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.76s

