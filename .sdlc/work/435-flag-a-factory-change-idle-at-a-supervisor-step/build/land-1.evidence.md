# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 13f33210-79a3-4c5b-b542-9b76243b63a9
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/skills/land/SKILL.md scripts/sdlc.py tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md
    scripts/sdlc.py
    tests/test_modules.py
    tests/test_skills.py
    plugins/factory/skills/land/SKILL.md:14:<<<<<<< HEAD
    plugins/factory/skills/land/SKILL.md:16:=======
    plugins/factory/skills/land/SKILL.md:18:>>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
    scripts/sdlc.py:13090:<<<<<<< HEAD
    scripts/sdlc.py:13096:=======
    scripts/sdlc.py:13111:>>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
    scripts/sdlc.py:13140:<<<<<<< HEAD
    scripts/sdlc.py:13148:=======
    scripts/sdlc.py:13155:>>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
    tests/test_modules.py:1456:<<<<<<< HEAD
    tests/test_modules.py:1458:=======
    tests/test_modules.py:1460:>>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
    tests/test_skills.py:1967:<<<<<<< HEAD
    tests/test_skills.py:1969:=======
    tests/test_skills.py:1973:>>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)

### Call 2

Command:
    sed -n 10,20p plugins/factory/skills/land/SKILL.md; sed -n 13085,13160p scripts/sdlc.py; sed -n 1452,1462p tests/test_modules.py; sed -n 1963,1975p tests/test_skills.py
Exit: 0
Output:
    <<<<<<< HEAD
        "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
    =======
        "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "owed.md", "sdlc-factory-busy",
    >>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
    )  # fmt: skip

        docs say how the loop works."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
    <<<<<<< HEAD
            f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train", "instruct")
    =======
            # 435 R13: and `sweep`, read after a context summary.
            f"{prefix}{cmd} *)"
            for cmd in ("config", "sdlc-path", "land-check", "train", "sweep")
    >>>>>>> e0be4418 (Flag a factory change left idle at a supervisor step)
        )
        step3 = land.content.split("## Step 3")[1].split("## Step 4")[0]

### Call 3

Command:
    python3 - <<'E'
    import re
    def sub(p, f):
        s=open(p).read(); s=f(s); open(p,'w',newline="\n").write(s)
    def land(s):
        s=s.replace("<<<<<<< HEAD\n","").replace("=======\n","")
        return re.sub(r">>>>>>> e0be4418.*\n","",s)
    sub("plugins/factory/skills/land/SKILL.md",land)
    def sd(s):
        s=s.replace("<<<<<<< HEAD\ndef _alive","def _alive",1)
        s=s.replace("    ]\n=======\ndef _stalled","    ]\n\n\ndef _stalled",1)
        s=re.sub(r">>>>>>> e0be4418.*\n","",s,count=1)
        a=s.index("<<<<<<< HEAD\n        # And the person's")
        b=s.index(">>>>>>> e0be4418",a); e=s.index("\n",b)+1
        new='''        # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a)}))  # fmt: skip
    '''
        return s[:a]+new+s[e:]
    sub("scripts/sdlc.py",sd)
    sub("tests/test_modules.py",lambda s:re.sub(r"<<<<<<< HEAD\n.*?>>>>>>> e0be4418.*\n",'    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",\n    "owed.md", "sdlc-factory-busy",\n',s,flags=re.S))
    sub("tests/test_skills.py",lambda s:re.sub(r"<<<<<<< HEAD\n.*?>>>>>>> e0be4418.*\n",'''        # 435 R13: and `sweep`, read after a context summary.
            f"{prefix}{cmd} *)"
            for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")
    ''',s,flags=re.S))
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/skills/land/SKILL.md scripts/sdlc.py tests/test_modules.py tests/test_skills.py; sed -n 13086,13100p scripts/sdlc.py
Exit: 0
Output:
        if tildes and tildes[-1] == "needs-you":
            print(STATUS_TILDE)


    def _alive(a: dict, ready: list[dict]) -> list[str]:
        """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
        return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in ready if r["kind"] != "dropped"
        ]


    def _stalled_changes(root: Path, home: Path, a: dict) -> list[dict]:
        """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
        as the text `status` reads it: no other field of its reading."""
        stall = _stall_reading(home)

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_skills.py 2>&1 | tail -15
Exit: 0
Output:
        source_stat, co = _rewrite_test(fn, self.config)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    .venv/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:348: in _rewrite_test
        tree = ast.parse(source, filename=strfn)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/ast.py:52: in parse
        return compile(source, filename, mode, flags,
    E     File "<path-to-clone>/.claude/worktrees/435-flag-a-factory-change-idle-at-a-supervisor-step/tests/test_skills.py", line 1966
    E       assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
    E                                                                       ^
    E   SyntaxError: '(' was never closed
    =========================== short test summary info ============================
    ERROR tests/test_modules.py - .venv/lib/python3.12/site-packages/_pytest/pyth...
    ERROR tests/test_skills.py - .venv/lib/python3.12/site-packages/_pytest/pytho...
    2 errors in 0.47s

### Call 5

Command:
    sed -n 1964,1972p tests/test_skills.py; sed -n 1450,1462p tests/test_modules.py
Exit: 0
Output:
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
            # 435 R13: and `sweep`, read after a context summary.
            f"{prefix}{cmd} *)"
            for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")

    # R5: the factory's records by name. Kept here, so the module can't loosen it.
    RECORD_FILES = (
        "decision.md", "decisions.md", "stopped.md", "step.md", "verified.md", "costs.jsonl",
        "land-times.jsonl", "gate.md", "round-", ".sessions", "ejections.jsonl", "land-train.md",
        "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
        "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
        "owed.md", "sdlc-factory-busy",

### Call 6

Command:
    python3 - <<'E'
    p="tests/test_skills.py"; s=open(p).read()
    s=s.replace('"instruct", "sweep")\n\n','"instruct", "sweep")\n    )\n',1); open(p,"w",newline="\n").write(s)
    p="tests/test_modules.py"; s=open(p).read()
    s=s.replace('"owed.md", "sdlc-factory-busy",\n','"owed.md", "sdlc-factory-busy",\n)  # fmt: skip\n',1); open(p,"w",newline="\n").write(s)
    E
    git diff HEAD -- tests/test_modules.py tests/test_skills.py | head -50
Exit: 0
Output:
    -        and any(
    -            isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
    -            for arg in node.args
    -            for c in ast.walk(arg)
    -        )
    -    ]
    -
    -
    -def _docstrings(tree: ast.AST) -> set[int]:
    -    """The ids of every docstring's node: a module's, a class's or a function's first string."""
    -    found = set()
    -    for node in ast.walk(tree):
    -        body = getattr(node, "body", None)
    -        if not isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
    -            continue
    -        first = body[0] if body else None
    -        if (
    -            isinstance(first, ast.Expr)
    -            and isinstance(first.value, ast.Constant)
    -            and isinstance(first.value.value, str)

### Call 7

Command:
    python3 - <<'E'
    import subprocess
    def show(st,p): return subprocess.run(["git","show",f":{st}:{p}"],capture_output=True,text=True).stdout
    # test_modules: tail after conflict block in stage 2 (HEAD)
    p="tests/test_modules.py"; o=show(2,p); t=show(3,p)
    tail=o[o.index(")  # fmt: skip\n",o.index('"sdlc-factory-supervisor",'))+len(")  # fmt: skip\n"):]
    tt=t[t.index(")  # fmt: skip\n",t.index('"owed.md"'))+len(")  # fmt: skip\n"):]
    print(tail==tt)
    s=open(p).read(); s+=tail; open(p,"w",newline="\n").write(s)
    p="tests/test_skills.py"; o=show(2,p); t=show(3,p)
    k='f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train", "instruct")\n'
    i=o.index(k)+len(k); tail=o[i:]
    k2='for cmd in ("config", "sdlc-path", "land-check", "train", "sweep")\n'
    tt=t[t.index(k2)+len(k2):]
    print(tail==tt, tail[:60])
    s=open(p).read(); s=s.rstrip("\n")+"\n"; s=s.replace('"instruct", "sweep")\n    )\n','"instruct", "sweep")\n',1)
    s+=tail; open(p,"w",newline="\n").write(s)
    E
    git diff HEAD --stat -- tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
    False
    True     )
        step3 = land.content.split("## Step 3")[1].split("
     tests/test_modules.py | 4 ++++
     tests/test_skills.py  | 4 +++-
     2 files changed, 7 insertions(+), 1 deletion(-)

### Call 8

Command:
    git diff e0be4418~1 e0be4418 --stat -- tests/test_modules.py; git show e0be4418 -- tests/test_modules.py | grep -c '^@@'; git diff HEAD -- tests/test_skills.py
Exit: 0
Output:
     tests/test_modules.py | 35 ++++++++++++++++++++++++++++++++++-
     1 file changed, 34 insertions(+), 1 deletion(-)
    3
    diff --git a/tests/test_skills.py b/tests/test_skills.py
    index 0e6962d0..f355916d 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -1964,7 +1964,9 @@ def test_land_runs_the_train_unattended() -> None:
         land = frontmatter.load(BY_ID["sdlc-factory:land"])
         prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
         assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
    -        f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train", "instruct")
    +        # 435 R13: and `sweep`, read after a context summary.
    +        f"{prefix}{cmd} *)"
    +        for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")
         )
         step3 = land.content.split("## Step 3")[1].split("## Step 4")[0]
         flat = " ".join(step3.split())

### Call 9

Command:
    python3 - <<'E'
    import subprocess
    def show(st,p): return subprocess.run(["git","show",f":{st}:{p}"],capture_output=True,text=True).stdout
    p="tests/test_modules.py"; o=show(2,p); t=show(3,p)
    m=")  # fmt: skip\n"
    oh=o[o.index(m,o.index('"sdlc-factory-supervisor",'))+len(m):]
    th=t[t.index(m,t.index('"owed.md"'))+len(m):]
    s=open(p).read(); assert s.endswith(oh); s=s[:-len(oh)]+th; open(p,"w",newline="\n").write(s)
    E
    grep -n '^<<<<<<<\|^>>>>>>>' tests/*.py scripts/sdlc.py plugins/factory/skills/land/SKILL.md; git diff HEAD --stat -- tests/test_modules.py
Exit: 0
Output:
     tests/test_modules.py | 69 +++++++++++++++++++++++++--------------------------
     1 file changed, 34 insertions(+), 35 deletions(-)

### Call 10

Command:
    git diff HEAD -- tests/test_modules.py | sed -n 20,120p
Exit: 0
Output:
    +    assert stall <= shared, f"no longer pinned: {sorted(stall - shared)}"
    +    at = "2026-12-18T02:00:00Z"
    +    texts = [
    +        factory.owed_text({"next": n, "round": r, "way": w}, o, "agent build", at)
    +        for n, r, w, o in (("gate", 1, None, "supervisor"), ("stop", 2, "mend", "supervisor"),
    +                           ("stop", None, "rerun", "person"), ("parked", 3, None, "wait"))
    +    ]  # fmt: skip
    +    texts += [
    +        "",
    +        "NEXT: gate\n",
    +        "OWED: person\nAT: x\n",
    +        f"NEXT: decide\nOWED: person\nAT: {at}\n",
    +    ]
    +    for text in texts:
    +        assert records.read_owed(text) == factory.read_owed(text), text
    +
    +
     def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
         """359 R4, R5, R9, R11: the names of what the machine's pool publishes (the holds, the memory
         reading, a change's wait rows, why a ticket waits) are among those

### Call 11

Command:
    python3 - <<'E'
    import subprocess
    def show(st,p): return subprocess.run(["git","show",f":{st}:{p}"],capture_output=True,text=True).stdout
    p="tests/test_modules.py"; o=show(2,p); t=show(3,p)
    m=")  # fmt: skip\n"
    oh=o[o.index(m,o.index('"sdlc-factory-supervisor",'))+len(m):]
    th=t[t.index(m,t.index('"owed.md"'))+len(m):]
    a=th.index("def test_the_stall_records_names_stay_pinned"); b=th.index("def test_the_machine_records_names_stay_pinned")
    block=th[a:b]
    s=open(p).read(); i=s.index(th); s=s[:i]+oh; 
    k="def test_the_machine_records_names_stay_pinned"
    assert k in s
    s=s.replace(k,block+k,1)
    open(p,"w",newline="\n").write(s)
    E
    git diff HEAD --stat -- tests/test_modules.py; git show e0be4418 --stat | grep test_modules
Exit: 0
Output:
     tests/test_modules.py | 34 ++++++++++++++++++++++++++++++++++
     1 file changed, 34 insertions(+)
     tests/test_modules.py                              |   35 +-

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_skills.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ....................................................                     [100%]
    700 passed in 12.72s

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_sdlc.py -k "status or stall or instruction" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 1.27s

