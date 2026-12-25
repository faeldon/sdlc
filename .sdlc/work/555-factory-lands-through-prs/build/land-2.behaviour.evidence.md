# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c3b75fb-fc23-4293-9e4d-a1227fb79d8d
Task: land-review

### Call 1

Command:
    ls .sdlc/work/555-factory-lands-through-prs .sdlc/work/555-factory-lands-through-prs/build; git diff db60fbae0bfab083170403cdfc05f7402b7d8cd3...HEAD --stat | tail -30; cat .sdlc/work/555-factory-lands-through-prs/checks.md
Exit: 0
Output:
    ```

    ## The docs say the factory proposes through pull requests

    R22: the retired sentences are gone, and REFERENCE.md, the factory README, AGENTS.md and the land
    skill name the train's proposing and its `wait` step; only a deliberate edit undoes it.

    ```sh
    ! git grep -n -E "The factory doesn't land this way|The factory lands nothing this way" -- docs AGENTS.md plugins/factory/README.md &&
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**A factory landing.**' &&
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'A factory train proposes one change at a time' &&
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'A factory train proposes this way' &&
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'proposes where `land` is `"pr"`' &&
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`MERGE_WAIT` (3600)' &&
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'a train stopped at `wait` is no stop' &&
    grep -qF 'read `pr.md` too' plugins/factory/skills/land/SKILL.md &&
    grep -qF -- '- **`wait`**' plugins/factory/skills/land/pr.md &&
    grep -qF -- '- `wait`:' plugins/factory/skills/land/resume.md &&
    tr -s '[:space:]' ' ' < plugins/factory/skills/autopilot/SKILL.md | grep -qF 'proposes the rest in batches as pull requests'
    ```

### Call 2

Command:
    cat .sdlc/work/555-factory-lands-through-prs/build/land-2.gate.md | head -30; sh -c '! git grep -n -E "pr_mode_refusal|PR_MODE" -- plugins/factory/ tests/test_land.py'; echo R1=$?
    f(){ tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2"; echo "$? $2"; }
    ! git grep -n -E "The factory doesn't land this way|The factory lands nothing this way" -- docs AGENTS.md plugins/factory/README.md; echo neg=$?
    f docs/REFERENCE.md '**A factory landing.**'
    f docs/REFERENCE.md 'A factory train proposes one change at a time'
    f AGENTS.md 'A factory train proposes this way'
    f AGENTS.md 'proposes where `land` is `"pr"`'
    f plugins/factory/README.md '`MERGE_WAIT` (3600)'
    f plugins/factory/README.md 'a train stopped at `wait` is no stop'
    grep -qF 'read `pr.md` too' plugins/factory/skills/land/SKILL.md; echo $?
    grep -qF -- '- **`wait`**' plugins/factory/skills/land/pr.md; echo $?
    grep -qF -- '- `wait`:' plugins/factory/skills/land/resume.md; echo $?
    f plugins/factory/skills/autopilot/SKILL.md 'proposes the rest in batches as pull requests'
    git status --short | head
Exit: 0
Output:
          ❯ agents: sdlc:insight
    R1=0
    neg=0
    0 **A factory landing.**
    0 A factory train proposes one change at a time
    0 A factory train proposes this way
    0 proposes where `land` is `"pr"`
    0 `MERGE_WAIT` (3600)
    0 a train stopped at `wait` is no stop
    0
    0
    0
    0 proposes the rest in batches as pull requests
     M .sdlc/work/555-factory-lands-through-prs/build/land-accept.md
     M .sdlc/work/555-factory-lands-through-prs/runs/land-step.md
     M .sdlc/work/555-factory-lands-through-prs/runs/land-times.jsonl
     M .sdlc/work/555-factory-lands-through-prs/runs/machine-use.jsonl
     M .sdlc/work/555-factory-lands-through-prs/runs/reviewer-behaviour.sessions
     M .sdlc/work/555-factory-lands-through-prs/runs/session-start.jsonl
    ?? .sdlc/work/555-factory-lands-through-prs/build/land-2.gate.md

### Call 3

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 51.65s

