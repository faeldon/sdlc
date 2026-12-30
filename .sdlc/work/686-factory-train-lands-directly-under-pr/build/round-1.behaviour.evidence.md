# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9eecd138-e1f6-4469-9d6d-1a3538206f23
Task: review

### Call 1

Command:
    cd .sdlc/work/686-factory-train-lands-directly-under-pr && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md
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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr && git status --short | head; ls tests/test_land_direct_train.py; (uv run --group dev pytest tests/test_land_direct_train.py -q -n 2 2>&1 | tail -15)
Exit: 0
Output:
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M plugins/factory/skills/land/resume.md
    tests/test_land_direct_train.py
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 41.10s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr && for p in 'plugins/factory/skills/land/pr.md:**`yes, land directly`**' 'plugins/factory/skills/land/pr.md:--by person' 'plugins/factory/skills/land/pr.md:`left_direct`' 'plugins/factory/skills/land/SKILL.md:On `yes, land directly`, add `--way direct`' 'AGENTS.md:landing._direct_close()' 'docs/REFERENCE.md:**A direct train** (686)' 'plugins/factory/README.md:yes, land directly'; do grep -qF -e "${p#*:}" "${p%%:*}" && echo ok || echo MISSING "$p"; done
    grep -qzE 'train --begin <NNN…> --by person[[:space:]]+--way direct' plugins/factory/skills/land/pr.md && echo ok3 || echo MISS3
    grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' plugins/factory/skills/land/SKILL.md && echo ok4 || echo MISS4
    grep -cF 'factory.py train *)' plugins/factory/skills/land/SKILL.md
    grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md && echo ok5 || echo MISS5
    grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md && echo ok6 || echo MISS6
    grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md && echo ok7 || echo MISS7
    grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md && echo ok8 || echo MISS8
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 4

Command:
    for p in 'plugins/factory/skills/land/pr.md:**`yes, land directly`**' 'plugins/factory/skills/land/pr.md:--by person' 'plugins/factory/skills/land/pr.md:`left_direct`' 'plugins/factory/skills/land/SKILL.md:On `yes, land directly`, add `--way direct`' 'AGENTS.md:landing._direct_close()' 'docs/REFERENCE.md:**A direct train** (686)' 'plugins/factory/README.md:yes, land directly'; do grep -qF -e "${p#*:}" "${p%%:*}" && echo ok || echo MISSING "$p"; done
    grep -qzE 'train --begin <NNN…> --by person[[:space:]]+--way direct' plugins/factory/skills/land/pr.md && echo ok3 || echo MISS3
    grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' plugins/factory/skills/land/SKILL.md && echo ok4 || echo MISS4
    grep -cF 'factory.py train *)' plugins/factory/skills/land/SKILL.md
    grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md && echo ok5 || echo MISS5
    grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md && echo ok6 || echo MISS6
    grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md && echo ok7 || echo MISS7
    grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md && echo ok8 || echo MISS8
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok3
    ok4
    1
    ok5
    ok6
    ok7
    ok8

