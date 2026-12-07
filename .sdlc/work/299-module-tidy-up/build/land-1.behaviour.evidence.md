# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9a94cc1f-e304-4117-b7b3-bee0fe0e07f0
Task: land-review

### Call 1

Command:
    ls .sdlc/work/299-module-tidy-up .sdlc/work/299-module-tidy-up/build .sdlc/work/299-module-tidy-up/reviews/* ; git log --oneline b4f8c091dac63718eb60002e6f07ff519a9c6ad2..HEAD; git diff --stat b4f8c091dac63718eb60002e6f07ff519a9c6ad2...HEAD; git status --short
Exit: 0
Output:
     .../work/299-module-tidy-up/runs/land-times.jsonl  |    1 +
     .sdlc/work/299-module-tidy-up/runs/mend-causes     |    1 +
     .sdlc/work/299-module-tidy-up/runs/mended          |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../299-module-tidy-up/runs/reviewer-code.sessions |    1 +
     .../299-module-tidy-up/runs/reviewer-docs.sessions |    1 +
     .sdlc/work/299-module-tidy-up/runs/step.md         |    6 +
     AGENTS.md                                          |    4 +-
     plugins/factory/scripts/parking.py                 |    5 +-
     scripts/factory_records.py                         |   23 +-
     scripts/sdlc.py                                    |   13 +-
     tests/test_function_heat.py                        |   11 +-
     tests/test_modules.py                              |   18 +-
     tests/test_windows.py                              |   15 +-
     37 files changed, 2171 insertions(+), 27 deletions(-)
     M .sdlc/work/299-module-tidy-up/build/land-accept.md
     M .sdlc/work/299-module-tidy-up/runs/land-step.md
     M .sdlc/work/299-module-tidy-up/runs/land-times.jsonl
     M .sdlc/work/299-module-tidy-up/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/299-module-tidy-up/build/land-1.gate.md

### Call 2

Command:
    git diff b4f8c091dac63718eb60002e6f07ff519a9c6ad2...HEAD -- . ':(exclude).sdlc/work'
Exit: 0
Output:
         REPO / ".sdlc" / "function-heat.py",
         REPO / ".sdlc" / "comment-health.py",
    @@ -333,9 +337,14 @@ def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
         ]


    -def test_every_factory_module_is_a_windows_script() -> None:
    -    """293 R13: the park's module is held to the Windows rules with the rest of the factory."""
    -    assert REPO / "plugins" / "factory" / "scripts" / "parking.py" in SCRIPTS
    +def test_every_script_is_a_windows_script() -> None:
    +    """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
    +    rules, so a module split out later fails here until it is listed."""
    +    found = {
    +        *(REPO / "scripts").rglob("*.py"),
    +        *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
    +    }
    +    assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))


     def test_no_script_imports_a_one_platform_module_at_the_top() -> None:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/299-module-tidy-up/.sdlc/work/299-module-tidy-up && cat intent.md checks.md decisions.md notes.md reviews/round-1/behaviour.md; head -40 build/land-1.gate.md; tail -30 build/land-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/299-module-tidy-up/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/299-module-tidy-up && S=$(mktemp -d) && echo "$S" && grep -n "def park\b\|def park(" -A25 scripts/factory_records.py; grep -n '"new"\|add_parser("new"' -A6 scripts/sdlc.py | head -30
Exit: 0
Output:
    138-    "close", "sync", "lookup", "config", "readiness", "drift", "record", "reset", "update",
    139-    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    140-)  # fmt: skip
    141-
    --
    2363:    "new",
    2364-    "scaffold the next change folder",
    2365-    arg("slug", help="kebab-case name, e.g. reopen-drafts"),
    2366-    arg(
    2367-        "--tier",
    2368-        type=int,
    2369-        choices=[1, 2],
    --
    10510:                            "class": "new",
    10511-                            "default": value,
    10512-                            "detail": f"new since {version}; docs/REFERENCE.md says what it does",
    10513-                        }
    10514-                    )
    10515-
    10516-    templates = root / HOST_DIR / "templates"

### Call 5

Command:
    cat > <tmp>/tmp.DwrEgLlbKq/e2e.py <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path

    root = Path(sys.argv[1])
    repo = Path(tempfile.mkdtemp(dir=Path(__file__).parent))


    def run(*cmd, cwd=repo):
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace")
        return r


    def sdlc(*args, cwd=repo):
        return run("uv", "run", "--quiet", "--script", str(root / "scripts/sdlc.py"), *args, cwd=cwd)


    run("git", "init", "-q", "-b", "main")
    (repo / "README.md").write_text("x\n", encoding="utf-8")
    run("git", "add", "-A")
    run("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
    r = sdlc("new", "reopen-drafts", "--tier", "1")
    print("new", r.returncode, r.stderr[:500])
    folder = next(repo.glob(".claude/worktrees/*/.sdlc/work/*-reopen-drafts"))
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs/parked.md").write_text(
        "PARKED: gate\nROUND: 1\nRESOURCE: db\x1b[2J\x07\nHOLDER: \x9b31mh\x7f\n"
        "SINCE: 2099-01-01T15:00:00Z\nRETRY: 2099-01-01T15:05:00Z\n"
        "DEADLINE: 2099-01-01T16:00:00Z\nATTEMPTS: 1\n",
        encoding="utf-8",
        newline="\n",
    )
    bad = ("\x1b", "\x07", "\x9b", "\x7f", "\\u001b", "\\u0007", "\\u009b", "\\u007f")
    for args in (("status",), ("status", "--json")):
        r = sdlc(*args)
        print(args, "exit", r.returncode, "control chars:", [repr(c) for c in bad if c in r.stdout])
        for line in r.stdout.splitlines():
            if "db[2J" in line or "31mh" in line:
                print("  ", repr(line))
    EOF
    python3 <tmp>/tmp.DwrEgLlbKq/e2e.py "$PWD"
Exit: 1
Output:
    new 0
    Traceback (most recent call last):
      File "<tmp>/tmp.DwrEgLlbKq/e2e.py", line 23, in <module>
        folder = next(repo.glob(".claude/worktrees/*/.sdlc/work/*-reopen-drafts"))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    StopIteration

### Call 6

Command:
    uv run --quiet --script .sdlc/function-heat.py > <tmp>/tmp.DwrEgLlbKq/heat.out
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_modules.py::test_both_park_readers_read_a_record_alike tests/test_windows.py::test_every_script_is_a_windows_script tests/test_function_heat.py::test_heat_reads_every_factory_module tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 0.64s

### Call 8

Command:
    find <tmp>/tmp.DwrEgLlbKq -name intent.md
Exit: 0
Output:
    <tmp>/tmp.DwrEgLlbKq/tmplzqzfkfv/.sdlc/work/001-reopen-drafts/intent.md

### Call 9

Command:
    sed -i '' 's|"\.claude/worktrees/\*/\.sdlc/work/\*-reopen-drafts"|".sdlc/work/*-reopen-drafts"|' <tmp>/tmp.DwrEgLlbKq/e2e.py && python3 <tmp>/tmp.DwrEgLlbKq/e2e.py "$PWD"
Exit: 0
Output:
    new 0
    ('status',) exit 0 control chars: []
    ('status', '--json') exit 0 control chars: []

### Call 10

Command:
    python3 -c "
    import collections, json, sys
    text = open(sys.argv[1], encoding='utf-8').read()
    print(len(text), 'characters')
    print(collections.Counter(json.loads(l)['name'].split('::')[0] for l in text.splitlines()))
    " <tmp>/tmp.DwrEgLlbKq/heat.out
Exit: 0
Output:
    16656 characters
    Counter({'scripts/sdlc.py': 24, 'scripts/closing.py': 24, 'plugins/factory/scripts/factory.py': 24, 'plugins/factory/scripts/landing.py': 24, 'plugins/factory/scripts/evidence.py': 24, 'plugins/factory/scripts/parking.py': 24, 'plugins/fact

### Call 11

Command:
    grep -n 'parked on\|\["park"\]\|\.park(' scripts/sdlc.py | head -20
Exit: 0
Output:
    5544:        f"parked on {park['resource']}, held by {park['holder']}; retry {park['retry']}, "
    12179:            factory_records.park(Path(root, rec["dir"]), deadline)

### Call 12

Command:
    sed -i '' 's|^(folder / "runs").mkdir(exist_ok=True)|intent = folder / "intent.md"\
    text = re.sub(r"(?m)^stage: .*$", "stage: build", intent.read_text(encoding="utf-8"))\
    intent.write_text(text, encoding="utf-8", newline="\\n")\
    (folder / "runs").mkdir(exist_ok=True)|; s|^import json, subprocess, sys, tempfile|import json, re, subprocess, sys, tempfile|' <tmp>/tmp.DwrEgLlbKq/e2e.py && python3 <tmp>/tmp.DwrEgLlbKq/e2e.py "$PWD"
Exit: 0
Output:
    new 0
    ('status',) exit 0 control chars: []
       '                              ⏸ parked on db[2J, held by 31mh;'
    ('status', '--json') exit 0 control chars: []

