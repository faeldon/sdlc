# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: af6f5c68-a2b5-4050-bf7e-3dec6d4a1011
Task: review

### Call 1

Command:
    ls .sdlc/work/336-round-selector-reach .sdlc/work/336-round-selector-reach/build .sdlc/work/336-round-selector-reach/reviews; git log --oneline -5; git status --short; git diff main --stat
Exit: 0
Output:
    plan.md
    runs
    spec.md

    .sdlc/work/336-round-selector-reach/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder
    df76acfd Close 334-pin-git-call-overrides
    db487956 A git call that drops the value it sets over `git_env()` fails a test
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/336-round-selector-reach/
     .sdlc/round-tests.py      | 144 +++++++++++++++++++++++++-------
     tests/test_round_tests.py | 207 +++++++++++++++++++++++++++++++++++++++++++++-
     2 files changed, 320 insertions(+), 31 deletions(-)

### Call 2

Command:
    git diff main -- .sdlc/round-tests.py
Exit: 0
Output:
             if loose:
                 stem = PurePosixPath(path)
                 picked |= {t for t, text in tests.items()
                            if stem.name in text or _names(text, stem.stem)}  # fmt: skip
    -    if scripts:
    -        helpers = runners(root)
    -        picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
    -    if names:
    -        everything = callers(root, names)
    -        run = {c for d, c in commands(root).items() if d in everything}
    -        quoted = {f'"{c}"' for c in run} | {f"'{c}'" for c in run}
    -        picked |= {
    -            t for t, text in tests.items()
    -            if set(WORD_RE.findall(text)) & names or code_names(text) & everything
    -            or any(q in text for q in quoted)
    -        }  # fmt: skip
    +    picked |= set(select_names(root, names, starters=starters))
         for path in (p for p, k in kinds.items() if k == "text"):
             pure = PurePosixPath(path)
             needles = [path, pure.name, *(part for part in pure.parent.parts if part != ".")]

### Call 3

Command:
    cat round-check.sh; sed -n 1,15p .sdlc/round-tests.py; sed -n 575,700p .sdlc/round-tests.py; cat .sdlc/work/336-round-selector-reach/notes.md
Exit: 0
Output:
    ## The corpus (R6)

    Every gate record in 321–335 holds one attempt; two have `Verdict: FAIL`, both land gates:
    322's `land-1` (`test_modules.py`, `test_windows.py`) and 324's `land-1` (`test_modules.py`). Three
    cases; 322's `_stayed` is gone and left out; 324's landed diff touched no script definition.
    Every failing file is in `ALWAYS`, so the corpus can't tell a narrow selector from a wide one yet.
    `KNOWN_MISSES` is empty.

    ## Follow-ups

    - [ ] The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call,
      ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must
      not go stale on the scratch repos that change between calls.

    - [ ] Rule (e) keeps every process-starting test on any change to a module loaded by path
      (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own
      rounds touch those most. The name graph does reach them from `factory.py`'s `main()`.
    - [ ] No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a
      fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates.

### Call 4

Command:
    git diff main -- tests/test_round_tests.py; cat .sdlc/work/336-round-selector-reach/build/round-1.md; grep -c . .sdlc/work/336-round-selector-reach/build/round-1.files; git merge-base HEAD main
Exit: 0
Output:
    ## Plan and notes
    - **`plan.md`:** records that `reach()` returns only the bounded set, rule (e) follows D1, and the R5 test leaves out its own file.
    - **`notes.md`:** the after table replaces round 1's, which is kept below it. One follow-up is added: each R5 and R6 case runs the selector over the whole checkout. That took 3–12 seconds a call on this loaded machine, against about 3 earli
    - The spec's boundary check passes: no change to `round-check.sh`, `plugins/factory`, `scripts/`, `.sdlc/config.toml` or `.sdlc/SDLC.md`.

    - DECISION: [default] The R5 test leaves `tests/test_round_tests.py` itself out of each count, since it names all six definitions as its data. Going ahead with that unless told otherwise.
      - OPTION: leave the file itself out — D1's caps stay exactly as set; the bound measures the selector against the rest of the suite
      - OPTION: count it and raise four caps by one (cmd_ready 25, render_issue 9, folder_ignores 62, _resolve_trunk 39) — counts every pick; loosens D1's numbers
      - WHY: the file picks itself only because R5's own data names each definition; D1's counts were measured before it did
    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
    $ uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
    $ uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
    $ python3 /tmp/count336.py
    $ git diff --quiet HEAD -- round-check.sh plugins/factory scripts .sdlc/config.toml .sdlc/SDLC.md
    2
    6fb91754c2cff9861e3ebf73ec130dc7b2b69fb1

### Call 5

Command:
    uv run --group dev pytest -q tests/test_round_tests.py
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 97.72s (0:01:37)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 87%]
    ...............................                                          [100%]
    247 passed in 15.54s

### Call 7

Command:
    git diff --stat "$(git merge-base HEAD "$(git rev-parse --abbrev-ref origin/HEAD)")" -- round-check.sh plugins/factory scripts .sdlc/config.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    S=$(mktemp -d) && git clone -q . "$S/c" && cp .sdlc/round-tests.py "$S/c/.sdlc/round-tests.py" && cp tests/test_round_tests.py "$S/c/tests/test_round_tests.py" && git -C "$S/c" -c user.name=t -c user.email=t@example.com commit -qam wip && echo "$S"
Exit: 0
Output:
    <tmp>/tmp.Z4EIkLcf0q

### Call 9

Command:
    D=$(mktemp -d) && cat > "$D/drive.py" <<'EOF'
    import ast, os, subprocess, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, encoding="utf-8").stdout.strip()


    def run(label, rel):
        env = {**os.environ, "SDLC_CHANGED": rel, "SDLC_FORK": head}
        out = subprocess.run(["uv", "run", "--quiet", "--script", ".sdlc/round-tests.py"], cwd=root,
                             env=env, capture_output=True, encoding="utf-8")
        lines = out.stdout.split()
        print(label, "exit", out.returncode, "picked", len(lines), "(whole)" if lines == ["tests/"] else "", out.stderr.strip())
        subprocess.run(["git", "checkout", "-q", "--", "."], cwd=root, check=True)


    for rel, name in [
        ("plugins/factory/scripts/factory.py", "evidence_problems"),
        ("plugins/factory/scripts/factory.py", "queue_order"),
        ("plugins/factory/scripts/factory.py", "cmd_ready"),
        ("scripts/sdlc.py", "render_issue"),
        ("scripts/sdlc.py", "folder_ignores"),
        ("scripts/sdlc.py", "_resolve_trunk"),
    ]:
        found = [p for p in [rel, "plugins/factory/scripts/evidence.py", "plugins/factory/scripts/landing.py", "scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
                 if any(isinstance(n, ast.FunctionDef) and n.name == name for n in ast.parse((root / p).read_text()).body)]
        p = found[0]
        text = (root / p).read_text().split("\n")
        node = next(n for n in ast.parse("\n".join(text)).body if isinstance(n, ast.FunctionDef) and n.name == name)
        at = node.body[-1]
        text.insert(at.lineno - 1, " " * at.col_offset + "pass")
        (root / p).write_text("\n".join(text), newline="\n")
        run(f"{p}:{name}", p)
    run("unmapped pyproject.toml", "pyproject.toml")
    EOF
    python3 "$D/drive.py" <tmp>/tmp.Z4EIkLcf0q/c
Exit: 1
Output:
    plugins/factory/scripts/evidence.py:evidence_problems exit 0 picked 32
    plugins/factory/scripts/factory.py:queue_order exit 0 picked 13
    Traceback (most recent call last):
      File "<tmp>/tmp.ZhPBoRk3gB/drive.py", line 27, in <module>
        p = found[0]
            ~~~~~^^^
    IndexError: list index out of range

### Call 10

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = next(Path("<tmp>").glob("tmp.ZhPBoRk3gB/drive.py"))
    s = p.read_text()
    a = s.index("    found = [p for p in")
    b = s.index("    p = found[0]")
    s = s[:a] + '''    found = [str(q.relative_to(root)) for d in ("scripts", "plugins/factory/scripts") for q in sorted((root / d).rglob("*.py"))
                 if any(isinstance(n, ast.FunctionDef) and n.name == name for n in ast.parse(q.read_text()).body)]
    ''' + s[b:]
    p.write_text(s, newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    python3 <tmp>/tmp.ZhPBoRk3gB/drive.py <tmp>/tmp.Z4EIkLcf0q/c
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:evidence_problems exit 0 picked 32
    scripts/factory_records.py:queue_order exit 0 picked 25
    plugins/factory/scripts/parking.py:cmd_ready exit 0 picked 25
    scripts/sdlc.py:render_issue exit 0 picked 9
    scripts/sdlc.py:folder_ignores exit 0 picked 62
    scripts/sdlc.py:_resolve_trunk exit 0 picked 39
    unmapped pyproject.toml exit 0 picked 1 (whole)

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("<tmp>/tmp.ZhPBoRk3gB/drive.py")
    s = p.read_text()
    a = s.index("    p = found[0]")
    b = s.index('run("unmapped')
    body = s[a:b].replace("    p = found[0]\n", "")
    s = s[:a] + "    for p in found:\n" + "".join("    " + l + "\n" for l in body.rstrip("\n").split("\n")) + s[b:]
    p.write_text(s, newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    python3 <tmp>/tmp.ZhPBoRk3gB/drive.py <tmp>/tmp.Z4EIkLcf0q/c
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:evidence_problems exit 0 picked 32
    scripts/factory_records.py:queue_order exit 0 picked 25
    plugins/factory/scripts/factory.py:queue_order exit 0 picked 13
    plugins/factory/scripts/parking.py:cmd_ready exit 0 picked 25
    scripts/sdlc.py:render_issue exit 0 picked 9
    scripts/sdlc.py:folder_ignores exit 0 picked 62
    scripts/sdlc.py:_resolve_trunk exit 0 picked 39
    unmapped pyproject.toml exit 0 picked 1 (whole)

### Call 14

Command:
    rm -rf <tmp>/tmp.Z4EIkLcf0q <tmp>/tmp.ZhPBoRk3gB; git status --short
Exit: 0
Output:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/336-round-selector-reach/

