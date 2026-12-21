# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4649cc00-8500-4528-979f-9d2205cfda84
Task: review

### Call 1

Command:
    cd .sdlc/work/511-checks-know-their-base && ls . build; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Build: a62521c73131447b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 392.6
    Waited: 10.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/511-checks-know-their-base && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 88.17s (0:01:28)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/511-checks-know-their-base && grep -cF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md; grep -cF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md; grep -cF 'HEAD <base>) sh -c' plugins/factory/agents/builder.md; grep -cF 'compares against the index instead and passes silently' plugins/factory/agents/builder.md; grep -cF 'Every check `accept` runs is told `SDLC_BASE`' docs/REFERENCE.md; grep -cF '`accept --base <commit>`' docs/REFERENCE.md; grep -cF 'variable is unset' docs/REFERENCE.md; grep -cF 'is warned about (the `warnings` of `checks`, `accept`' docs/REFERENCE.md; grep -cF 'command, as listed, with each line of the part' skills/ship/SKILL.md; grep -cF '`warnings` naming it, and only then run `sdlc.py accept' skills/ship/SKILL.md
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1

## Run 2

Session: 1d0b3212-8687-419e-bd4d-7c20b60abcfa
Task: mend
Replaced: 144b42c877695a7b

### Call 1

Command:
    cd .sdlc/work/511-checks-know-their-base && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md; git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    grep -qF 'command, as listed, with each line of the part' skills/ship/SKILL.md && grep -qF '`warnings` naming it, and only then run `sdlc.py accept' skills/ship/SKILL.md
    ```
    483aa447 Close 506-status-leaves-out-taken-nits
    3e993046 Status leaves out the nits an open change already takes
    9248798b Close 505-tests-nits-from-502
    5e2da02f The [tests] nits 502 left: tests that can fail, and the driver's untested branch
    db5d5c51 Close 504-hook-names-and-tell-clash
     docs/REFERENCE.md                  |   8 ++-
     plugins/factory/README.md          |   6 ++-
     plugins/factory/agents/builder.md  |   9 ++++
     plugins/factory/prompts/approve.md |   4 ++
     plugins/factory/scripts/factory.py |  39 ++++++++++++--
     plugins/factory/scripts/landing.py |  31 +++++++++--
     scripts/sdlc.py                    |  73 ++++++++++++++++++++++----
     skills/ship/SKILL.md               |   2 +-
     tests/test_acceptance.py           | 104 ++++++++++++++++++++++++++++++++++++-
     tests/test_land.py                 |  39 +++++++++++++-
     tests/test_prompts.py              |  42 +++++++++++++++
     tests/test_train.py                |  67 ++++++++++++++++++++++++
     12 files changed, 396 insertions(+), 28 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/511-checks-know-their-base && cat .sdlc/work/511-checks-know-their-base/spec.md | head -80; cat .sdlc/work/511-checks-know-their-base/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 55e0c157866c878a8bc79b9c4fe012588e1d4124
    Untracked: 1
    Changed: 50eec3c51f878f6d7946997409c8f560b47839672cde6a4ff56f8214ded8cee9
    Build: a62521c73131447b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 392.6
    Waited: 10.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 88.67s (0:01:28)

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/agents/builder.md docs/REFERENCE.md skills/ship/SKILL.md
Exit: 0
Output:
    +`git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    +`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    +`$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.
    +
     When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
     misleads the review that reads it.

    diff --git a/skills/ship/SKILL.md b/skills/ship/SKILL.md
    index 939e3fdeb..59ec4190e 100644
    --- a/skills/ship/SKILL.md
    +++ b/skills/ship/SKILL.md
    @@ -150,7 +150,7 @@ may have touched what they check. They are `preflight`'s `checks` part from Step
     nothing.

     With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    -command, as listed, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    +command, as listed, with each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
     purpose: an agent may have written those commands, so the person sees them above and answers the
     prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
     command exits non-zero, times out, or leaves the working tree changed (`left`). **A failure stops

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py checks 511-checks-know-their-base
Exit: 0
Output:
      "change": "511-checks-know-their-base",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "The builder names SDLC_BASE",
          "command": "grep -qF 'names `\"$SDLC_BASE\"`, quoted, and never `git merge' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet \"$SDLC_BASE\" -- <file>`' plugins/factory/agents/builder.md && grep -qF 'HEAD <base>) sh -c'
        },
        {
          "name": "The reference states SDLC_BASE",
          "command": "grep -qF 'Every check `accept` runs is told `SDLC_BASE`' docs/REFERENCE.md && grep -qF '`accept --base <commit>`' docs/REFERENCE.md && grep -qF 'variable is unset' docs/REFERENCE.md && grep -qF 'is warned about (the `warni
        },
        {
          "name": "Ship shows the warnings",
          "command": "grep -qF 'command, as listed, with each line of the part' skills/ship/SKILL.md && grep -qF '`warnings` naming it, and only then run `sdlc.py accept' skills/ship/SKILL.md"
        }
      ],
      "problems": [],
      "warnings": []
    }

