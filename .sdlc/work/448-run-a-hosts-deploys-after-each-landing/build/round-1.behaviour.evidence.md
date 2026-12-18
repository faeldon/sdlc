# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0abf4553-2112-4657-a586-513a702fc568
Task: review

### Call 1

Command:
    cd .sdlc/work/448-run-a-hosts-deploys-after-each-landing && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    ## Design

    **Where the deploy runs: in `sdlc.py close`.** It is a new step in `closing.py`, `_step_deploy()`, run by `_run_close_steps()` after the push (or the nudge) and before `_step_cleanup()`. Its plan, `_deploy_plan()`, is built in `_close_previ

    Running the deploy in close means a hand close runs it behind close's question, and the factory gets it through `land --close` with no new host command of its own. The factory's list of the places it runs a host's command stays as it is. As

    **The exit contract.** The step reads the command's stdout. If its last non-empty line, with trailing whitespace and `\r` stripped, starts `SDLC-OWED: `, the deploy is owed and the rest of that line is the command the person types, shown an

    A line, not an exit code in config: the person's command has to come from the host anyway, and the line carries both the mark and the command in one place. This follows `[land] probe`'s `SDLC-PROBE:` line. `DEPLOY_TIMEOUT` is a constant, 18

    **The record.** `DEPLOY_RECORD = "sdlc-deploy.json"` lives in the git common dir, beside `CI_CACHE` and `UPDATE_CACHE`, and is keyed by change folder name: `{state, command?, line?, exit?, why?, at}`. The reader and writer, `deploy_record()

    The record is written in four places:
    - `_step_remove_folder()`'s span, right after `_close_commit()` and before the lock is let go, writes `pending`, so a close that dies before its deploy still leaves the deploy owed and visible;
    - `_step_deploy()` removes the entry when done, or rewrites it when owed or failed;
    - a refused push rewrites it as owed with `why`;
    - a failed write of the record is said in the report (`deploy_record_failed`). It is never a failed close, and with no `pending` entry written, the deploy is not run and is reported owed.

    A rerun of close runs `_step_deploy()` only while the change's entry is `pending`, so a deploy never runs twice.

### Call 2

Command:
    cd .sdlc/work/448-run-a-hosts-deploys-after-each-landing && cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    ## landing.py's docstring names the deploy

    Only a revert of the docstring could drop it (R19): it is read up to its closing quotes.

    ```sh
    sed -n '1,/^"""$/p' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -qF "The host's deploy, the base branch's \`[commands] land_deploy\`, is never one of the factory's" && sed -n '1,/^"""$/p' plugins/factory/scripts/landin
    ```

    ## The feature map has the deploy, and deployed is a command

    Only a revert could drop the entry or the command (R20); `retro`'s surface reads `COMMANDS`.

    ```sh
    grep -qF -- '- **`land deploy`**: ' docs/FEATURES.md && grep -F -- '- **`land deploy`**: ' docs/FEATURES.md | grep -qF 'Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:close`, `Needs you`.' && grep -qF '    "deployed",' scripts/sdlc.py
    ```
    c434d591 File 2026-12-18-17
    7c065437 File 2026-12-18-16
    37143e97 Close 444-scratch-repos-survive-a-busy-machine
    fcb2f324 Scratch repos in tests survive a busy machine
    549dc34f File 2026-12-18-15

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && head -20 .sdlc/work/448-run-a-hosts-deploys-after-each-landing/build/round-1.gate.md; git status --short | head -30; git diff --stat HEAD | tail -3; git log --oneline -3
Exit: 0
Output:
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_config_resolution.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/448-run-a-hosts-deploys-after-each-landing/
    ?? tests/test_deploy.py
     tests/test_status.py                      |  33 ++++++++
     tests/test_train.py                       |  50 ++++++++++++
     25 files changed, 927 insertions(+), 55 deletions(-)
    c434d591 File 2026-12-18-17
    7c065437 File 2026-12-18-16
    37143e97 Close 444-scratch-repos-survive-a-busy-machine

### Call 4

Command:
    uv run --group dev pytest tests/test_deploy.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 5.37s

### Call 5

Command:
    grep -c 'land_deploy' docs/REFERENCE.md; grep -n 'SDLC-OWED' docs/REFERENCE.md | head -3; grep -n 'Close never retries a deploy' docs/REFERENCE.md; grep -n 'land_deploy = "make deploy {id}"' docs/REFERENCE.md; grep -n 'is the one host command close runs for a landed change' AGENTS.md; grep -n 'is a report key, never a failed close' AGENTS.md; grep -n 'land deploy' docs/FEATURES.md | head -2; grep -n '"deployed",' scripts/sdlc.py
Exit: 0
Output:
    3
    155:- a last non-empty stdout line `SDLC-OWED: <command>`, whatever the exit, is `owed`: a step only a
    161:Either way the change has landed and close exits 0. Close never retries a deploy, a rerun of close
    39:land_deploy = "make deploy {id}"            # unset by default: close runs it from the main checkout after a change lands
    152:same way, is the one host command close runs for a landed change (`_step_deploy()`), once, after
    58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried: done, owed (its last line `SDLC-O
    142:    "close", "deployed", "sync", "lookup", "config", "readiness", "drift", "record",
    4822:    "deployed",

### Call 6

Command:
    grep -c 'sdlc.py deployed <NNN>' docs/REFERENCE.md; grep -c '`pending`' docs/REFERENCE.md; tr -s '[:space:]' ' ' < AGENTS.md | grep -o "DEPLOY_RECORD\` in the git common dir" | head -1; tr -s '[:space:]' ' ' < AGENTS.md | grep -o "runs the host's deploy through \`sdlc\`'s close" | head -1; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o 'A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train' | head -1; tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -o 'Write the marker only for a step the slow gate really needs first'; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -o 'a blocking line, `Before the slow gate: <step>`'; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -o 'deploy owed or failed (the change has landed'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -o 'With `deploy.state` `failed`'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -o 'then run its deploy <deploy.command> from the main checkout'; grep -o "_deploy_stop()" plugins/factory/scripts/landing.py | head -1; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o '`- PERSON: \[before build\] <step>`' | head -1; tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -o '`- PERSON: \[before build\] <what, who runs it>`'; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -o 'then `sdlc.py deployed <NNN>` for the person to run'
Exit: 0
Output:
    1
    2
    DEPLOY_RECORD` in the git common dir
    runs the host's deploy through `sdlc`'s close
    A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train
    Write the marker only for a step the slow gate really needs first
    a blocking line, `Before the slow gate: <step>`
    deploy owed or failed (the change has landed
    With `deploy.state` `failed`
    then run its deploy <deploy.command> from the main checkout
    _deploy_stop()
    `- PERSON: [before build] <step>`
    `- PERSON: [before build] <what, who runs it>`
    then `sdlc.py deployed <NNN>` for the person to run

### Call 7

Command:
    grep -c '`owed`' docs/REFERENCE.md; grep -c '`failed`' docs/REFERENCE.md; sed -n '1,/^"""$/p' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -o "The host's deploy, the base branch's \`\[commands\] land_deploy\`, is never one of the factory's"
Exit: 0
Output:
    3
    3
    The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's

### Call 8

Command:
    uv run --group dev pytest tests/test_deploy.py tests/test_train.py tests/test_land.py -q -n 2 -k "deploy" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 7.16s

