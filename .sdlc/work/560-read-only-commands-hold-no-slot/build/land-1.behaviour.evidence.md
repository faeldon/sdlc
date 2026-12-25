# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 589bc30d-78a9-4b12-b11f-d764a85e665f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/560-read-only-commands-hold-no-slot .sdlc/work/560-read-only-commands-hold-no-slot/build; cat .sdlc/work/560-read-only-commands-hold-no-slot/intent.md; cat .sdlc/work/560-read-only-commands-hold-no-slot/checks.md; git diff 7e002e6d0ef24446cf0b5aebe333e9e2889c50ae...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../runs/spec-draft.md                             |  199 +++
     .../runs/spec-questions.md                         |   27 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../560-read-only-commands-hold-no-slot/spec.md    |  199 +++
     docs/FEATURES.md                                   |    2 +-
     docs/REFERENCE.md                                  |   18 +-
     plugins/factory/MACHINE.md                         |    9 +-
     plugins/factory/README.md                          |   22 +-
     plugins/factory/scripts/factory.py                 |  142 +-
     plugins/factory/scripts/machine_pool.py            |    7 +-
     scripts/run_records.py                             |   11 +-
     tests/test_machine.py                              |  317 ++++-
     tests/test_modules.py                              |    5 +
     tests/test_train.py                                |    2 +
     46 files changed, 3292 insertions(+), 62 deletions(-)

### Call 2

Command:
    sed -n 1,80p .sdlc/work/560-read-only-commands-hold-no-slot/spec.md; git diff 7e002e6d...HEAD -- plugins/factory/scripts/ scripts/ ; head -30 .sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.gate.md; grep -c slot-free plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md docs/FEATURES.md
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 54%]
        ........................................................................ [ 55%]
        ........................................................................ [ 56%]
        ........................................................................ [ 57%]
        ........................................................................ [ 57%]
        .........................s.............................................. [ 58%]
        ........................................................................ [ 59%]
        ........................................................................ [ 60%]
        .......................................................................s [ 61%]
        ............................s...................s.......s........s...... [ 61%]
        .s........s............................s...................s............ [ 62%]
        ................s....................................................... [ 63%]
    plugins/factory/README.md:5
    plugins/factory/MACHINE.md:2
    docs/REFERENCE.md:4
    docs/FEATURES.md:1

### Call 3

Command:
    grep -n "^## Attempt\|^Verdict" .sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.gate.md; timeout 400 uv run --group dev pytest -q -n 2 tests/test_machine.py -k "slot_free or unheld or command_run or command_audit" 2>&1 | tail -8
    cat > /tmp/sf.py <<'E'
    import importlib.util,sys
    from pathlib import Path
    s=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);sys.modules["factory"]=m;s.loader.exec_module(m)
    root=Path.cwd()
    def mk(c): return f"source x 2>/dev/null; shopt -u extglob; eval {__import__('shlex').quote(c)} < /dev/null && pwd -P >| /tmp/cwdf"
    for c in ["grep -rn keep scripts","cat README.md | head -n 5","sed -n 1,40p README.md","ls src","cat README.md; pytest -q","sed -i 1p README.md","find . -name x","git status","git diff --stat","cat /etc/passwd","ls ..","grep -R a ."]:
        print(m.slot_free(mk(c),root,root),c)
    E
    uv run --quiet python /tmp/sf.py 2>&1 | tail -15
Exit: 0
Output:
    5:Verdict: FAIL
    100:## Attempt 2
    102:Verdict: PASS
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 58.95s
    True grep -rn keep scripts
    True cat README.md | head -n 5
    True sed -n 1,40p README.md
    True ls src
    False cat README.md; pytest -q
    False sed -i 1p README.md
    False find . -name x
    False git status
    True git diff --stat
    False cat /etc/passwd
    False ls ..
    False grep -R a .

