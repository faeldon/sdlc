# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 738eed3e-bfae-408b-932c-4e20812106db
Task: land-review

### Call 1

Command:
    git diff 7af3030cf54748b0c996680f8b71e25dcf6f97bf...HEAD --stat && cat .sdlc/work/488-deploy-reports-facts-only/intent.md | head -80; ls .sdlc/work/488-deploy-reports-facts-only .sdlc/work/488-deploy-reports-facts-only/build
Exit: 0
Output:
    spec.md

    .sdlc/work/488-deploy-reports-facts-only/build:
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    patch-1.amended
    patch-1.ask.md
    patch-1.behaviour.evidence.md
    patch-1.done.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    patch-1.snapshot
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/.sdlc/work/488-deploy-reports-facts-only && cat build/land-1.md checks.md; sed -n 80,165p spec.md; head -30 build/land-1.gate.md
Exit: 0
Output:
    Waited: 0.0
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
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only && uv run --group dev pytest tests/test_deploy.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 9.60s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only && uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; print(json.load(sys.stdin)['deploys'])"
Exit: 0
Output:
    []

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only && grep -rlE 'SDLC-OWED' scripts plugins skills docs AGENTS.md README.md; grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml; grep -n 'older_deploy' .sdlc/deprecations.toml
Exit: 0
Output:
    docs/REFERENCE.md
    1
    16:where = "scripts/sdlc.py older_deploy"

## Run 2

Session: 8b3b25b1-a35b-4773-bfc3-7e41bbad7914
Task: land-mend
Replaced: 3ca86b5a51977f9d

### Call 1

Command:
    ls .sdlc/work/488-deploy-reports-facts-only .sdlc/work/488-deploy-reports-facts-only/build; cat .sdlc/work/488-deploy-reports-facts-only/intent.md | head -80
Exit: 0
Output:
    ## Adds or removes

    Removes more than it adds. Removed: the `SDLC-OWED:` marker and its parsing (`deploy_outcome()`,
    `DEPLOY_OWED_RE`), `steps` and `deploy_steps()`, the `owed`, `failed` and `pending` states, the
    board's `OWED_HINT` and its guessed advice, and the land skill's owed-steps wording. Added: one
    lock held for the deploy's life, read-only by `status` and the board, and the kill of the deploy's
    process group on timeout. Removing the record instead would not do: it is what makes a crashed
    close visible, keeps a rerun from deploying twice, and holds the train behind an unfinished
    deploy. The marker's removal is a retired contract: it gets an entry in
    `.sdlc/deprecations.toml` and the release note, and a host still printing it sees its lines
    verbatim on a stopped card.

    ## Affected

    - **Area:** close's deploy step and its record; the factory's landing loop; the board and
      `status`.
    - **Files & components:** `scripts/closing.py` (`_step_deploy()`, `deploy_outcome()`,
      `_open_deploys()`, the lock), `scripts/sdlc.py` (`DEPLOY_RECORD`, `deploy_steps()`,
      `deploys_of()`, `cmd_deployed()`, `status`), `scripts/board.html` (the deploy card,
      `OWED_HINT`), `scripts/board.py`, `plugins/factory/scripts/landing.py` (`_deploy_stop()`, the

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; print(json.load(sys.stdin)['deploys'])"
Exit: 0
Output:
    []

### Call 3

Command:
    grep -rlE 'SDLC-OWED' scripts plugins skills docs AGENTS.md README.md; grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml; grep -n 'older_deploy' .sdlc/deprecations.toml
Exit: 0
Output:
    docs/REFERENCE.md
    1
    16:where = "scripts/sdlc.py older_deploy"

### Call 4

Command:
    sed -n 80,200p .sdlc/work/488-deploy-reports-facts-only/intent.md; cat .sdlc/work/488-deploy-reports-facts-only/checks.md; cat .sdlc/work/488-deploy-reports-facts-only/build/land-1.gate.md | head -30; git diff --stat 7af3030cf54748b0c996680f8b71e25dcf6f97bf...HEAD
Exit: 0
Output:
     AGENTS.md                                          |   13 +-
     docs/FEATURES.md                                   |    2 +-
     docs/REFERENCE.md                                  |   81 +-
     plugins/factory/README.md                          |   11 +-
     plugins/factory/scripts/autopilot.py               |   22 +-
     plugins/factory/scripts/landing.py                 |   56 +-
     plugins/factory/skills/autopilot/SKILL.md          |    5 +-
     plugins/factory/skills/land/SKILL.md               |   13 +-
     scripts/board.html                                 |   96 +-
     scripts/board.py                                   |    6 +-
     scripts/closing.py                                 |  216 ++-
     scripts/sdlc.py                                    |  187 ++-
     skills/close/SKILL.md                              |   20 +-
     tests/test_autopilot.py                            |   30 +-
     tests/test_board.py                                |  160 +-
     tests/test_deploy.py                               |  707 ++++++---
     tests/test_land.py                                 |    4 +-
     tests/test_status.py                               |  103 +-
     tests/test_train.py                                |   77 +-
     79 files changed, 4905 insertions(+), 626 deletions(-)

### Call 5

Command:
    grep -n 'SDLC-OWED' docs/REFERENCE.md; sed -n 1,25p .sdlc/deprecations.toml; grep -n 'test_a_deploy_record_from_before' tests/test_deploy.py
Exit: 0
Output:
    179:never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.
    # The plugin's shims: code kept working for something older, and the version that removes each.
    # `release.deprecations` names this file; `/sdlc:release` refuses to cut a version that would still
    # carry one, and `/sdlc:status` lists those due. A path kept for good is not a shim and has no
    # entry here: the no-manifest drift, and whatever reads what history holds, which never migrates.
    # A RETIRED_KEYS entry is a shim, its drift note removed with the rest.
    #
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

    [[shim]]
    name = "older-deploy-record"
    remove_in = "2.1.0"
    where = "scripts/sdlc.py older_deploy"
    test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"
    657:def test_a_deploy_record_from_before_reads_as_deploying_or_stopped(

### Call 6

Command:
    grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy" docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -c deploying docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -c 'sdlc.py deployed' docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -rnE 'DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills
Exit: 0
Output:
    docs/REFERENCE.md:3
    skills/close/SKILL.md:1
    plugins/factory/skills/land/SKILL.md:1
    docs/REFERENCE.md:1
    skills/close/SKILL.md:2
    plugins/factory/skills/land/SKILL.md:1

### Call 7

Command:
    uv run --group dev pytest tests/test_deploy.py -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 42.49s

### Call 8

Command:
    grep -c stopped docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    docs/REFERENCE.md:37
    skills/close/SKILL.md:6
    plugins/factory/skills/land/SKILL.md:4

