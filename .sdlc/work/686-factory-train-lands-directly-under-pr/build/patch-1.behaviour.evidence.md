# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ec03f7b-ce08-474e-9b7c-a1e6f8a9fb4c
Task: patch-review

### Call 1

Command:
    git diff eb68ba57ebd220d8163cde5a689d20ccca6f4e3b --stat; git diff eb68ba57ebd220d8163cde5a689d20ccca6f4e3b -- plugins/factory/scripts/train.py docs/REFERENCE.md; cat .sdlc/work/686-factory-train-lands-directly-under-pr/build/patch-1.md; ls .sdlc/work/686-factory-train-lands-directly-under-pr .sdlc/work/686-factory-train-lands-directly-under-pr/build
Exit: 0
Output:
    runs
    spec.md

    .sdlc/work/686-factory-train-lands-directly-under-pr/build:
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    ls tests/test_land_direct_train.py; git status --short | head; git log --oneline -3; grep -n "AGENT_SESSION_ENV" plugins/factory/scripts/factory.py | head -3; cat .sdlc/work/686-factory-train-lands-directly-under-pr/build/patch-1.gate.md | head -20; cat .sdlc/work/686-factory-train-lands-directly-under-pr/checks.md
Exit: 0
Output:
    grep -qF 'On `yes, land directly`, add `--way direct`' plugins/factory/skills/land/SKILL.md
    grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' plugins/factory/skills/land/SKILL.md
    grep -cF 'factory.py train *)' plugins/factory/skills/land/SKILL.md | grep -qx 1
    ```

    ## The docs name the direct train

    R17: AGENTS.md, the factory README and REFERENCE.md say what a direct train does, and the README
    no longer says the base is never pushed whatever the answer, so only a revert of that prose could
    fail it.

    ```sh
    grep -qF 'landing._direct_close()' AGENTS.md
    grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md
    grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md
    grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md
    grep -qF 'yes, land directly' plugins/factory/README.md
    grep -qF '**A direct train** (686)' docs/REFERENCE.md
    grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md
    ```

### Call 3

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin" 2>&1 | tail -5; sh -ec 'grep -qF "**A direct train** (686)" docs/REFERENCE.md; grep -qzE "lands a change directly[[:space:]]+\(686," AGENTS.md' ; echo $?
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 26 deselected in 6.78s
    0

