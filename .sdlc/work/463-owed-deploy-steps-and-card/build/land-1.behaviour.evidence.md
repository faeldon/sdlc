# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5863b30-f84a-48e4-936b-fed0adee08ff
Task: land-review

### Call 1

Command:
    ls .sdlc/work/463-owed-deploy-steps-and-card .sdlc/work/463-owed-deploy-steps-and-card/build; git diff --stat 4cfe95c6e93f72a10b5907e4392ee6cf58a83146...HEAD | tail -20
Exit: 0
Output:
     .../work/463-owed-deploy-steps-and-card/runs/unrun |   0
     .sdlc/work/463-owed-deploy-steps-and-card/spec.md  | 141 +++
     AGENTS.md                                          |   5 +-
     docs/FEATURES.md                                   |   2 +-
     docs/REFERENCE.md                                  |  28 +-
     plugins/factory/README.md                          |   5 +-
     plugins/factory/scripts/autopilot.py               |   6 +-
     plugins/factory/scripts/landing.py                 |   6 +-
     plugins/factory/skills/land/SKILL.md               |   7 +-
     scripts/board.html                                 | 100 ++-
     scripts/closing.py                                 |  68 +-
     scripts/factory_records.py                         |  15 +
     scripts/sdlc.py                                    |  65 +-
     skills/close/SKILL.md                              |  13 +-
     tests/test_autopilot.py                            |   6 +
     tests/test_board.py                                | 148 +++-
     tests/test_deploy.py                               | 171 +++-
     tests/test_status.py                               |  46 +-
     tests/test_train.py                                |  18 +
     59 files changed, 2823 insertions(+), 87 deletions(-)

### Call 2

Command:
    cat .sdlc/work/463-owed-deploy-steps-and-card/checks.md; cat .sdlc/work/463-owed-deploy-steps-and-card/build/round-1.gate.md | head -20; git status --short | head
Exit: 0
Output:
    Scope: round
    Build: a254df257f9138bd
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 445.5
    Waited: 522.3
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
     M .sdlc/work/463-owed-deploy-steps-and-card/build/land-accept.md
     M .sdlc/work/463-owed-deploy-steps-and-card/runs/land-step.md
     M .sdlc/work/463-owed-deploy-steps-and-card/runs/land-times.jsonl
     M .sdlc/work/463-owed-deploy-steps-and-card/runs/machine-use.jsonl
     M .sdlc/work/463-owed-deploy-steps-and-card/runs/reviewer-behaviour.sessions
     M .sdlc/work/463-owed-deploy-steps-and-card/runs/session-start.jsonl

### Call 3

Command:
    grep -q 'deploy.steps' skills/close/SKILL.md && grep -q 'deploy.tail' skills/close/SKILL.md && grep -q 'deploy.steps' plugins/factory/skills/land/SKILL.md; echo c1 $?; grep -n "def deploy_outcome\|def deploy_steps\|def deploy_line" scripts/*.py
Exit: 0
Output:
    c1 0
    scripts/closing.py:1093:def deploy_outcome(code: int | None, stdout: str, stderr: str) -> dict:
    scripts/sdlc.py:4793:def deploy_steps(entry: dict) -> list[str]:
    scripts/sdlc.py:4805:def deploy_line(change: str, entry: dict, train: bool = False) -> str:

### Call 4

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step'; echo a $?; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step'; echo b $?; grep -qF 'deploy_command' docs/REFERENCE.md; echo c $?; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'the last 20 non-empty lines'; echo d $?; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'its last lines `SDLC-OWED:'; echo e $?; tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the train state (`TRAIN_STATE`), for a landed change'; echo f $?
Exit: 0
Output:
    a 0
    b 0
    c 0
    d 0
    e 0
    f 0

### Call 5

Command:
    uv run --group dev pytest tests/test_deploy.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 6.69s

### Call 6

Command:
    cat > /tmp/e2e463.py <<'EOF'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s);sys.modules["sdlc"]=m;s.loader.exec_module(m)
    s=importlib.util.spec_from_file_location("closing","scripts/closing.py");c=importlib.util.module_from_spec(s);c.sdlc=m;s.loader.exec_module(c)
    print(c.deploy_outcome(77,"a\nSDLC-OWED: setup\nSDLC-OWED: run two\n","err1\nerr2\n"))
    print(c.deploy_outcome(77,"x\nSDLC-OWED: one\n",""))
    print(c.deploy_outcome(1,"x\n","boom\n"))
    print(m.deploy_steps({"state":"owed","command":"old"}))
    EOF
    python3 /tmp/e2e463.py 2>&1 | tail -15
Exit: 0
Output:
    Traceback (most recent call last):
      File "/tmp/e2e463.py", line 2, in <module>
        s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s);sys.modules["sdlc"]=m;s.loader.exec_module(m)
                                                                                                                                      ~~~~~~~~~~~~~~~~~~~~^^^
      File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
      File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/463-owed-deploy-steps-and-card/scripts/sdlc.py", line 73, in <module>
        import frontmatter
    ModuleNotFoundError: No module named 'frontmatter'

### Call 7

Command:
    uv run --group dev python /tmp/e2e463.py 2>&1 | tail -15
Exit: 0
Output:
    {'state': 'owed', 'steps': ['setup', 'run two'], 'command': 'setup', 'exit': 77, 'tail': {'stdout': ['a', 'SDLC-OWED: setup', 'SDLC-OWED: run two'], 'stderr': ['err1', 'err2']}}
    {'state': 'owed', 'steps': ['one'], 'command': 'one', 'exit': 77, 'tail': {'stdout': ['x', 'SDLC-OWED: one'], 'stderr': []}}
    {'state': 'failed', 'exit': 1, 'line': 'boom', 'tail': {'stdout': ['x'], 'stderr': ['boom']}}
    ['old']

