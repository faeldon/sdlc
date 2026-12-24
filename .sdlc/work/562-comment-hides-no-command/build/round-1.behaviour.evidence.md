# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 48c51d0c-7f5b-49ac-a2ed-40dfd70bb166
Task: review

### Call 1

Command:
    cd .sdlc/work/562-comment-hides-no-command; ls -R; cat intent.md spec.md checks.md decisions.md 2>/dev/null; cat build/round-1.gate.md | head -60; echo "CPUS=$SDLC_CPUS"; cd ../../..; git log --oneline -5; git diff main...HEAD --stat
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 300.6s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/562-comment-hides-no-command; ls -R .sdlc/work/562-comment-hides-no-command; git log --oneline -5; git diff main...HEAD --stat; echo "CPUS=$SDLC_CPUS"
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 304.6s, so the command didn't run

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/562-comment-hides-no-command; ls -R .sdlc/work/562-comment-hides-no-command; git diff main...HEAD -- plugins tests; grep -n "_simple_commands\|def read_only_command" plugins/factory/scripts/landing.py
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 305s, so the command didn't run

### Call 4

Command:
    uv run --group dev python -c 'import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");f=u.module_from_spec(s);s.loader.exec_module(f)
    for t in ["true # it'\''s\nrm -rf x\n# '\''", "grep -q keep README.md # the keep line", "echo a#b"]:
        print(repr(t), "->", repr(f.landing.read_only_command(t)))'
Exit: 75
Output:
    562-comment-hides-no-command: memory held outside the factory stayed short for 304.9s, so the command didn't run

## Run 2

Session: d50c349e-88d4-4a59-8f2c-1701144dc6a5
Task: review

### Call 1

Command:
    cd .sdlc/work/562-comment-hides-no-command && ls . build; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; tail -20 build/round-1.gate.md; git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat | tail -20
Exit: 0
Output:
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/562-comment-hides-no-command/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
     plugins/factory/scripts/landing.py | 20 ++++++++++++++-----
     tests/test_train.py                | 41 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 56 insertions(+), 5 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/562-comment-hides-no-command && git diff main -- plugins/factory/scripts/landing.py; cat > /tmp/p562.py <<'E'
    import importlib.util,sys
    sys.path.insert(0,"plugins/factory/scripts")
    import importlib
    E
    grep -n "def _load\|landing" tests/test_train.py | head -8
Exit: 0
Output:
             try:
                 words = shlex.split(part, posix=True)
             except ValueError as e:
    @@ -2216,7 +2226,7 @@ def read_only_command(text: str, checkout: Path) -> str | None:
                 for value in values:
                     if value and (why := _path_refusal(value, checkout)):
                         return why
    -    return None
    +    return text_why


     def checks_sha(folder: Path) -> str | None:
    1:"""139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
    3:resolved once by one landing agent; the changes closed in order, each by `sdlc.py close`'s
    4:fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing. And close
    39:def _load(name: str, path: Path):
    892:    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    897:    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    899:    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    915:    tip, a red tip bisected and the change at fault left out, conflicts resolved by one landing

### Call 3

Command:
    cat > /tmp/p562.py <<'E'
    import sys
    sys.path.insert(0,"plugins/factory/scripts"); sys.path.insert(0,"scripts")
    import importlib.util
    from pathlib import Path
    spec=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py")
    f=importlib.util.module_from_spec(spec); sys.modules["factory"]=f; spec.loader.exec_module(f)
    r=f.landing.read_only_command
    c=Path(".").resolve()
    for t in ["true # it's\nrm -rf x\n# '","true # \"x\nrm -rf x\n# \"","true && # it's\nrm -rf x\n# '","grep -q keep README.md # the keep line","echo a#b","echo 'a #b'","true\nrm -rf x # it's","true # it's\ngrep -q a README.md # '"]:
        print(repr(t), '->', r(t,c))
    E
    uv run --quiet --group dev python /tmp/p562.py 2>&1 | tail -15; uv run --group dev pytest tests/test_train.py -q -k read_only 2>&1 | tail -4
Exit: 0
Output:
    "true # it's\nrm -rf x\n# '" -> `rm` isn't a read-only program the list names
    'true # "x\nrm -rf x\n# "' -> `rm` isn't a read-only program the list names
    "true && # it's\nrm -rf x\n# '" -> an empty command between separators
    'grep -q keep README.md # the keep line' -> None
    'echo a#b' -> `echo` isn't a read-only program the list names
    "echo 'a #b'" -> `echo` isn't a read-only program the list names
    "true\nrm -rf x # it's" -> `rm` isn't a read-only program the list names
    "true # it's\ngrep -q a README.md # '" -> None
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed, 257 deselected in 7.03s

### Call 4

Command:
    git diff main -- tests/test_train.py | grep '^+' | head -50
Exit: 0
Output:
    +@pytest.mark.parametrize(
    +    "command, parts",
    +    [
    +        ("true # it's; rm\ncat x", ["true ", "cat x"]),
    +        ("true #", ["true "]),
    +        ("true|#a\ncat x", ["true", "", "cat x"]),
    +        ("grep a#b x; true", ["grep a#b x", " true"]),
    +        ("grep ''# x; true", ["grep ''# x", " true"]),
    +        ("grep ' # ' x; true", ["grep ' # ' x", " true"]),
    +        ('grep " # " x; true', ['grep " # " x', " true"]),
    +        # The shell's blanks are a space and a tab alone: after any other, `#` is in a word.
    +        ("grep \v# x; true", ["grep \v# x", " true"]),
    +    ],
    +)
    +def test_simple_commands_reads_a_comment_as_the_shell_does(command, parts) -> None:
    +    """562: an unquoted `#` that starts a word runs to the end of its line, which still splits;
    +    one inside a word or quotes is a character."""
    +    assert factory.landing._simple_commands(command) == (parts, None), command
    +
    +

