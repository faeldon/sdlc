# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc98f45d-8976-418b-b802-6f8235e204b2
Task: rework

### Call 1

Command:
    cat .sdlc/work/529-check-timeout-says-so/reviews/round-1/verified.md; git status --short | head -40; grep -n '"build/land-accept.md" in out\["problems"\]\[0\]' tests/test_land.py; grep -n "timed out and at what limit\|Timed out: <name>" plugins/factory/skills/build/SKILL.md plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M templates/checks.md
     M tests/in_process.py
     M tests/test_acceptance.py
     M tests/test_autopilot.py
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/529-check-timeout-says-so/
    4554:    assert out["next"] == "stop" and "build/land-accept.md" in out["problems"][0], out
    plugins/factory/skills/build/SKILL.md:695:checks as `precheck` left them (passed, failed, timed out and at what limit, or held and why, or
    plugins/factory/README.md:1137:                                with Timed out: <name> (<n>s) under a FAIL that only timeouts made;
    docs/REFERENCE.md:1409:factory's record, `build/land-accept.md`, then says `Verdict: FAIL` with a `Timed out: <name>

### Call 2

Command:
    n=$(grep -n '"build/land-accept.md" in out\["problems"\]\[0\]' tests/test_land.py | cut -d: -f1); sed -n "$((n-6)),$((n+2))p" tests/test_land.py; sed -n 3703,3713p plugins/factory/scripts/landing.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "review", out

        (tree / "broken.txt").write_text("", encoding="utf-8")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop" and "build/land-accept.md" in out["problems"][0], out


        where = factory.accept_path(folder).relative_to(folder).as_posix()
        if timed_out:
            problems.append(
                f"its acceptance checks ran out of time on the change as rebased: {timed_out}, in "
                f"{where}: run them again, or raise the limit ([checks] timeout on the base branch, or "
                "the check's own Timeout: line)"
            )
        elif accept == "FAIL":
            problems.append(
                f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"
            )

### Call 3

Command:
    python3 - <<'EOF'
    def sub(p,*pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(p,a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    sub('.sdlc/work/529-check-timeout-says-so/checks.md',
    ("""grep -q 'timeout_set' docs/REFERENCE.md && ! grep -q 'within 300 seconds' docs/REFERENCE.md && grep -q 'Timeout: 600' docs/REFERENCE.md && grep -q 'Timeout: 600' templates/checks.md && grep -q 'Timeout: 600' plugins/factory/agents/builder.md
    ""","""grep -q 'timeout_set' docs/REFERENCE.md && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'within 300 seconds' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Timeout: 600' && tr -s '[:space:]>' ' ' < templates/checks.md | grep -qF 'Timeout: 600' && tr -s '[:space:]>' ' ' < plugins/factory/agents/builder.md | grep -qF 'Timeout: 600'
    """),
    ("""grep -q 'timed out and at what limit' plugins/factory/skills/build/SKILL.md && grep -q 'Timed out: <name>' plugins/factory/README.md
    ""","""tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'timed out and at what limit' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Timed out: <name>'
    """))
    sub('tests/test_land.py',('''    assert out["next"] == "stop" and "build/land-accept.md" in out["problems"][0], out
    ''','''    assert out["next"] == "stop", out
        # 529 R11: a real failure keeps its sentence word for word, beside a timeout's own.
        assert out["problems"] == [
            "its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it "
            "by hand"
        ], out
    '''))
    EOF
    # rewrap proof, on copies outside the tree
    d=$(mktemp -d); for f in plugins/factory/skills/build/SKILL.md plugins/factory/README.md docs/REFERENCE.md templates/checks.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/skills/land/resume.md; do mkdir -p $d/$(dirname $f); cp $f $d/$f; done
    python3 - "$d" .sdlc/work/529-check-timeout-says-so/checks.md <<'EOF'
    import sys,re,subprocess,pathlib
    d=pathlib.Path(sys.argv[1]); blocks=re.findall(r"```sh\n(.*?)\n```",open(sys.argv[2]).read(),re.S)
    run=lambda:[subprocess.run(["sh","-c",b],cwd=d).returncode for b in blocks]
    def rep(f,a,b):
        p=d/f; s=p.read_text(); assert a in s,(f,a); p.write_text(s.replace(a,b))
    print("as is",run())
    rep('plugins/factory/skills/build/SKILL.md','timed out and at what limit','timed out and\nat what limit')
    rep('plugins/factory/README.md','Timed out: <name>','Timed out:\n      <name>')
    rep('templates/checks.md','Timeout: 600','Timeout:\n> 600')
    rep('docs/REFERENCE.md','Timeout: 600','Timeout:\n600')
    print("rewrapped",run())
    rep('plugins/factory/README.md','Timed out:\n      <name>','gone')
    rep('templates/checks.md','Timeout:\n> 600','gone')
    print("removed",run())
    EOF
    grep -n 'ship it by hand"$' plugins/factory/scripts/landing.py
Exit: 0
Output:
    as is [0, 0]
    rewrapped [0, 0]
    removed [1, 1]
    85:    "the landing, or ship it by hand"
    1602:            "its steps indented under it: ship it by hand"
    1611:                f"recover: {', '.join(missing)}: ship it by hand"
    1615:                f"decision.md proposes no How to recover for {', '.join(missing)}: ship it by hand"
    3696:            f"build/land-{n}.gate.md: ship it by hand"
    3712:            f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py -k "runs_its_checks_again_before_its_review" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200
Exit: 0
Output:
                "its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it "
    E       AssertionError: {'change': '001-checked', 'round': 1, 'reviews': {}, 'missing': ['behaviour'], ...}
    E       assert ['its accepta...nd-accept.md'] == ['its accepta...p it by hand']
    E
    E         At index 0 diff: 'its acceptance checks failed on the change as rebased, in build/land-accept.md' != 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review
    1 failed, 326 deselected in 44.56s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 42.32s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 529
Exit: 0
Output:
        },
        {
          "name": "The skills name a timeout",
          "command": "grep -q 'timed_out' skills/ship/SKILL.md && grep -q 'timeout_set' skills/ship/SKILL.md && grep -q 'timed_out' plugins/factory/skills/land/resume.md && grep -q 'timed_out' plugins/factory/skills/build/SKILL.md && tr -s '[:s
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2e006de77b5790d2fb83cb1d97549b7e37edd7b8",
      "problems": [],
      "warnings": []
    }

### Call 7

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 8

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    461 files already formatted

### Call 9

Command:
    git status --short; git diff plugins/factory/scripts/landing.py | grep -n "ship it by hand"; grep -n "land.py\|rewrap\|word for word" .sdlc/work/529-check-timeout-says-so/plan.md; git log --oneline -1
Exit: 0
Output:
     M plugins/factory/skills/land/resume.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M templates/checks.md
     M tests/in_process.py
     M tests/test_acceptance.py
     M tests/test_autopilot.py
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/529-check-timeout-says-so/
    169:-            f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
    170:+            f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"
    36:`tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`, `tests/test_skills.py`
    63:- R8, R10, R14, R16: `test_land.py`; `accept` and `precheck` for real, the whole record's text,
    2e006de7 File 2026-12-22-18

