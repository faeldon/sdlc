# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a284dc8a-e131-40ba-8ef0-6dcad759a9fd
Task: review

### Call 1

Command:
    cd .sdlc/work/463-owed-deploy-steps-and-card && ls -R . | head -50 && cat intent.md spec.md | head -200
Exit: 75
Output:
    463-owed-deploy-steps-and-card: memory stayed short for 301.8s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/463-owed-deploy-steps-and-card && ls -R . | head -50 && cat intent.md spec.md | head -200
Exit: 75
Output:
    463-owed-deploy-steps-and-card: memory stayed short for 301.1s, so the command didn't run

## Run 2

Session: a284dc8a-e131-40ba-8ef0-6dcad759a9fd
Task: mend

### Call 1

Command:
    cd .sdlc/work/463-owed-deploy-steps-and-card && ls -R . | head -50 && cat intent.md spec.md | head -250
Exit: 0
Output:
    - **Mechanism vs policy.** No host's exit code becomes plugin knowledge. The marker lines stay the contract, and a host's deploy script decides when to print them.

    ## Alternatives rejected

    - **A config key naming an exit that means "owed"** (for example 77). An exit code carries no steps, so the card would still have nothing to list. A host whose exit means "your turn" can print its steps as markers before exiting, which R12'
    - **Merging stderr into stdout** to keep one interleaved tail. A stderr line written after the markers would then hide them, and `failed`'s "stderr's last line, else stdout's" would change meaning. Two labelled tails cost nothing.
    - **Keeping the whole output, or a log file a change.** An unbounded entry in the git common dir, or a second file that `deployed` would also have to clear. Twenty lines a stream are enough to see what happened; the host keeps its own logs.
    - **Ticking steps done in the drawer.** The board writes nothing, and that is its contract. A `deployed --step` command would be a feature the intent didn't ask for. `deployed` clears the whole deploy, as today.
    - **Close recording "in a train" on the entry** (a flag or an environment variable from `land --close`). The flag would go stale when the person stops the train, and it would offer `/sdlc-factory:land` with nothing to land. Reading the trai
    - **The subtraction: replacing `command` with `steps` outright.** That would break the records already written and every reader at once (close's skill, autopilot, the land skill). Keeping `command` as the first step costs one key and keeps
    - **A drawer through `/file`, like a change's.** The change's folder is gone once it closes, and `/file` serves only an open change's files. The view is built from `/state.json`'s `deploys`, as the register's is.

    ## Verification

    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py`: all pass. The node-backed board tests run where `node` is on `PATH`, and ar
    - `uv run --group dev pytest -q -m portable`: passes, the new outcome rows and `train_order` cases included.
    - `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict`, all green.
    - `sdlc.py accept` on this change runs `checks.md`'s two sections (R14, R15): each `grep` finds its phrase.
    - The person's, by hand: open `sdlc.py board` in a repo whose `sdlc-deploy.json` holds an owed entry with three steps, a failed one and a pending one. Each card should say its state in words, the failed card should carry the marker line, an
    - The person's, in a host with a real `land_deploy`: have the deploy print several `SDLC-OWED:` lines and confirm close's report, `status` and the train's stop list them in the same order.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/463-owed-deploy-steps-and-card && cat .sdlc/work/463-owed-deploy-steps-and-card/checks.md && head -40 .sdlc/work/463-owed-deploy-steps-and-card/build/round-1.gate.md && git status --short | head -30
Exit: 0
Output:
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_deploy.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/463-owed-deploy-steps-and-card/

### Call 3

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n 2 tests/test_deploy.py tests/test_status.py -k "deploy or owed" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................                                   [100%]
    38 passed in 77.98s (0:01:17)

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_train.py tests/test_autopilot.py -k "deploy or owed or train_order or train_state" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....s..s..s.s.s......s.s.........................                        [100%]
    42 passed, 7 skipped in 3.10s

### Call 5

Command:
    which node; uv run --group dev pytest -q -n 2 tests/test_board.py -k "deploy" -rs 2>&1 | tail -15
Exit: 0
Output:
    <home>/.nvm/versions/node/v20.0.0/bin/node
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 0.97s

### Call 6

Command:
    grep -n 'deploy\.steps\|deploy\.tail' skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -n 'each line one step\|One such line\|last 20 non-empty' docs/REFERENCE.md; grep -n 'its last lines' plugins/factory/README.md; grep -n 'train state' AGENTS.md
Exit: 0
Output:
    skills/close/SKILL.md:181:`owed`, say the change has landed and the person's steps are owed: show each of `deploy.steps`, in
    skills/close/SKILL.md:185:failed (`deploy.exit`, `deploy.line`), show `deploy.tail`'s last lines, stdout's and stderr's
    plugins/factory/skills/land/SKILL.md:327:(`deploy.steps`) in the order the stop gives them or the failure's line, then `sdlc.py deployed
    162:  `owed`, each line one step only a person can take, such as an admin-only migration, in the
    163:  order printed (blank lines between them don't count). One such line is one step, as it always
    179:and the tail of what it printed: the last 20 non-empty lines of stdout and of stderr, kept apart,
    197:  command. A deploy that is owed (its last lines `SDLC-OWED: <command>`, one a step) or failed
    365:the train's run lock, for the board and `status` (`train_run_held()`), the train state

### Call 7

Command:
    grep -n -A1 'the train state' AGENTS.md | head; grep -n 'deploy_command' docs/REFERENCE.md | head -3
Exit: 0
Output:
    365:the train's run lock, for the board and `status` (`train_run_held()`), the train state
    366-(`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
    178:order; `command` is the first), its `line` (failed), the `deploy_command` close ran, its `exit`,

