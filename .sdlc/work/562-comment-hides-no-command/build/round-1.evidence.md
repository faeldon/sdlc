# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f28bc592-2807-4a79-bfc4-b7c5dc446842
Task: build

### Call 1

Command:
    cd .sdlc/work/562-comment-hides-no-command && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.7s, so the command didn't run

### Call 2

Command:
    ls -R .sdlc/work/562-comment-hides-no-command; git status --short; git log --oneline -3
Exit: 0
Output:
    intent.md
    runs

    .sdlc/work/562-comment-hides-no-command/runs:
    builder.sessions
    machine-waits.jsonl
    session-start.jsonl
    ?? .sdlc/work/562-comment-hides-no-command/
    eb1c46c3 File 2026-12-24-31
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    55ddb6e0 Close 556-task-box-closing-reference

### Call 3

Command:
    grep -rn "_simple_commands\|read_only_command" plugins scripts tests docs README.md .sdlc/*.md AGENTS.md | grep -v '^.sdlc/work'; n=$(grep -n "def _simple_commands" plugins/factory/scripts/landing.py | cut -d: -f1); sed -n "$((n-130)),$((n+190))p" plugins/factory/scripts/landing.py
Exit: 0
Output:
        (185 R2–R8), from its entry `mine` in the train: `clear`, the `step` to name (`accept`, or
        `checks` for the approver's judgement), `why`, and what changed. Clear `as approved` when
        `checks.md` hashes to the `checks_sha` the yes covered (`train --begin`); otherwise the checks
        added or edited (`changed`: a name, command and own limit not among the approved, 529 R15)
        must each pass
        `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
        and the approver's judgement of the file as it stands (`read_checks_record()`, current when
        its `Judged:` hash is the file's) must open `CHECKS: HARMLESS`: missing or stale, `checks`;
        anything else, not clear, with its words. A state from before `checks_sha` approved
        nothing, so every check counts as changed. Removed checks run nothing; the approver is told."""
        sha = checks_sha(folder)
        approved = mine.get("checks") or []
        out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
               "current": [], "changed": [], "removed": [], "off_list": []}  # fmt: skip
        if "checks_sha" in mine and sha == mine["checks_sha"]:
            return {**out, "clear": True, "why": "as approved"}
        if sha is None:
            # Removed since the yes: nothing runs (`land_verdict()` reads no file as a PASS), and
            # nothing is left for the approver to judge.
            return {**out, "why": f"{CHANGED}: checks.md is gone, so there is nothing to judge"}

### Call 4

Command:
    n=$(grep -n "def test_read_only_command" tests/test_train.py | head -1 | cut -d: -f1); sed -n "$((n-140)),$((n+110))p" tests/test_train.py
Exit: 0
Output:
            encoding="utf-8",
        )
        _begin(root, capsys, "person")
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        assert state["changes"][found.name]["findings"] == ["D1", "D4"], state["changes"]
        assert state["changes"][plain.name]["findings"] == [], state["changes"]


    @needs_uv
    def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
        """185 R2: a change with checks, stacked over a base that moved: each reading names `accept`
        cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
        `build/land-accept.md` holds a second attempt, on its stacked commit. One change is stacked,
        and so accepted again, as each of a batch is (339)."""
        root = _repo(tmp_path, check="true")
        trees = [_ready(root, "aa", {"aa.txt": "aa\n"})]
        for tree in trees:
            _checks(tree, ("Its file", f"test -f {tree.name.split('-', 1)[1]}.txt"))
        _move(root, 1)
        fake_claude(tmp_path, monkeypatch)

### Call 5

Command:
    python3 - <<'E'
    p='tests/test_train.py'
    s=open(p,encoding='utf-8').read()
    s=s.replace('''    "ugrep -q keep README.md",
    ]
    ''','''    "ugrep -q keep README.md",
        # 562: a comment is read as the shell reads it, and a `#` inside a word or quotes is text.
        "grep -q keep README.md # the keep line",
        "true # first\\ngrep -q keep README.md # second",
        "grep -q a#b README.md",
        "grep -q '# keep' README.md",
    ]
    ''',1)
    s=s.replace('''    ("cat README.md &&", "empty"),
    ]
    ''','''    ("cat README.md &&", "empty"),
        # 562: a quote inside a comment opens nothing, so the command on the next line is judged.
        ("true # it's\\nrm -rf x\\n# '", "`rm`"),
        ("true # it's\\nrm -rf x # '", "`rm`"),
        ("true # it's\\nrm -rf x\\ntrue # '\\n", "`rm`"),
        ('true # say "\\nrm -rf x\\n# "', "`rm`"),
        ("true\\t#it's\\nrm -rf x\\n#'", "`rm`"),
        ("true;# it's\\nrm -rf x\\n# '", "`rm`"),
        ("true # it's\\r\\nrm -rf x\\r\\n# '", "`rm`"),
        ("true && # it's\\nrm -rf x\\n# '", "empty"),
        ("# it's\\nrm -rf x\\n# '", "empty"),
        # 562: what was refused for its comment's text before comments were read stays refused.
        ("true # it's", "quote"),
        ("cat README.md # see (this)", "("),
        ("cat README.md # one; two", "`two`"),
        ("cat README.md # not /etc/passwd", "/etc/passwd"),
    ]
    ''',1)
    s=s.replace('''

    CHECKS_HEAD = "# Checks''','''

    @pytest.mark.portable
    @pytest.mark.parametrize(
        "command, parts",
        [
            ("true # it's; rm\\ncat x", ["true ", "cat x"]),
            ("true #", ["true "]),
            ("true|#a\\ncat x", ["true", "", "cat x"]),
            ("grep a#b x; true", ["grep a#b x", " true"]),
            ("grep ''# x; true", ["grep ''# x", " true"]),
            ("grep ' # ' x; true", ["grep ' # ' x", " true"]),
            ('grep " # " x; true', ['grep " # " x', " true"]),
            # The shell's blanks are a space and a tab alone: after any other, `#` is in a word.
            ("grep \\v# x; true", ["grep \\v# x", " true"]),
        ],
    )
    def test_simple_commands_reads_a_comment_as_the_shell_does(command, parts) -> None:
        """562: an unquoted `#` that starts a word runs to the end of its line, which still splits;
        one inside a word or quotes is a character."""
        assert factory.landing._simple_commands(command) == (parts, None), command


    CHECKS_HEAD = "# Checks''',1)
    open(p,'w',encoding='utf-8').write(s)
    E
    git diff --stat
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" 2>&1 | tail -30
Exit: 0
Output:
    E       assert (['true', '#a...cat x'], None) == (['true', '', 'cat x'], None)
    E
    E         At index 0 diff: ['true', '#a', 'cat x'] != ['true', '', 'cat x']
    E         Use -v to get more diff

    tests/test_train.py:4207: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x\n# '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x # '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x\ntrue # '\n-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # say "\nrm -rf x\n# "-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true\t#it's\nrm -rf x\n#'-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true;# it's\nrm -rf x\n# '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # it's\r\nrm -rf x\r\n# '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true && # it's\nrm -rf x\n# '-empty]
    FAILED tests/test_train.py::test_read_only_command[# it's\nrm -rf x\n# '-empty]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true # it's; rm\ncat x-parts0]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true #-parts1]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true|#a\ncat x-parts2]
    12 failed, 106 passed, 250 deselected in 3.98s

### Call 6

Command:
    git grep -n -i "read-only list\|read-only program\|lone \`&\`" -- docs README.md plugins skills AGENTS.md scripts
Exit: 0
Output:
    plugins/factory/prompts/land-checks.md:10:The person approved this change's acceptance checks word for word when they said yes to its landing, and its `checks.md` has changed since. A train runs a change's acceptance checks unattended only
    plugins/factory/scripts/factory.py:2255:        "checks run before stage: test when every command is on the read-only list, "
    plugins/factory/scripts/factory.py:10080:        # since the yes, every changed command on the read-only list, and no current judgement.
    plugins/factory/scripts/factory.py:11241:    changed ones both the read-only list and the approver cleared; and autopilot before its
    plugins/factory/scripts/landing.py:2116:    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    plugins/factory/scripts/landing.py:2162:    """Why the shell command `text`, a changed acceptance check, isn't on the read-only list
    plugins/factory/scripts/landing.py:2188:            return f"`{program}` isn't a read-only program the list names"
    plugins/factory/scripts/train.py:1536:# its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    plugins/factory/skills/autopilot/SKILL.md:40:to Tier 2, never runs the skills' cases or an acceptance check the read-only list refuses, and it
    plugins/factory/skills/build/SKILL.md:340:> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    plugins/factory/skills/build/SKILL.md:638:     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`, with `timed_out`
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:233:when every added or edited command passes the script's read-only list and the approver judges it
    plugins/factory/skills/land/SKILL.md:338:  read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
    plugins/factory/skills/land/resume.md:13:the yes, and the read-only list or the approver didn't clear it: the reason says which), a
    scripts/metrics.py:79:`toolUseResult.backgroundTaskId`, or a lone `&` anywhere outside quotes and heredoc bodies; before
    scripts/metrics.py:917:    the background (a lone `&`), and whether it ran tests (the host's check, the hand gate, the
    scripts/metrics.py:961:    # A lone `&` anywhere: never `&&`, `>&`, `<&`, `&>`, `|&` or an escaped `\&`.
    scripts/sdlc.py:3889:    a host command is the host's own read-only listing, run like `close_list`."""
    skills/close/SKILL.md:78:with `-` as `_`. It is the repo's read-only listing of what a change's worktree left outside git.

### Call 7

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/landing.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''def _simple_commands(text: str) -> tuple[list[str], str | None]:
    ''','''def _simple_commands(text: str, comments: bool = True) -> tuple[list[str], str | None]:
    ''')
    r('''an unquoted glob past a command's first character, or a quote left open."""
        parts, quote, i = [""], None, 0
    ''','''an unquoted glob past a command's first character, or a quote left open. It reads a comment as
        the shell does: an unquoted `#` that starts a word (first in `text`, or after a space, a tab,
        a newline or a separator) runs to the next newline, which still splits, and is left out of its
        command, so a quote inside it opens nothing. With `comments` off, a `#` is always text."""
        parts, quote, i = [""], None, 0
    ''')
    r('''            quote = None if ch == "'" else quote
            elif ch in READ_ONLY_REFUSED or''','''            quote = None if ch == "'" else quote
            elif comments and ch == "#" and not quote and (i == 0 or text[i - 1] in " \\t\\n;|&"):
                end = text.find("\\n", i)
                i = len(text) if end < 0 else end
                continue
            elif ch in READ_ONLY_REFUSED or''')
    r('''grep being the one program on the list that can follow a link as it recurses. It never runs
        anything,''','''grep being the one program on the list that can follow a link as it recurses. `text` must pass
        read both ways, its comments left out as the shell does and then kept as text, so a comment
        hides no command and none makes a check pass that its words had refused (562). It never runs
        anything,''')
    r('''    parts, why = _simple_commands(text)
        if why:
            return why
        for part in parts:
    ''','''    parts, why = _simple_commands(text)
        if why:
            return why
        as_text, said = _simple_commands(text, comments=False)
        for part in parts + as_text:
    ''')
    i=s.index("def read_only_command"); j=s.index("def checks_sha")
    b=s[i:j]; k=b.rindex("    return None\n"); s=s[:i]+b[:k]+"    return said\n"+b[k+len("    return None\n"):]+s[j:]
    open(p,'w',encoding='utf-8').write(s)
    E
    git diff plugins
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" 2>&1 | tail -30
Exit: 0
Output:
            (tmp_path / "outside").mkdir()
            (tmp_path / "outside" / "secret").write_text("s\n", encoding="utf-8")
            if command.startswith("cat out-link"):
                if not hasattr(os, "symlink"):
                    pytest.skip("no symlinks here")
                try:
                    (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
                except OSError:
                    pytest.skip("this account can't make a symlink")
            why = factory.landing.read_only_command(command, checkout)
    >       assert why is not None and named in why, (command, why)
    E       AssertionError: ("true;# it's
    E         rm -rf x
    E         # '", 'an empty command between separators')
    E       assert ('an empty command between separators' is not None and '`rm`' in 'an empty command between separators')

    tests/test_train.py:4181: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_read_only_command[true;# it's\nrm -rf x\n# '-`rm`]
    1 failed, 117 passed, 250 deselected in 0.70s

### Call 8

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" 2>&1 | grep -E "^(FAILED|E  +Asser|[0-9]+ )"
Exit: 0
Output:
    E       AssertionError: ("true;# it's
    E       AssertionError: ("true # it's\r
    E       AssertionError: ("true && # it's
    E       AssertionError: ("# it's
    E       AssertionError: true # it's; rm
    E       AssertionError: true #
    E       AssertionError: true|#a
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x\n# '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x # '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # it's\nrm -rf x\ntrue # '\n-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true # say "\nrm -rf x\n# "-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true\t#it's\nrm -rf x\n#'-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true;# it's\nrm -rf x\n# '-empty]
    FAILED tests/test_train.py::test_read_only_command[true # it's\r\nrm -rf x\r\n# '-`rm`]
    FAILED tests/test_train.py::test_read_only_command[true && # it's\nrm -rf x\n# '-empty]
    FAILED tests/test_train.py::test_read_only_command[# it's\nrm -rf x\n# '-empty]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true # it's; rm\ncat x-parts0]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true #-parts1]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[true|#a\ncat x-parts2]
    12 failed, 106 passed, 250 deselected in 2.24s

### Call 9

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" 2>&1 | grep -E "^(FAILED|E  +Asser|[0-9]+ )"
Exit: 0
Output:
    E       AssertionError: grep a#b x; true
    E       AssertionError: grep ''# x; true
    E       AssertionError: grep " # " x; true
    E       AssertionError: grep # x; true
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[grep a#b x; true-parts3]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[grep ''# x; true-parts4]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[grep " # " x; true-parts6]
    FAILED tests/test_train.py::test_simple_commands_reads_a_comment_as_the_shell_does[grep \x0b# x; true-parts7]
    4 failed, 114 passed, 250 deselected in 0.90s

### Call 10

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" 2>&1 | grep -E "^(FAILED|E  +Asser|[0-9]+ )"
Exit: 0
Output:
    E       AssertionError: ("true # it's", None)
    E       AssertionError: ('cat README.md # see (this)', None)
    E       AssertionError: ('cat README.md # one; two', None)
    E       AssertionError: ('cat README.md # not /etc/passwd', None)
    FAILED tests/test_train.py::test_read_only_command[true # it's-quote] - Asser...
    FAILED tests/test_train.py::test_read_only_command[cat README.md # see (this)-(]
    FAILED tests/test_train.py::test_read_only_command[cat README.md # one; two-`two`]
    FAILED tests/test_train.py::test_read_only_command[cat README.md # not /etc/passwd-/etc/passwd]
    4 failed, 114 passed, 250 deselected in 0.94s

### Call 11

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands"
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 12

Command:
    uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 13

Command:
    git diff plugins | grep '^[+-]'; git status --short
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 14

Command:
    uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.5s, so the command didn't run

### Call 15

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands"
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 16

Command:
    uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303s, so the command didn't run

### Call 17

Command:
    uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 18

Command:
    git diff plugins | grep '^[+-]'; git status --short
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 19

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short && git diff plugins
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 20

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short && git diff plugins
Exit: 75
Output:
    562-comment-hides-no-command: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 21

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 301.4s, so the command didn't run

### Call 22

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 302.2s, so the command didn't run

### Call 23

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 301.7s, so the command didn't run

### Call 24

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 0
Output:
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed, 250 deselected in 1.36s
    All checks passed!
    2 files already formatted
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/562-comment-hides-no-command/
    [This command modified 1 file you've previously read: .sdlc/work/562-comment-hides-no-command/runs/machine-waits.jsonl. Call Read before editing.]

### Call 25

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 303s, so the command didn't run

## Run 2

Session: f28bc592-2807-4a79-bfc4-b7c5dc446842
Task: mend
Replaced: e8f53f4e543d33e2

### Call 1

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 302s, so the command didn't run

### Call 2

Command:
    git grep -n -i "read-only list\|read-only program\|lone \`&\`" -- docs README.md plugins skills AGENTS.md scripts
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 305s, so the command didn't run

### Call 3

Command:
    uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
Exit: 0
Output:
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed, 250 deselected in 75.03s (0:01:15)
    All checks passed!
    2 files already formatted
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/562-comment-hides-no-command/
    [This command modified 1 file you've previously read: .sdlc/work/562-comment-hides-no-command/runs/machine-waits.jsonl. Call Read before editing.]

### Call 4

Command:
    git grep -n -i "read-only list\|read-only program\|lone \`&\`" -- docs README.md plugins skills AGENTS.md scripts
Exit: 0
Output:
    plugins/factory/prompts/land-checks.md:10:The person approved this change's acceptance checks word for word when they said yes to its landing, and its `checks.md` has changed since. A train runs a change's acceptance checks unattended only
    plugins/factory/scripts/factory.py:2255:        "checks run before stage: test when every command is on the read-only list, "
    plugins/factory/scripts/factory.py:10080:        # since the yes, every changed command on the read-only list, and no current judgement.
    plugins/factory/scripts/factory.py:11241:    changed ones both the read-only list and the approver cleared; and autopilot before its
    plugins/factory/scripts/landing.py:2116:    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    plugins/factory/scripts/landing.py:2169:    """Why the shell command `text`, a changed acceptance check, isn't on the read-only list
    plugins/factory/scripts/landing.py:2198:            return f"`{program}` isn't a read-only program the list names"
    plugins/factory/scripts/train.py:1536:# its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    plugins/factory/skills/autopilot/SKILL.md:40:to Tier 2, never runs the skills' cases or an acceptance check the read-only list refuses, and it
    plugins/factory/skills/build/SKILL.md:340:> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    plugins/factory/skills/build/SKILL.md:638:     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`, with `timed_out`
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:233:when every added or edited command passes the script's read-only list and the approver judges it
    plugins/factory/skills/land/SKILL.md:338:  read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
    plugins/factory/skills/land/resume.md:13:the yes, and the read-only list or the approver didn't clear it: the reason says which), a
    scripts/metrics.py:79:`toolUseResult.backgroundTaskId`, or a lone `&` anywhere outside quotes and heredoc bodies; before
    scripts/metrics.py:917:    the background (a lone `&`), and whether it ran tests (the host's check, the hand gate, the
    scripts/metrics.py:961:    # A lone `&` anywhere: never `&&`, `>&`, `<&`, `&>`, `|&` or an escaped `\&`.
    scripts/sdlc.py:3889:    a host command is the host's own read-only listing, run like `close_list`."""
    skills/close/SKILL.md:78:with `-` as `_`. It is the repo's read-only listing of what a change's worktree left outside git.

