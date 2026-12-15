# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0652cb46-9ce9-4517-bb5d-0c5b9b7c8015
Task: build

### Call 1

Command:
    ls .sdlc/work/387-xdist-worksteal && cat .sdlc/work/387-xdist-worksteal/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Does worksteal still pay at a gate's share (`SDLC_CPUS`, e.g. 7 of 10 slots) as it does at
      `-n auto`?
    - One run each: is the 31 s gap steady across runs, or within noise?
    - Should `retro.test_times` switch too, given the retrospective compares test times across runs
      and a change of scheduler moves them?

    ## Approach

    Add `--dist worksteal` to the pytest line in `check.sh` and `round-check.sh` and to CI's Linux
    `pytest` step; raise `pytest-xdist` to `>=3.2` in `pyproject.toml`'s `dev` group; update the two
    pinned command lines in `tests/test_round_tests.py`, and the quoted line in `AGENTS.md` and
    `docs/CONTRIBUTING.md` where it appears. Measure one `-n auto` run before and after on the same
    machine and record both in `notes.md`.
    ?? .sdlc/work/387-xdist-worksteal/
    3ef1e042 Close 385-git-reads-memo
    71fa08fd Cache repeated git reads per command
    475228b5 File 2026-12-15-12

### Call 2

Command:
    cat check.sh round-check.sh && cat .github/workflows/check.yml && grep -n "xdist" pyproject.toml && grep -rn "pytest -q -n\|-n auto\|SDLC_CPUS:-auto\|test_times" AGENTS.md docs/CONTRIBUTING.md .sdlc/config.toml README.md docs/*.md | head -40 && sed -n 1570,1640p tests/test_round_tests.py; ls .sdlc/work/387-xdist-worksteal/runs
Exit: 0
Output:
        code, log = _run(here, {**env, "SDLC_CHANGED": "", "SDLC_FORK": "abc", "SDLC_CPUS": "2"})
        assert code == 0 and log == [
            "uv run --quiet --script .sdlc/round-tests.py",
            "uv run --quiet --group dev pytest -q -n 2 tests/test_a.py tests/test_b.py",
            "claude plugin validate --strict .",
            "claude plugin validate --strict plugins/factory",
        ], log


    # ---------------------------------------------------------------- this repo's config (R9)


    def test_this_repo_sets_and_guards_its_round_check() -> None:
        """R9: the config names the round check, and both its files are reviewed as sensitive."""
        config = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
        assert config["commands"]["round_check"] == "./round-check.sh"
        sensitive = config["review"]["sensitive"]
        assert {"check.sh", "round-check.sh", ".sdlc/round-tests.py"} <= set(sensitive)
    builder.sessions
    machine-use.jsonl

### Call 3

Command:
    grep -rn "pytest -q -n\|-n auto\|\"-n\"\|'-n'\|--dist" tests/ plugins/factory/tests 2>/dev/null | grep -v "^Binary" | head -30; sed -n 340,360p docs/REFERENCE.md; sed -n 8,20p pyproject.toml; grep -n "xdist" uv.lock | head; ls
Exit: 0
Output:
    297:    { name = "pytest-xdist", specifier = ">=3" },
    agents
    AGENTS.md
    check.sh
    defaults
    docs
    evals
    guide
    hooks
    LICENSE
    NOTICE
    plugins
    pyproject.toml
    README.md
    round-check.sh
    scripts
    skills
    templates
    tests
    uv.lock

### Call 4

Command:
    sed -n 1255,1300p tests/test_hand_gate.py; sed -n 290,310p tests/test_factory_gate.py
Exit: 0
Output:
        assert all(factory.WAITED_RE.match(lines[i + 1]) for i in seconds), lines
        assert sum(bool(factory.WAITED_RE.match(line)) for line in lines) == 2
        assert lines[seconds[0] + 1] == "Waited: 0.0"


    def test_the_gate_records_no_path_of_this_machine(tmp_path, capsys, monkeypatch) -> None:
        """087: `claude plugin validate` prints its manifests' absolute paths and `pytest -n auto` a
        failing worker's venv, and the record is committed with the change, so the checkout reads
        `<path-to-clone>` and the home directory `<home>`. Home holds the checkout here: the checkout
        is written first, so it never reads `<home>/…`."""
        monkeypatch.setenv("HOME", str(tmp_path))
        root = _change(tmp_path)
        _gate_config(
            root,
            'echo "Validating marketplace manifest: $PWD/.claude-plugin/marketplace.json"; '
            'echo "[gw0] crashed under $HOME/.cache/uv/venv"; exit 1',
        )
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "1")

### Call 5

Command:
    sed -n 1,60p tests/test_ci.py; grep -n "def test_" tests/test_ci.py; grep -rn "dist\b\|worksteal\|--dist\|dist load" docs/CONTRIBUTING.md AGENTS.md | head; echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
    def test_the_check_refuses_a_tag_or_branch_pin() -> None:
        sha = "11d5960a326750d5838078e36cf38b85af677262"
        text = (
            "steps:\n"
            "  - uses: actions/checkout@v4\n"
            "  - uses: actions/checkout@main\n"
            "  - uses: actions/checkout@11d5960\n"
            f"  - uses: actions/checkout@{sha}\n"
            f"  - uses: actions/checkout@{sha} # v4.4.0\n"
            f'  - uses: "actions/checkout@{sha}" # v4.4.0\n'
            f"  - uses: 'actions/checkout@{sha}' # v4.4.0\n"
            '  - uses: "actions/checkout@v4"\n'
            "  - uses: 'actions/checkout@main'\n"
            f"  - uses: \"actions/checkout@{sha}' # v4.4.0\n"
    47:def test_the_check_refuses_a_tag_or_branch_pin() -> None:
    74:def test_a_yaml_workflow_is_read_as_well(tmp_path: Path) -> None:
    80:def test_every_action_is_pinned_to_a_commit() -> None:
    docs/CONTRIBUTING.md:88:from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    AGENTS.md:32:uv run --group dev pytest -q -n auto         # tests only, across the machine's cores (pytest-xdist)
    CPUS=1

### Call 6

Command:
    sed -n 74,96p docs/CONTRIBUTING.md; sed -n 70,82p .sdlc/config.toml; ls templates | grep -i plan; cat templates/plan.md 2>/dev/null | head -40
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_hand_gate.py"); t=p.read_text()
    t=t.replace("""line = 'uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"'""","""line = 'uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal'""",1)
    t=t.replace('''    """237 R13: this repo's check runs pytest across the share a gate gives it, and across every
        core when run by hand."""''','''    """237 R13: this repo's check runs pytest across the share a gate gives it, and across every
        core when run by hand; 387: with worksteal, so no worker sits idle at the end."""''',1)
    p.write_text(t)
    p=Path("tests/test_round_tests.py"); t=p.read_text()
    for n in "32":
        old=f"pytest -q -n {n} tests/test_a.py"; assert old in t
        t=t.replace(old,f"pytest -q -n {n} --dist worksteal tests/test_a.py")
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     tests/test_hand_gate.py   | 4 ++--
     tests/test_round_tests.py | 4 ++--
     2 files changed, 4 insertions(+), 4 deletions(-)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_tests.py::test_round_check_runs_its_steps_in_order tests/test_round_tests.py::test_round_check_with_no_changed_path_runs_the_always_set_and_validates 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_check_sh_takes_the_share - AssertionErro...
    FAILED tests/test_round_tests.py::test_round_check_runs_its_steps_in_order - ...
    FAILED tests/test_round_tests.py::test_round_check_with_no_changed_path_runs_the_always_set_and_validates
    3 failed in 1.96s

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("check.sh"); t=p.read_text()
    old='''# the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`'''
    new='''# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped`'''
    assert old in t; t=t.replace(old,new)
    old='pytest -q -n "${SDLC_CPUS:-auto}"\n'; assert old in t
    t=t.replace(old,'pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal\n'); p.write_text(t)
    p=Path("round-check.sh"); t=p.read_text()
    old='pytest -q -n "${SDLC_CPUS:-auto}" "${tests[@]}"'; assert old in t
    t=t.replace(old,'pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal "${tests[@]}"')
    old="# `tests/` for all. No tolerance for pytest's exit 5, as in `check.sh`."; assert old in t
    t=t.replace(old,"# `tests/` for all, scheduled by `worksteal`. No tolerance for pytest's exit 5, as in `check.sh`.")
    p.write_text(t)
    EOF
    sed -n 8,15p check.sh; grep -n "worksteal" round-check.sh
Exit: 0
Output:
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal
    26:# `tests/` for all, scheduled by `worksteal`. No tolerance for pytest's exit 5, as in `check.sh`.
    34:uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal "${tests[@]}"

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("round-check.sh"); t=p.read_text()
    old="""# The tests `.sdlc/round-tests.py` picks for the changed paths, the always-run set among them, or
    # `tests/` for all, scheduled by `worksteal`. No tolerance for pytest's exit 5, as in `check.sh`."""
    new="""# The tests `.sdlc/round-tests.py` picks for the changed paths, the always-run set among them, or
    # `tests/` for all, with `worksteal` as in `check.sh`. No tolerance for pytest's exit 5 either."""
    assert old in t; p.write_text(t.replace(old,new))
    p=Path("check.sh"); t=p.read_text()
    old="""# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason."""
    new="""# the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    # worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
    # expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
    # without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason."""
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' check.sh round-check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_tests.py::test_round_check_runs_its_steps_in_order tests/test_round_tests.py::test_round_check_with_no_changed_path_runs_the_always_set_and_validates
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.80s

### Call 12

Command:
    (grep -qxF '      - run: uv run --group dev pytest -q -n auto --dist worksteal' .github/workflows/check.yml && echo ci-pass || echo ci-red) ; (grep -qF '"pytest-xdist>=3.2",' pyproject.toml && grep -qF '{ name = "pytest-xdist", specifier = ">=3.2" }' uv.lock && echo floor-pass || echo floor-red)
Exit: 0
Output:
    ci-red
    floor-red

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".github/workflows/check.yml"); t=p.read_text()
    old="      - run: uv run --group dev pytest -q -n auto\n"; assert t.count(old)==1
    t=t.replace(old,"      - run: uv run --group dev pytest -q -n auto --dist worksteal\n"); p.write_text(t)
    p=Path("pyproject.toml"); t=p.read_text()
    old='  "pytest-xdist>=3",\n'; assert old in t
    t=t.replace(old,'  "pytest-xdist>=3.2",\n')
    old="# pytest-xdist, which runs the suite across the cores (`-n auto`), and Playwright"
    assert old in t
    t=t.replace(old,"# pytest-xdist, which runs the suite across the cores (`-n auto --dist worksteal`, from 3.2), and\n# Playwright",1)
    p.write_text(t)
    EOF
    sed -n 10,16p pyproject.toml
Exit: 0
Output:
    [dependency-groups]
    # The same two libraries the script declares, so the tests import exactly what it runs with, and
    # pytest-xdist, which runs the suite across the cores (`-n auto --dist worksteal`, from 3.2), and
    # Playwright, which drives the
    # board in a browser (tests/test_board_browser.py): test dependencies only, never a script's.
    dev = [
      "pytest>=8",

### Call 14

Command:
    uv lock 2>&1 | tail -3 && git diff --stat uv.lock && git diff uv.lock
Exit: 0
Output:
    Resolved 14 packages in 59ms
     uv.lock | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    diff --git a/uv.lock b/uv.lock
    index 8614bee1..b9422b59 100644
    --- a/uv.lock
    +++ b/uv.lock
    @@ -294,7 +294,7 @@ dev = [
     dev = [
         { name = "playwright", specifier = ">=1.49" },
         { name = "pytest", specifier = ">=8" },
    -    { name = "pytest-xdist", specifier = ">=3" },
    +    { name = "pytest-xdist", specifier = ">=3.2" },
         { name = "python-frontmatter", specifier = ">=1.1" },
         { name = "pyyaml", specifier = ">=6.0" },
         { name = "ruff", specifier = ">=0.6" },

### Call 15

Command:
    grep -qxF '      - run: uv run --group dev pytest -q -n auto --dist worksteal' .github/workflows/check.yml && grep -qxF '      - run: uv run --group dev pytest -q -m portable' .github/workflows/check.yml
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    grep -qF '"pytest-xdist>=3.2",' pyproject.toml && grep -qF '{ name = "pytest-xdist", specifier = ">=3.2" }' uv.lock
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    sed -n 26,36p AGENTS.md
Exit: 0
Output:
    ## Commands

    ```bash
    ./check.sh                                   # the full gate: ruff check, ruff format --check,
                                                 # pytest -n "${SDLC_CPUS:-auto}" (a gate's share),
                                                 # claude plugin validate --strict
    uv run --group dev pytest -q -n auto         # tests only, across the machine's cores (pytest-xdist)
    uv run --group dev pytest -q -m portable     # what CI's Windows job runs
    uv run --group dev pytest tests/test_sdlc.py::test_name -q   # one test
    uv run --group dev ruff format .             # fix formatting
    claude --plugin-dir <path-to-clone>          # load the plugin in a session without the marketplace

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); t=p.read_text()
    old='''                                             # pytest -n "${SDLC_CPUS:-auto}" (a gate's share),
                                                 # claude plugin validate --strict
    uv run --group dev pytest -q -n auto         # tests only, across the machine's cores (pytest-xdist)
    '''
    new='''                                             # pytest -n "${SDLC_CPUS:-auto}" --dist worksteal
                                                 # (a gate's share), claude plugin validate --strict
    uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the cores (pytest-xdist)
    '''
    assert old in t; p.write_text(t.replace(old,new))
    p=Path("docs/CONTRIBUTING.md"); t=p.read_text()
    old='''./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}", claude plugin validate --strict
    uv run --group dev pytest -q -n auto          # tests only, across the machine's cores
    '''
    new='''./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
    uv run --group dev pytest -q -n auto --dist worksteal   # tests only, across the machine's cores
    '''
    assert old in t; t=t.replace(old,new)
    old='''a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    the machine's pool, `[machine] slots`), else one per core.'''
    new='''a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    the machine's pool, `[machine] slots`), else one per core, scheduled by xdist's `worksteal`: a
    worker that runs out takes queued tests from a busy one, so none sits idle while the last finish.'''
    assert old in t; t=t.replace(old,new)
    p.write_text(t)
    p=Path(".sdlc/config.toml"); t=p.read_text()
    old='uv run --group dev pytest -q -n auto --junitxml="$f"'; assert old in t
    t=t.replace(old,'uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f"')
    old="# Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on\n"
    assert old in t
    t=t.replace(old,"# Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its\n# JUnit report printed alone on\n")
    p.write_text(t)
    EOF
    sed -n 74,80p .sdlc/config.toml
Exit: 0
Output:
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the

### Call 19

Command:
    grep -rln "test_times\|config.toml" tests/ | head; awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md | head; git diff --stat
Exit: 0
Output:
    tests/test_host_cases.py
    tests/test_factory_depth.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_findings.py
    tests/test_train.py
    tests/factory_helpers.py
    AGENTS.md: 12: 103
    AGENTS.md: 32: 101
     .github/workflows/check.yml | 2 +-
     .sdlc/config.toml           | 9 +++++----
     AGENTS.md                   | 6 +++---
     check.sh                    | 9 +++++----
     docs/CONTRIBUTING.md        | 7 ++++---
     pyproject.toml              | 7 ++++---
     round-check.sh              | 4 ++--
     tests/test_hand_gate.py     | 4 ++--
     tests/test_round_tests.py   | 4 ++--
     uv.lock                     | 2 +-
     10 files changed, 29 insertions(+), 25 deletions(-)

### Call 20

Command:
    grep -rln "AGENTS.md\|CONTRIBUTING.md" tests/*.py | head -20
Exit: 0
Output:
    tests/test_board_browser.py
    tests/test_archive.py
    tests/test_host_cases.py
    tests/test_config_resolution.py
    tests/test_preflight.py
    tests/test_factory_docs.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_modules.py
    tests/test_readiness.py
    tests/test_registry.py
    tests/test_setup_lifecycle.py
    tests/test_sdlc.py
    tests/test_skills.py

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 387
Exit: 1
Output:
    1593 |         "uv run --quiet --group dev ruff format --check --force-exclude kept.py sub dir/spaced.py",
    1594 |         "uv run --quiet --script .sdlc/round-tests.py",
    1595 |         "uv run --quiet --group dev pytest -q -n 3 --dist worksteal tests/test_a.py tests/test_b.py",
         |                                                                                                     ^
    1596 |         "claude plugin validate --strict .",
    1597 |         "claude plugin validate --strict plugins/factory",
         |

    E501 Line too long (101 > 100)
        --> tests/test_round_tests.py:1623:101
         |
    1621 |     assert code == 0 and log == [
    1622 |         "uv run --quiet --script .sdlc/round-tests.py",
    1623 |         "uv run --quiet --group dev pytest -q -n 2 --dist worksteal tests/test_a.py tests/test_b.py",
         |                                                                                                     ^
    1624 |         "claude plugin validate --strict .",
    1625 |         "claude plugin validate --strict plugins/factory",
         |

    Found 2 errors.

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_round_tests.py"); t=p.read_text()
    for n in "32":
        old=f'        "uv run --quiet --group dev pytest -q -n {n} --dist worksteal tests/test_a.py tests/test_b.py",\n'
        new=f'        "uv run --quiet --group dev pytest -q -n {n} --dist worksteal "\n        "tests/test_a.py tests/test_b.py",\n'
        assert old in t; t=t.replace(old,new)
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff check tests/test_round_tests.py && uv run --quiet --group dev ruff format --check tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 23

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_tests.py::test_round_check_runs_its_steps_in_order tests/test_round_tests.py::test_round_check_with_no_changed_path_runs_the_always_set_and_validates
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 29.97s

### Call 24

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 387
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 6300 passed, 62 skipped in 682.32s (0:11:22)

### Call 25

Command:
    env | grep -i "BASH_.*TIMEOUT"; cd <path-to-clone>/.claude/worktrees/387-xdist-worksteal && sed -n 2380,2412p tests/test_machine.py; git log -3 --format='%h %s' -- tests/test_machine.py
Exit: 0
Output:
        root = _pool(tmp_path, monkeypatch)
        calls = _real_session(monkeypatch)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"]
        assert call["env"][factory.MACHINE_HELD] == "1"


    @pytest.mark.parametrize(
        ("host", "told"),
        [({}, ("420000", "900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "60000", "BASH_MAX_TIMEOUT_MS": "3600000"},
          ("360000", "3900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "x"}, ("420000", "900000"))],
    )  # fmt: skip
    cc5b165d Mid-run findings and directions as a native part of the factory
    56121435 Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change

### Call 26

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.55s

### Call 27

Command:
    cat templates/notes.md 2>/dev/null | head -30
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 28

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    401 files already formatted

