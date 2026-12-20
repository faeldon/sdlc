# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 679cb95c-c256-49aa-abfe-d07ec5d5cc62
Task: land-review

### Call 1

Command:
    ls .sdlc/work/485-*/ && cat .sdlc/work/485-*/intent.md && git diff --stat 677ef96415d9a694485665a3de7a0f4eee2ea51c...HEAD
Exit: 75
Output:
    485-supervisor-keeps-the-person-oriented: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/485-*/ && cat .sdlc/work/485-*/intent.md && git diff --stat 677ef96415d9a694485665a3de7a0f4eee2ea51c...HEAD
Exit: 0
Output:
     AGENTS.md                                          |   17 +-
     docs/FEATURES.md                                   |    3 +-
     docs/REFERENCE.md                                  |   38 +-
     plugins/factory/README.md                          |   50 +-
     plugins/factory/hooks/hooks.json                   |   17 +
     plugins/factory/prompts/orienting.md               |  199 ++
     plugins/factory/scripts/factory.py                 |  274 +-
     plugins/factory/skills/build/SKILL.md              |   49 +-
     plugins/factory/skills/land/SKILL.md               |   14 +-
     scripts/board.html                                 |   19 +-
     scripts/board.py                                   |    3 +-
     scripts/factory_records.py                         |   48 +-
     scripts/sdlc.py                                    |   28 +-
     tests/test_board.py                                |   30 +
     tests/test_modules.py                              |   35 +
     tests/test_prompts.py                              |    8 +-
     tests/test_skills.py                               |   28 +
     tests/test_status.py                               |   49 +
     tests/test_supervisor.py                           |  371 ++-
     60 files changed, 6605 insertions(+), 249 deletions(-)

### Call 3

Command:
    sed -n 1,80p .sdlc/work/485-*/build/round-1.gate.md | head -30; cat .sdlc/work/485-*/checks.md | head -120; cat .sdlc/work/485-*/reviews/round-1/behaviour.md
Exit: 0
Output:
    - **R13.** `plugins/factory/hooks/hooks.json` has one `SessionStart` hook, matcher `compact`, the exact command from the spec, timeout 30, and a description.
    - **Tests.** `tests/test_prompts.py` and `tests/test_supervisor.py` pass together: 140 passed.
    - **checks.md.** Not run, only read. I read `orienting.md` and the docs with whitespace folded, as the checks do, and expect every section to exit 0:
      - **The orienting prompt:** the `## Reading and judging` and `## The person's session` headings, the note's phrases, both skills naming the file, and the README's "the first prompt a session reads".
      - **What to read, Counted and read, The order of picks:** `### What to read`, `### Counted and read` and `### The order of picks` hold their phrases, and the picks are numbered 1–7 in the spec's order.
      - **Landing now or waiting:** every weigh item plus "never a forecast or a rule".
      - **Noise to filter, When to update, The update:** each section holds its phrases. The example block has `(counted)`, `read 10:40)` and `` `! ./deploy.sh 011` ``.
      - **Standing instructions, How to check, Recording instructions, Claude Code's own features, After a summary:** the phrases the spec names are all there.
      - **The docs say the new instruct:** a search of AGENTS.md, `docs/`, the factory README and the skills finds no `--until` or `--points`. The README and REFERENCE.md name `instruct --set S<n>` and `--rank`. AGENTS.md and the README name th
      - **One change or several:** the R30 phrases are all present.
    - Nothing I couldn't run, and no `PREEXISTING` failures.

    ## Evidence

    ```
    $ uv run --group dev pytest tests/test_prompts.py tests/test_supervisor.py -q -n 1
    $ W=$PWD; S=$(mktemp -d); cd "$S" && git init -q . && git -c user.email=a@b -c user.name=x commit -q --allow-empty -m init && mkdir -p .sdlc/reports && printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run
    $ W=$PWD; S=<tmp>/tmp.rMxJ1oH3Cz; cd "$S" && F="$W"/plugins/factory/scripts/factory.py; printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && en
    $ grep -n -e 'first prompt' -e 'compact' -e 'instruct --set' -e 'instruct --hook' plugins/factory/README.md | head; grep -n -e 'compact' -e 'instruct --hook' AGENTS.md | head -3; grep -n -e 'instruct --set' -e '--rank' docs/REFERENCE.md | h
    ```

### Call 4

Command:
    W=$PWD; S=$(mktemp -d); cd "$S" && git init -q . && git -c user.email=a@b -c user.name=x commit -q --allow-empty -m init && mkdir -p .sdlc/reports && F="$W"/plugins/factory/scripts/factory.py; printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --rank 1; echo "exit $?"; printf 'standing: no deploys\n' > .sdlc/reports/instruction.md; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --list; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --hook; echo "exit $?"
Exit: 0
Output:
          "at": "2026-12-20T05:40:37Z",
          "words": "standing: no deploys",
          "names": [],
          "until": null,
          "points": [],
          "stale": false,
          "rank": null,
          "check": null
        }
      ],
      "problems": []
    }
    exit 0
    After a context summary, read <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.md again.
    Your open instructions, ranked first:
    - S1 #1: Get 010 landed
    before the demo
    - S2: standing: no deploys
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented

### Call 5

Command:
    uv run --group dev pytest tests/test_prompts.py tests/test_supervisor.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 51%]
    .....................................................................    [100%]
    141 passed in 9.65s

### Call 6

Command:
    sed -n 120,251p .sdlc/work/485-*/checks.md
Exit: 0
Output:
    ## One change or several

    R30 (added by D2): beside the landing judgment, the judgment of whether work is one change or
    several before a seed is filed or an intent drafted; only a revert of the wording could fail it.

    ```sh
    grep -qx "### One change or several" plugins/factory/prompts/orienting.md &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'before filing a seed or drafting an intent' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'pass or fail together' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'only where' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'open calls' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'contract or sensitive-path risk' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "need for the person's eyes at landing" &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'hold the others back' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'size alone is never a reason' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'small related parts' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'stay grouped' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'joins what was split back into one train' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'costs reviews and stops but not gates'
    ```

