# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a8ed4343-1505-44c7-9ff7-58c95ea00fbc
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' .sdlc/SDLC.md .sdlc/config.toml check.sh docs/CONTRIBUTING.md tests/test_round_gate.py
Exit: 0
Output:
    .sdlc/config.toml:20:=======
    .sdlc/config.toml:27:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    .sdlc/config.toml:47:<<<<<<< HEAD
    .sdlc/config.toml:52:=======
    .sdlc/config.toml:57:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    check.sh:11:<<<<<<< HEAD
    check.sh:32:=======
    check.sh:50:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    check.sh:71:<<<<<<< HEAD
    check.sh:87:=======
    check.sh:111:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    docs/CONTRIBUTING.md:140:<<<<<<< HEAD
    docs/CONTRIBUTING.md:151:=======
    docs/CONTRIBUTING.md:157:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    tests/test_round_gate.py:176:<<<<<<< HEAD
    tests/test_round_gate.py:188:=======
    tests/test_round_gate.py:209:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    tests/test_round_gate.py:245:<<<<<<< HEAD
    tests/test_round_gate.py:247:=======
    tests/test_round_gate.py:249:>>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)

### Call 2

Command:
    sed -n 60,95p .sdlc/SDLC.md; echo ------; sed -n 1,60p .sdlc/config.toml; echo -----; cat check.sh
Exit: 0
Output:
      esac
    fi

    if [ "$local_tests" = true ]; then
      uv run --quiet --group dev ruff check .
      uv run --quiet --group dev ruff format --check .
      # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
      # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
      # workers as the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with
      # `worksteal`, so a worker that runs out takes queued tests from a busy one. The summary's
      # `skipped` count is expected: the pairs of board states that can't overlap, and the `browser`
      # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
      # each reason.
      uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    fi
    >>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 3

Command:
    sed -n 130,160p docs/CONTRIBUTING.md; echo ------; sed -n 160,260p tests/test_round_gate.py
Exit: 0
Output:
        for name, body in (("uv", STUB_UV), ("claude", STUB_CLAUDE)):
            (stubs / name).write_text(body, newline="\n")
            (stubs / name).chmod(0o755)
        log = tmp_path / "steps.log"
    <<<<<<< HEAD
        left = ("SDLC_SCRATCH", "TMPDIR", "SDLC_CPUS", "STUB_FAIL", "SDLC_RED_GATE", "SDLC_RED_ATTEMPT")
    =======
        left = ("SDLC_SCRATCH", "TMPDIR", "SDLC_CPUS", "STUB_FAIL", "STUB_EXIT")
    >>>>>>> 8913d9b9 (Run the build-round gate on GitHub Actions, off this machine)
        base = {k: v for k, v in os.environ.items() if k not in left}
        base |= {"PATH": f"{stubs}{os.pathsep}{os.environ['PATH']}", "TMPDIR": str(system)}
        base |= {"STUB_PYTHON": sys.executable, "STUB_LOG": str(log)}
        run = subprocess.run(
            ["bash", str(gate / "check.sh"), *args], env=base | env,
            capture_output=True, text=True, encoding="utf-8", timeout=60,
        )  # fmt: skip
        return run, log.read_text(encoding="utf-8").splitlines() if log.exists() else []


    def _pytest_temp(steps: list[str]) -> Path:

### Call 4

Command:
    python3 - <<'E'
    import re
    def sub(path, fn):
        s=open(path).read()
        pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> 8913d9b9[^\n]*\n',re.S)
        i=[0]
        def r(m):
            i[0]+=1; return fn(i[0],m.group(1),m.group(2))
        open(path,'w').write(pat.sub(r,s))
    # check.sh
    def chk(n,h,o):
        if n==1:
            return '''# triggers. `--rest` (484) is pytest alone, told `--rest`, which runs exactly what `--round` left
    # out for the same `SDLC_CHANGED`: a landing's `[commands] land_rest`, which this repo no longer
    # sets (565), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a
    # bisected prefix of a landing train whose tip's gate was red, told that gate's record
    # (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
    # that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
    # (a failure outside pytest, an error, fewer ids than pytest's count, no record), every step runs,
    # as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`.
    # Run plainly, as CI, ship and every landing run it, nothing is left out.
    # `--round --remote` is the round gate run on GitHub Actions on the private gate mirror (565):
    # `tests/remote_gate.py run` runs the lint, the format check and `pytest --round` there; its 0
    # leaves only the validates to run here, its 75 (the remote couldn't run) runs the `--round` gate
    # here, and any other exit fails the gate. Any other argument is refused before a step runs.
    round=()
    rest=false
    failed=false
    remote=false
    case "$#:${1-}:${2-}" in
      0::) ;;
      1:--round:) round=(--round) ;;
      1:--rest:) rest=true ;;
      1:--failed:) failed=true ;;
      2:--round:--remote) round=(--round); remote=true ;;
      *) echo "usage: ./check.sh [--round [--remote] | --rest | --failed]" >&2; exit 2 ;;
    '''
        pre=h.split('uv run --quiet --group dev ruff check')[0]
        return pre+o
    sub('check.sh',chk)
    def cfg(n,h,o):
        if n==1:
            return '''# (tests/round_gate.py), run on GitHub Actions on the private gate mirror the clone's
    # `git config gate.mirror` names: the lint, the format check and pytest there, across four
    # shards, and the validates here. With no mirror set, or a remote that can't run, the round gate
    # runs here instead (tests/remote_gate.py). No `land_rest`: a round attempt ran most of the suite
    # on Linux alone, so every landing runs `check` in full on this machine.
    round_check = "./check.sh --round --remote"
    # A bisected prefix of a landing train whose tip's `check` was red: the tests that failed there,
    # when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    # settles the bisect: the tip, and whatever lands, is still gated by `check`.
    bisect_check = "./check.sh --failed"
    '''
        return '''# the permissions and attribution. The trackers touch a host's GitHub. check.sh, the workflows and
    # the remote round gate's helper are the gates themselves, local, remote and CI; the helper also
    # pushes a scratch commit to the gate mirror with no question before it. Close, the push, the main
    # lock, the register's own code (which close files through) and the factory's landing are where a
    # mistake costs a host's work or history.
    '''
    sub('.sdlc/config.toml',cfg)
    def sdlc(n,h,o):
        return o+'''A red tip's bisected prefixes run `./check.sh --failed`, the landing's `bisect_check`: only the
    tests the tip's red record names as failed, or the whole check when it can't name them. Its pass
    only says which change is at fault; the tip is gated by `./check.sh`.
    '''
    sub('.sdlc/SDLC.md',sdlc)
    def con(n,h,o):
        return o+'''A bisected prefix of a landing train whose tip's gate was red runs `./check.sh --failed`, this
    repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    error and exactly `N` distinct `FAILED` ids, pytest alone runs, told `--failed`, which keeps only
    those ids (none here exits 0); otherwise every step runs, as a plain run.
    '''
    sub('docs/CONTRIBUTING.md',con)
    def tst(n,h,o):
        if n==1:
            return o.replace('''        ["--round--remote"],
    ''','''        ["--round--remote"],
            ["--failed", "--round"],
            ["--failed", "tests"],
    ''').replace("`--rest` and `--round --remote` (565 R1) alone","`--rest`, `--failed` (564 R13) and `--round --remote` (565 R1) alone")
        return '''    left = ("SDLC_SCRATCH", "TMPDIR", "SDLC_CPUS", "STUB_FAIL", "STUB_EXIT")
        left += ("SDLC_RED_GATE", "SDLC_RED_ATTEMPT")
    '''
    sub('tests/test_round_gate.py',tst)
    E
    sed -n 68,100p check.sh; grep -n '<<<<<<<\|>>>>>>>' -r check.sh .sdlc docs tests/test_round_gate.py | head; grep -n "usage" tests/test_round_gate.py
Exit: 0
Output:
    if [ "$local_tests" = true ]; then
      uv run --quiet --group dev ruff check .
      uv run --quiet --group dev ruff format --check .
      # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
      # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
      # workers as the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with
      # `worksteal`, so a worker that runs out takes queued tests from a busy one. The summary's
      # `skipped` count is expected: the pairs of board states that can't overlap, and the `browser`
      # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
      # each reason.
      uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    fi
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    193:    else is refused with the usage line before a step runs, so a mistyped flag never passes for a
    196:    assert run.returncode == 2 and "usage" in run.stderr, run
    473:def test_failed_with_round_or_rest_is_a_usage_error(tmp_path: Path, other: str) -> None:

### Call 5

Command:
    sed -n 48,68p check.sh; uv run --quiet --group dev pytest -q tests/test_round_gate.py -n 2 2>&1 | tail -8
Exit: 0
Output:
    # The reader says on one line which runs and why; exit 0 names ids, anything else runs every step.
    if [ "$failed" = true ] && uv run --quiet --group dev python tests/failed_gate.py; then
      # Exit 5 (none of the ids here) is a pass under `--failed`: `conftest.py` says so.
      exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed
    fi

    local_tests=true
    if [ "$remote" = true ]; then
      status=0
      uv run --quiet --group dev python tests/remote_gate.py run || status=$?
      case "$status" in
        0) local_tests=false ;;
        75) ;;
        *) exit "$status" ;;
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 52.08s

