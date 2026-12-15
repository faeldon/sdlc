# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d618b9db-f0a6-45c8-90a8-a32078a0dc5e
Task: review

### Call 1

Command:
    cd .sdlc/work/387-xdist-worksteal && ls; cat intent.md; ls build; cat build/round-1.gate.md | head -40; cat checks.md 2>/dev/null; git diff main...HEAD --stat 2>&1 | tail -20
Exit: 0
Output:
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## CI's Linux job runs the suite with worksteal, and the Windows job is unchanged

    The workflow's two pytest lines are text no code reads, so only an edit to them could fail this.

    ```sh
    grep -qxF '      - run: uv run --group dev pytest -q -n auto --dist worksteal' .github/workflows/check.yml && grep -qxF '      - run: uv run --group dev pytest -q -m portable' .github/workflows/check.yml
    ```

    ## The dev group needs an xdist with worksteal

    A version floor in `pyproject.toml` (and the specifier `uv.lock` records from it) moves only when
    someone edits it.

    ```sh
    grep -qF '"pytest-xdist>=3.2",' pyproject.toml && grep -qF '{ name = "pytest-xdist", specifier = ">=3.2" }' uv.lock
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/387-xdist-worksteal && git diff $(git merge-base HEAD main) --stat | tail -15; grep -n "worksteal" check.sh round-check.sh .github/workflows/check.yml tests/test_round_tests.py AGENTS.md docs/CONTRIBUTING.md .sdlc/config.toml; grep -n xdist pyproject.toml uv.lock | head; cat .sdlc/work/387-xdist-worksteal/notes.md
Exit: 0
Output:
    (`SDLC_CPUS`, 1 in this session), and a `-n auto` run takes every core from the builds and gates
    sharing it. Its one full run was `factory.py check 387`, `check.sh` with worksteal at a gate's
    share while other work ran: 6,300 passed, 62 skipped, 2 failed (below), pytest's 682 s. That is
    not comparable with the figures above, since its worker count and the machine's load differ.

    - [ ] Rerun the comparison on an idle machine, `uv run --group dev pytest -q -n auto --dist load`
      then `... --dist worksteal`, and record both wall times here (the intent's open question on
      noise across runs, and the one on a gate's share, would want two or three runs each).

    ## A test that reads the session's Bash timeouts

    `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (its `host0` and
    `host2` cases) fails when the suite runs inside a factory builder session: the session has
    `BASH_DEFAULT_TIMEOUT_MS=420000` and `BASH_MAX_TIMEOUT_MS=900000` set, and the test, which never
    clears them, adds the wait on top (`720000`, `1200000`). It passes with both unset. Not an order
    dependency, and not this change's: the test leaks the caller's environment whatever the
    scheduler.

    - [ ] Clear both variables in that test (`monkeypatch.delenv(..., raising=False)`) before it sets
      its own, so the suite passes inside a builder session.

### Call 3

Command:
    uv run --quiet --group dev pytest -q -n 1 --dist worksteal tests/test_round_tests.py tests/test_hand_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ....................................................                     [100%]
    196 passed in 106.51s (0:01:46)

## Run 2

Session: 86c32b8d-181d-4c91-936c-0fe99847f235
Task: mend
Replaced: d736b0a3ff9dc221

### Call 1

Command:
    grep -n "worksteal" check.sh round-check.sh .github/workflows/check.yml tests/test_round_tests.py AGENTS.md docs/CONTRIBUTING.md .sdlc/config.toml
Exit: 0
Output:
    check.sh:11:# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    check.sh:15:uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal
    round-check.sh:26:# `tests/` for all, with `worksteal` as in `check.sh`. No tolerance for pytest's exit 5 either.
    round-check.sh:34:uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal "${tests[@]}"
    .github/workflows/check.yml:30:      - run: uv run --group dev pytest -q -n auto --dist worksteal
    tests/test_round_tests.py:1595:        "uv run --quiet --group dev pytest -q -n 3 --dist worksteal "
    tests/test_round_tests.py:1624:        "uv run --quiet --group dev pytest -q -n 2 --dist worksteal "
    AGENTS.md:30:                                             # pytest -n "${SDLC_CPUS:-auto}" --dist worksteal
    AGENTS.md:32:uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the cores
    docs/CONTRIBUTING.md:79:./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
    docs/CONTRIBUTING.md:80:uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the machine's cores
    docs/CONTRIBUTING.md:91:the machine's pool, `[machine] slots`), else one per core, scheduled by xdist's `worksteal`: a
    .sdlc/config.toml:79:test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']

### Call 2

Command:
    grep -n xdist pyproject.toml uv.lock
Exit: 0
Output:
    pyproject.toml:12:# pytest-xdist, which runs the suite across the cores (`-n auto --dist worksteal`, from 3.2), and
    pyproject.toml:17:  "pytest-xdist>=3.2",
    uv.lock:172:name = "pytest-xdist"
    uv.lock:179:sdist = { url = "https://files.pythonhosted.org/packages/78/b4/439b179d1ff526791eb921115fca8e44e596a13efeda518b9d845a619450/pytest_xdist-3.8.0.tar.gz", hash = "sha256:7e578125ec9bc6050861aa93f2d59f1d8d085595d6551c2c90b6f4fad8d3a
    uv.lock:181:    { url = "https://files.pythonhosted.org/packages/ca/31/d4e37e9e550c2b92a9cbc2e4d0b7420a27224968580b5a447f420847c975/pytest_xdist-3.8.0-py3-none-any.whl", hash = "sha256:202ca578cfeb7370784a8c33d6d05bc6e13b4f25b5053c30a152269
    uv.lock:285:    { name = "pytest-xdist" },
    uv.lock:297:    { name = "pytest-xdist", specifier = ">=3.2" },

### Call 3

Command:
    git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main)..HEAD; ls .sdlc/work/387-xdist-worksteal .sdlc/work/387-xdist-worksteal/build
Exit: 0
Output:
    .sdlc/work/387-xdist-worksteal:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

    .sdlc/work/387-xdist-worksteal/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 4

Command:
    cat .sdlc/work/387-xdist-worksteal/notes.md; sed -n 20,35p round-check.sh; sed -n 1590,1600p tests/test_round_tests.py; grep -n "pytest" .github/workflows/check.yml
Exit: 0
Output:
    while IFS= read -r path; do
      if [[ -n "$path" ]]; then
        tests+=("$path")
      fi
    done <<< "$picked"
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal "${tests[@]}"

        assert code == 0, log
        assert log == [
            "uv run --quiet --group dev ruff check --force-exclude kept.py sub dir/spaced.py",
            "uv run --quiet --group dev ruff format --check --force-exclude kept.py sub dir/spaced.py",
            "uv run --quiet --script .sdlc/round-tests.py",
            "uv run --quiet --group dev pytest -q -n 3 --dist worksteal "
            "tests/test_a.py tests/test_b.py",
            "claude plugin validate --strict .",
            "claude plugin validate --strict plugins/factory",
        ]
        Path(env["ROUND_LOG"]).unlink()
    30:      - run: uv run --group dev pytest -q -n auto --dist worksteal
    42:      - run: uv run --group dev pytest -q -m portable

