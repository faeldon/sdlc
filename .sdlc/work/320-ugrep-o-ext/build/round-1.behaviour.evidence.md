# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b951ad16-9e8c-4e53-83fa-632df6f63936
Task: review

### Call 1

Command:
    cd .sdlc/work/320-ugrep-o-ext && ls -R . && git -C ../../.. log --oneline -5 && git -C ../../.. status --short
Exit: 0
Output:
    ./runs:
    builder.sessions
    costs.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/320-ugrep-o-ext/

### Call 2

Command:
    git -C <path-to-clone>/.claude/worktrees/320-ugrep-o-ext diff
Exit: 0
Output:
         ("grep --config=.ugrep keep README.md", "--config=.ugrep"),
         ("grep ---my.cfg keep README.md", "---my.cfg"),
    +    # 320: `-O` stays refused for any grep not named as ugrep, one that looks like it included;
    +    # ugrep keeps every other refusal, and `ug`, which loads a `.ugrep` config, stays off the list.
    +    ("grep -r -O md keep src", "-O"),
    +    ("grep --no-config -rOmd keep src", "-rOmd"),
    +    ("grep -r --file-extension=md -O md keep src", "-O"),
    +    ("ugrep -R keep .", "-R"),
    +    ("ugrep -rS keep .", "-rS"),
    +    ("ugrep -rOmdS keep .", "-rOmdS"),
    +    ("ugrep -r --dereference-files keep .", "--dereference-files"),
    +    ("ugrep -d dereference-recurse keep .", "dereference-recurse"),
    +    ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
    +    ("ugrep ---my.cfg keep README.md", "---my.cfg"),
    +    ("ugrep -r -O md keep /etc", "/etc"),
    +    ("ug -r -O md keep src", "`ug`"),
    +    ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
         ("cat 'unclosed", "quote"),
         ("cat README.md &&", "empty"),
     ]

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/320-ugrep-o-ext; grep -n "read_only_command\|def cmd_precheck\|def checks_clearance\|landing" plugins/factory/scripts/factory.py | head -30; grep -n "read_only_command(\|def cmd_precheck\|def checks_clearance" plugins/factory/scripts/*.py; grep -n "def test.*precheck" tests/*.py | head -20; command -v ugrep ug; ls .sdlc/work/320-ugrep-o-ext
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1300:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:1324:        if why := read_only_command(c["command"], tree):
    plugins/factory/scripts/landing.py:1352:def cmd_precheck(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:1355:    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    plugins/factory/scripts/landing.py:1382:        if off := read_only_command(check["command"], root):
    tests/test_autopilot.py:384:def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_depth.py:375:def test_build_question_names_the_precheck(tmp_path, capsys) -> None:
    tests/test_land.py:1966:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    tests/test_land.py:1989:def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    tests/test_land.py:2011:def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
    tests/test_land.py:2026:def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
    tests/test_land.py:2044:def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    tests/test_land.py:2076:def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    tests/test_land.py:2241:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    tests/test_factory_loop.py:257:def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:
    build
    decisions.md
    intent.md
    reviews
    runs

### Call 4

Command:
    S=$(mktemp -d) && cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    root = Path(sys.argv[2])
    for cmd in [
        "ugrep -r -O md keep docs",
        "ugrep -rnOmd keep docs",
        "ugrep -Omd -q keep README.md && test -f README.md",
        "ugrep -O md keep docs | wc -l",
        "grep -r -O md keep docs",
        "grep -rOmd keep docs",
        "ug -r -O md keep docs",
        "/usr/bin/ugrep -O md keep docs",
        "ugrep -R keep docs",
        "ugrep -S keep docs",
        "grep -R keep docs",
        "grep -S keep docs",
        "ugrep --dereference keep docs",
        "grep --dereference-recursive keep docs",
        "ugrep --pager=sh keep docs",
        "ugrep --save-config keep docs",
        "ugrep -O md keep ../x",
    ]:
        print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
    EOF
    uv run --quiet --with python-frontmatter python "$S/probe.py" plugins/factory/scripts/factory.py "$PWD"
Exit: 0
Output:
    'ugrep -r -O md keep docs' -> PASSES
    'ugrep -rnOmd keep docs' -> PASSES
    'ugrep -Omd -q keep README.md && test -f README.md' -> PASSES
    'ugrep -O md keep docs | wc -l' -> PASSES
    'grep -r -O md keep docs' -> `-O` makes grep follow symlinks, which can lead out of the checkout
    'grep -rOmd keep docs' -> `-rOmd` makes grep follow symlinks, which can lead out of the checkout
    'ug -r -O md keep docs' -> `ug` isn't a read-only program the list names
    '/usr/bin/ugrep -O md keep docs' -> `/usr/bin/ugrep` isn't a read-only program the list names
    'ugrep -R keep docs' -> `-R` makes grep follow symlinks, which can lead out of the checkout
    'ugrep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'grep -R keep docs' -> `-R` makes grep follow symlinks, which can lead out of the checkout
    'grep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --dereference keep docs' -> `--dereference` makes grep follow symlinks, which can lead out of the checkout
    'grep --dereference-recursive keep docs' -> `--dereference-recursive` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --pager=sh keep docs' -> `--pager=sh` makes grep (ugrep) run a program, write a file or read options from one
    'ugrep --save-config keep docs' -> `--save-config` makes grep (ugrep) run a program, write a file or read options from one
    'ugrep -O md keep ../x' -> `../x` has a `..` component

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py -k read_only_command
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 80%]
    ..................                                                       [100%]
    90 passed, 153 deselected in 53.55s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k precheck
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 155 deselected in 60.52s (0:01:00)

## Run 2

Session: 9360764f-afe2-47c9-859c-4b88f03a5f49
Task: mend

### Call 1

Command:
    ls .sdlc/work/320-ugrep-o-ext .sdlc/work/320-ugrep-o-ext/build .sdlc/work/320-ugrep-o-ext/reviews/round-1; git status --short; git log --oneline -3
Exit: 0
Output:
    .sdlc/work/320-ugrep-o-ext/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/320-ugrep-o-ext/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/320-ugrep-o-ext/
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99

### Call 2

Command:
    git diff
Exit: 0
Output:
         ("grep --config=.ugrep keep README.md", "--config=.ugrep"),
         ("grep ---my.cfg keep README.md", "---my.cfg"),
    +    # 320: `-O` stays refused for any grep not named as ugrep, one that looks like it included;
    +    # ugrep keeps every other refusal, and `ug`, which loads a `.ugrep` config, stays off the list.
    +    ("grep -r -O md keep src", "-O"),
    +    ("grep --no-config -rOmd keep src", "-rOmd"),
    +    ("grep -r --file-extension=md -O md keep src", "-O"),
    +    ("ugrep -R keep .", "-R"),
    +    ("ugrep -rS keep .", "-rS"),
    +    ("ugrep -rOmdS keep .", "-rOmdS"),
    +    ("ugrep -r --dereference-files keep .", "--dereference-files"),
    +    ("ugrep -d dereference-recurse keep .", "dereference-recurse"),
    +    ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
    +    ("ugrep ---my.cfg keep README.md", "---my.cfg"),
    +    ("ugrep -r -O md keep /etc", "/etc"),
    +    ("ug -r -O md keep src", "`ug`"),
    +    ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
         ("cat 'unclosed", "quote"),
         ("cat README.md &&", "empty"),
     ]

### Call 3

Command:
    uv run --quiet --with python-frontmatter python - plugins/factory/scripts/factory.py "$PWD" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    sys.dont_write_bytecode = True
    spec.loader.exec_module(factory)
    root = Path(sys.argv[2])
    for cmd in [
        "ugrep -r -O md keep docs",
        "ugrep -rnOmd keep docs",
        "ugrep -Omd -q keep README.md && test -f README.md",
        "ugrep -O md keep docs | wc -l",
        "grep -r -O md keep docs",
        "grep -rOmd keep docs",
        "ug -r -O md keep docs",
        "/usr/bin/ugrep -O md keep docs",
        "ugrep -R keep docs",
        "ugrep -S keep docs",
        "grep -R keep docs",
        "grep -S keep docs",
        "ugrep --dereference keep docs",
        "grep --dereference-recursive keep docs",
        "ugrep --pager=sh keep docs",
        "ugrep --save-config keep docs",
        "ugrep -O md keep ../x",
    ]:
        print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
    EOF
Exit: 0
Output:
    'ugrep -r -O md keep docs' -> PASSES
    'ugrep -rnOmd keep docs' -> PASSES
    'ugrep -Omd -q keep README.md && test -f README.md' -> PASSES
    'ugrep -O md keep docs | wc -l' -> PASSES
    'grep -r -O md keep docs' -> `-O` makes grep follow symlinks, which can lead out of the checkout
    'grep -rOmd keep docs' -> `-rOmd` makes grep follow symlinks, which can lead out of the checkout
    'ug -r -O md keep docs' -> `ug` isn't a read-only program the list names
    '/usr/bin/ugrep -O md keep docs' -> `/usr/bin/ugrep` isn't a read-only program the list names
    'ugrep -R keep docs' -> `-R` makes grep follow symlinks, which can lead out of the checkout
    'ugrep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'grep -R keep docs' -> `-R` makes grep follow symlinks, which can lead out of the checkout
    'grep -S keep docs' -> `-S` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --dereference keep docs' -> `--dereference` makes grep follow symlinks, which can lead out of the checkout
    'grep --dereference-recursive keep docs' -> `--dereference-recursive` makes grep follow symlinks, which can lead out of the checkout
    'ugrep --pager=sh keep docs' -> `--pager=sh` makes grep (ugrep) run a program, write a file or read options from one
    'ugrep --save-config keep docs' -> `--save-config` makes grep (ugrep) run a program, write a file or read options from one
    'ugrep -O md keep ../x' -> `../x` has a `..` component

### Call 4

Command:
    uv run --group dev pytest tests/test_train.py -q -p no:cacheprovider -k read_only
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed, 152 deselected in 59.93s

### Call 5

Command:
    command -v ugrep ug
Exit: 1
Output:

