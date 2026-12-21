# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 82a5ca6d-ef7d-473f-ae91-3f2c83c3413a
Task: land-review

### Call 1

Command:
    cd .sdlc/work/511-checks-know-their-base && ls . build reviews 2>/dev/null; cat intent.md | head -60; git diff 722da0b5cffafa3934275ff422b8eeff69398927...HEAD --stat
Exit: 0
Output:
     .../runs/session-start.jsonl                       |    9 +
     .../511-checks-know-their-base/runs/spec-draft.md  |  120 +
     .../runs/spec-questions.md                         |   16 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/511-checks-know-their-base/runs/step.md |    6 +
     .sdlc/work/511-checks-know-their-base/spec.md      |  120 +
     docs/REFERENCE.md                                  |    8 +-
     plugins/factory/README.md                          |    6 +-
     plugins/factory/agents/builder.md                  |    9 +
     plugins/factory/prompts/approve.md                 |    4 +
     plugins/factory/scripts/factory.py                 |   39 +-
     plugins/factory/scripts/landing.py                 |   31 +-
     scripts/sdlc.py                                    |   73 +-
     skills/ship/SKILL.md                               |    2 +-
     tests/prompts/approve-checks-base.txt              |    1 +
     tests/test_acceptance.py                           |  104 +-
     tests/test_land.py                                 |   39 +-
     tests/test_prompts.py                              |   42 +
     tests/test_train.py                                |   67 +
     61 files changed, 4361 insertions(+), 28 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/511-checks-know-their-base; cat .sdlc/work/511-checks-know-their-base/build/land-2.md; cat .sdlc/work/511-checks-know-their-base/checks.md; sed -n 60,120p .sdlc/work/511-checks-know-their-base/spec.md
Exit: 0
Output:
    - **A placeholder in the command (`{base}`), substituted before it runs.** The command the person approves would then differ from the one that runs, a check copied into a shell would break, and `{`/`}` are refused by the read-only list anyw
    - **A file the script writes holding the base.** Inside the tree it trips accept's own `left` rule. Outside it, the check must name an absolute path, which the read-only list refuses, and a stale file from a run before the stack is silently
    - **A per-worktree ref (`refs/worktree/sdlc-base`) that checks name bare.** It would pass the read-only list, but it is a lasting write to git state at every accept. A ref left from an earlier run gives a by-hand run a stale base and a wron
    - **Running the checks only before the stack (the subtraction the intent weighed).** The stacked rerun is what catches a change that breaks once it sits on another, so it stays.
    - **Guidance alone.** There is no command a check could run to find "the stacked commit's parent" in every place it runs. Only the script that runs the check knows which place it is.
    - **`sdlc.py` reading `TRAIN_STATE` itself.** This would give core a second reason to read the factory's train, for a value the factory already has in hand. `--base` keeps core unaware of trains and works for any caller.
    - **Deriving the change's own commits from history** (the first commit that touches its folder, or commits by message). A change built by hand has no marked first commit, and an interactive rebase breaks any rule of that kind.
    - **Reusing `SDLC_FORK`.** It is the round check's merge base, stripped by `child_env()` from every other child, and the merge base is exactly the value that is wrong as stacked. One name per meaning.
    - **Refusing a `merge-base` check, or reporting it from `vet`.** The intent's constraint forbids refusing, and `vet --strict` refuses on anything it reports.
    - **Rewriting the open changes' `checks.md` here.** Each folder lives on its own branch. Those changes see the warning when their checks are listed, and stay correct while they land alone or first.

    ## Verification

    - `uv run --group dev pytest tests/test_acceptance.py -q`: green, including the R1–R3 and R6 tests.
    - `uv run --group dev pytest tests/test_train.py -q -k "SDLC_BASE or sdlc_base or merge_base"`: R5's two runs. One lands both changes; the other ejects change 2 with `acceptance checks failed`.
    - `uv run --group dev pytest tests/test_land.py tests/test_factory_loop.py -q`: R7 and R8, with every `tests/prompts/approve*.txt` unchanged.
    - `uv run --group dev pytest -q -m portable`: what CI's Windows job runs, green.
    - `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict`, all green (R12).
    - `uv run --quiet --script scripts/sdlc.py accept NNN` from the change's worktree: the JSON's `base` is `git merge-base main HEAD`'s sha, and `warnings` is `[]` for this change's own checks.
    - The person's, optional: in a real batch of two where the second change's check names `"$SDLC_BASE"`, watch the train's stacked `accept` pass, and see that the landing question's details for a change whose check names `merge-base` show the

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py checks 511 2>&1 | head -40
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

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_acceptance.py tests/test_train.py tests/test_land.py tests/test_prompts.py -k "SDLC_BASE or sdlc_base or merge_base or base or warning or approve" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 92%]
    ......                                                                   [100%]
    78 passed in 41.04s

### Call 5

Command:
    grep -n 'SDLC_BASE' plugins/factory/agents/builder.md docs/REFERENCE.md skills/ship/SKILL.md | cut -c1-400; grep -n 'passes silently\|HEAD <base>\|variable is unset\|is warned about\|each line of the part\|only then run' plugins/factory/agents/builder.md docs/REFERENCE.md skills/ship/SKILL.md | cut -c1-300
Exit: 0
Output:
    plugins/factory/agents/builder.md:134:changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    plugins/factory/agents/builder.md:138:`git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    plugins/factory/agents/builder.md:139:`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    plugins/factory/agents/builder.md:140:`$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.
    docs/REFERENCE.md:1370:runs each from the change's checkout root. Every check `accept` runs is told `SDLC_BASE`, the
    docs/REFERENCE.md:1374:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    plugins/factory/agents/builder.md:139:`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    plugins/factory/agents/builder.md:140:`$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.
    docs/REFERENCE.md:1374:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    docs/REFERENCE.md:1375:whose command names `merge-base` is warned about (the `warnings` of `checks`, `accept` and the
    skills/ship/SKILL.md:153:command, as listed, with each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on

### Call 6

Command:
    grep -c 'accept --base <commit>' docs/REFERENCE.md; git status --short | head
Exit: 0
Output:
    1
     M .sdlc/work/511-checks-know-their-base/build/land-accept.md
     M .sdlc/work/511-checks-know-their-base/runs/costs.jsonl
     M .sdlc/work/511-checks-know-their-base/runs/land-step.md
     M .sdlc/work/511-checks-know-their-base/runs/land-times.jsonl
     M .sdlc/work/511-checks-know-their-base/runs/machine-use.jsonl
     M .sdlc/work/511-checks-know-their-base/runs/machine-waits.jsonl
     M .sdlc/work/511-checks-know-their-base/runs/reviewer-behaviour.sessions
     M .sdlc/work/511-checks-know-their-base/runs/reviewer-code.sessions
     M .sdlc/work/511-checks-know-their-base/runs/reviewer-docs.sessions
     M .sdlc/work/511-checks-know-their-base/runs/reviewer-security.sessions

