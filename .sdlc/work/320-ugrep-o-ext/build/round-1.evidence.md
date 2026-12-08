# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a70e750e-f1e5-4d1c-a027-4a019e7d6ccc
Task: build

### Call 1

Command:
    ls .sdlc/work/320-ugrep-o-ext && cat .sdlc/work/320-ugrep-o-ext/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - Never weaker for BSD or GNU grep: when in doubt, refuse.
    - The check runs nothing to decide (no `grep --version` of an agent-named binary).

    ## Open questions

    - Is the command word alone (`ug`, `ugrep`) enough proof, or must `grep` that resolves to ugrep
      also pass? The safer first cut takes only the explicit `ug`/`ugrep` words.

    ## Approach

    In `read_only_command()`, treat `ug` and `ugrep` as their own command, allowed on the same terms
    as grep but with `-O` read as ugrep's extension filter; keep refusing `-O` for `grep`. Add tests for
    both, and for a `grep` that only looks like ugrep. Run the gate.
    ?? .sdlc/work/320-ugrep-o-ext/
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99

### Call 2

Command:
    grep -n "GREP_FOLLOWS\|def read_only_command\|READ_ONLY_WORDS\|\"grep\"\|'grep'\|ugrep\|\bug\b" plugins/factory/scripts/landing.py | head -50; grep -rn "GREP_FOLLOWS\|read_only_command" --include=*.py plugins tests scripts | grep -v "^plugins/factory/scripts/landing.py" | head -30
Exit: 0
Output:
    1117:# characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,
    1118:# ugrep's own `--dereference` among them), with `=value` or not.
    1119:GREP_FOLLOWS_LONG = ("--dereference-recursive", "--dereference-files")
    1120:GREP_FOLLOWS_MIN = 3
    1121:# ugrep's `-d`/`--directories` action that follows links: refused wherever a word holds it, as
    1123:GREP_FOLLOWS_ACTION = "dereference-recurse"
    1124:# ugrep's options that run a program (`--filter`, `--pager`, `--view`), write a file
    1126:# `---FILE`). ugrep takes no prefix of a long option, and GNU and BSD grep have none of these.
    1180:def read_only_command(text: str, checkout: Path) -> str | None:
    1185:    flags that follow symlinks as it recurses (`GREP_FOLLOWS`, any prefix of one of
    1186:    `GREP_FOLLOWS_LONG` grep would take for it, and `GREP_FOLLOWS_ACTION`) and none of ugrep's
    1215:            prefix = len(name) - 2 >= GREP_FOLLOWS_MIN
    1216:            if program == "grep" and (
    1217:                (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
    1218:                or (short and GREP_FOLLOWS & set(word[1:]))
    1219:                or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
    1220:                or word == GREP_FOLLOWS_ACTION
    1223:            if program == "grep" and (name in GREP_REFUSED_LONG or word.startswith("---")):
    1225:                    f"`{word}` makes grep (ugrep) run a program, write a file or read options "
    (eval):1: no matches found: --include=*.py

### Call 3

Command:
    sed -n 1095,1260p plugins/factory/scripts/landing.py; grep -rln "read_only_command\|GREP_FOLLOWS" plugins tests scripts docs
Exit: 0
Output:
    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name` and `command`; or why they can't be read."""
        pre, said = _preflight(folder, tree)
        if pre is None:
            return [], f"preflight couldn't be read: {said.strip()[-300:]}"
        part = pre.get("checks") or {}
        if part.get("problems"):
            return [], "; ".join(part["problems"])
        return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None


    # The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,
    # which the script writes, is the hash of the file it judged; the reply under it opens with its
    # answer (`factory.CHECKS_RE`).
    plugins/factory/scripts/landing.py
    plugins/factory/scripts/autopilot.py
    tests/test_train.py
    tests/test_autopilot.py

### Call 4

Command:
    grep -n "read_only_command\|GREP_\|READ_ONLY_PROGRAMS" plugins/factory/scripts/autopilot.py tests/test_train.py tests/test_autopilot.py; grep -rn "ugrep\|READ_ONLY_PROGRAMS\|grep, cat" plugins/factory/README.md docs/*.md | head
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:840:    `read_only_command()` refuses. Skills' cases, and what `land-check`
    plugins/factory/scripts/autopilot.py:865:        if refused := factory.landing.read_only_command(check["command"], tree):
    tests/test_train.py:3367:def test_read_only_command_passes(tmp_path, command) -> None:
    tests/test_train.py:3371:    assert factory.landing.read_only_command(command, tmp_path) is None, command
    tests/test_train.py:3376:def test_read_only_command(tmp_path, command, named) -> None:
    tests/test_train.py:3391:    why = factory.landing.read_only_command(command, checkout)
    tests/test_autopilot.py:1668:    """R21: acceptance checks every one of which `read_only_command()` passes run through

### Call 5

Command:
    sed -n 3270,3400p tests/test_train.py; grep -rn "read-only list\|cat, head" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
            try:
                (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
            except OSError:
                pytest.skip("this account can't make a symlink")
        why = factory.landing.read_only_command(command, checkout)
        assert why is not None and named in why, (command, why)
        if named == "--config":  # 298 R13 (2026-11-21-26): said of grep, as ugrep, never "makes ugrep"
            assert why == (
                "`--config` makes grep (ugrep) run a program, write a file or read options from one"
            ), why


    CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"

    plugins/factory/README.md:174:  build, checks changed since your yes that the script's read-only list and the approver haven't
    plugins/factory/README.md:203:  passes the read-only list and the approver judges it harmless, its
    plugins/factory/README.md:464:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read
    plugins/factory/README.md:880:excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    plugins/factory/README.md:964:read-only list, else held, an attempt recorded either way and never a landing step, so the
    docs/REFERENCE.md:957:read-only list, and holds them for the landing otherwise (`plugins/factory/README.md`). Checks

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    "test -f README.md\\ngrep -q one README.md",
    ]
    ''','''    "test -f README.md\\ngrep -q one README.md",
        # 320: ugrep named as itself reads `-O` as its extension filter, not BSD's follow.
        "ugrep -r -O md keep src",
        "ugrep -rnOmd keep src",
        "ugrep -r --file-extension=md keep src",
        "ugrep -q keep README.md",
    ]
    ''',1)
    s=s.replace('''    ("cat 'unclosed", "quote"),''','''    # 320: `-O` stays refused for any grep not named as ugrep, one that looks like it included;
        # ugrep keeps every other refusal, and `ug`, which loads a `.ugrep` config, stays off the list.
        ("grep -r -O md keep src", "-O"),
        ("grep --no-config -rOmd keep src", "-rOmd"),
        ("grep -r --file-extension=md -O md keep src", "-O"),
        ("ugrep -R keep .", "-R"),
        ("ugrep -rS keep .", "-rS"),
        ("ugrep -rOmdS keep .", "-rOmdS"),
        ("ugrep -r --dereference-files keep .", "--dereference-files"),
        ("ugrep -d dereference-recurse keep .", "dereference-recurse"),
        ("ugrep --filter='txt:touch ran' -q keep README.md", "--filter"),
        ("ugrep ---my.cfg keep README.md", "---my.cfg"),
        ("ugrep -r -O md keep /etc", "/etc"),
        ("ug -r -O md keep src", "`ug`"),
        ("/usr/local/bin/ugrep -r -O md keep src", "/usr/local/bin/ugrep"),
        ("cat 'unclosed", "quote"),''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k read_only_command 2>&1 | tail -15
Exit: 0
Output:
    tests/test_train.py:3412: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_read_only_command_passes[ugrep -r -O md keep src]
    FAILED tests/test_train.py::test_read_only_command_passes[ugrep -rnOmd keep src]
    FAILED tests/test_train.py::test_read_only_command_passes[ugrep -r --file-extension=md keep src]
    FAILED tests/test_train.py::test_read_only_command_passes[ugrep -q keep README.md]
    FAILED tests/test_train.py::test_read_only_command[ugrep -R keep .--R] - Asse...
    FAILED tests/test_train.py::test_read_only_command[ugrep -rS keep .--rS] - As...
    FAILED tests/test_train.py::test_read_only_command[ugrep -rOmdS keep .--rOmdS]
    FAILED tests/test_train.py::test_read_only_command[ugrep -r --dereference-files keep .---dereference-files]
    FAILED tests/test_train.py::test_read_only_command[ugrep -d dereference-recurse keep .-dereference-recurse]
    FAILED tests/test_train.py::test_read_only_command[ugrep --filter='txt:touch ran' -q keep README.md---filter]
    FAILED tests/test_train.py::test_read_only_command[ugrep ---my.cfg keep README.md----my.cfg]
    FAILED tests/test_train.py::test_read_only_command[ugrep -r -O md keep /etc-/etc]
    12 failed, 78 passed, 153 deselected in 12.68s

### Call 7

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''READ_ONLY_PROGRAMS = frozenset({"grep", "cat", "head", "tail", "wc", "test", "[", "true", "false",
                                    "git"})  # fmt: skip''','''READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
                                    "false", "git"})  # fmt: skip''')
    rep('''GREP_FOLLOWS = frozenset("RSO")
    ''','''GREP_FOLLOWS = frozenset("RSO")
    # The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    # extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    # with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    # program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    GREPS = frozenset({"grep", "ugrep"})
    UGREP_EXTENSION = frozenset("O")
    ''')
    rep('''`GREP_FOLLOWS_LONG`, and `GREP_FOLLOWS_ACTION`) and none of ugrep's''','''`GREP_FOLLOWS_LONG`, and `GREP_FOLLOWS_ACTION`; `ugrep`, one of `GREPS`, may take `-O`, its
        `UGREP_EXTENSION`) and none of ugrep's''')
    rep('''        for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):''','''        follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
            for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):''')
    rep('''            if program == "grep" and (
                    (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                    or (short and GREP_FOLLOWS & set(word[1:]))''','''            if program in GREPS and (
                    (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                    or (short and follows & set(word[1:]))''')
    rep('''            if program == "grep" and (name in GREP_REFUSED_LONG''','''            if program in GREPS and (name in GREP_REFUSED_LONG''')
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1180,1200p plugins/factory/scripts/landing.py
    uv run --group dev pytest -q tests/test_train.py -k read_only_command 2>&1 | tail -3
Exit: 0
Output:
        `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; `grep` none of the
        flags that follow symlinks as it recurses (`GREP_FOLLOWS`, any prefix of one of
        `GREP_FOLLOWS_LONG` grep would take for it, and `GREP_FOLLOWS_ACTION`) and none of ugrep's
        `GREP_REFUSED_LONG`, nor `---FILE`; and no word, nor an option's value (after `=`, or
        glued to a short option), is absolute, starts `~`, has a `..` component, or names an existing
        path that resolves outside `checkout`. That last rule sees only the paths the words name: a
        symlink out met by a program walking the tree itself is refused only by the grep flags above,
        grep being the one program on the list that can follow a link as it recurses. It never runs
        anything, and never judges intent: `cat .env` passes, which is why the approver reads it
        too."""
        parts, why = _simple_commands(text)
        if why:
            return why
        for part in parts:
            try:
                words = shlex.split(part, posix=True)
            except ValueError as e:
    FAILED tests/test_train.py::test_read_only_command[ugrep ---my.cfg keep README.md----my.cfg]
    FAILED tests/test_train.py::test_read_only_command[ugrep -r -O md keep /etc-/etc]
    12 failed, 78 passed, 153 deselected in 4.66s

### Call 8

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''READ_ONLY_PROGRAMS = frozenset({"grep", "cat", "head", "tail", "wc", "test", "[", "true", "false",
                                    "git"})  # fmt: skip''','''READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
                                    "false", "git"})  # fmt: skip''')
    rep('''GREP_FOLLOWS = frozenset("RSO")
    ''','''GREP_FOLLOWS = frozenset("RSO")
    # The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    # extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    # with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    # program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    GREPS = frozenset({"grep", "ugrep"})
    UGREP_EXTENSION = frozenset("O")
    ''')
    rep('''`READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; `grep` none of the
        flags that follow symlinks as it recurses (`GREP_FOLLOWS`, any prefix of one of
        `GREP_FOLLOWS_LONG` grep would take for it, and `GREP_FOLLOWS_ACTION`) and none of ugrep's''','''`READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
        none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
        `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
        `GREP_FOLLOWS_ACTION`) and none of ugrep's''')
    rep('''        for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):''','''        follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
            for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):''')
    rep('''            if program == "grep" and (
                    (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                    or (short and GREP_FOLLOWS & set(word[1:]))''','''            if program in GREPS and (
                    (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
                    or (short and follows & set(word[1:]))''')
    rep('''            if program == "grep" and (name in GREP_REFUSED_LONG''','''            if program in GREPS and (name in GREP_REFUSED_LONG''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k read_only_command 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 80%]
    ..................                                                       [100%]
    90 passed, 153 deselected in 2.18s

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev pytest -q tests/test_autopilot.py -k "read_only or precheck or R21" 2>&1 | tail -2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    .                                                                        [100%]
    1 passed, 107 deselected in 3.67s

## Run 2

Session: a70e750e-f1e5-4d1c-a027-4a019e7d6ccc
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py -k read_only_command
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 80%]
    ..................                                                       [100%]
    90 passed, 153 deselected in 1.49s

### Call 2

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev pytest -q tests/test_autopilot.py -k "read_only or precheck or R21"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 107 deselected in 2.29s

