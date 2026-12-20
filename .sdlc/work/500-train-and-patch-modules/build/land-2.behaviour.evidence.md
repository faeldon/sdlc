# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 788e4805-ce2a-4e6f-987f-ca810d4b9e79
Task: land-review

### Call 1

Command:
    cd .sdlc/work/500-train-and-patch-modules && ls; ls build | tail; sed -n 1,80p spec.md 2>/dev/null | head -100; git diff 1aaa9884d6ec4b87ee7944dbecca7544bfb23c13...HEAD --stat | tail -30
Exit: 0
Output:
     scripts/factory_records.py                         |    6 +-
     scripts/retro.py                                   |    2 +-
     tests/in_process.py                                |    6 +-
     tests/round_gate.py                                |    4 +
     tests/test_autopilot.py                            |   30 +-
     tests/test_board.py                                |   20 +-
     tests/test_factory_agent.py                        |    4 +-
     tests/test_factory_decisions.py                    |    6 +-
     tests/test_factory_depth.py                        |    6 +-
     tests/test_git_reads.py                            |    8 +-
     tests/test_land.py                                 |  199 +-
     tests/test_modules.py                              |  424 ++-
     tests/test_patch_round.py                          |   28 +-
     tests/test_prompts.py                              |   10 +-
     tests/test_round_gate.py                           |    3 +
     tests/test_short_questions.py                      |    2 +-
     tests/test_train.py                                |  375 +--
     tests/test_windows.py                              |    2 +
     tests/train_driver.py                              |   14 +-
     78 files changed, 8946 insertions(+), 3322 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/500-train-and-patch-modules; cat .sdlc/work/500-train-and-patch-modules/checks.md; ls .sdlc/work/500-train-and-patch-modules/build; ls .sdlc/work/500-train-and-patch-modules/reviews/*; git log --oneline -3
Exit: 0
Output:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    .sdlc/work/500-train-and-patch-modules/reviews/land-1:

    .sdlc/work/500-train-and-patch-modules/reviews/land-2:

    .sdlc/work/500-train-and-patch-modules/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md
    62446a27 Move `landing.py`'s train and patch-round code into modules of their own
    1aaa9884 Close 499-short-approval-questions
    0dc83ad4 Approval questions are short and plain, with the full terms one answer away

### Call 3

Command:
    wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/train.py; uv run --quiet --script plugins/factory/scripts/factory.py patch --help | head -8; uv run --quiet --script plugins/factory/scripts/factory.py train --help | head -8
Exit: 0
Output:
        3501 plugins/factory/scripts/landing.py
        2344 plugins/factory/scripts/train.py
        5845 total
    usage: factory.py patch [-h] [--words WORDS] id

    positional arguments:
      id

    options:
      -h, --help     show this help message and exit
      --words WORDS  the person's words in decisions.md (R1), if any
    usage: factory.py train [-h] [--begin NNN [NNN ...]]
                            [--by {auto,person,autopilot}] [--eject NNN] [--stop]
                            [--run] [--cancel] [--impact NNN=<part>]

    options:
      -h, --help            show this help message and exit
      --begin NNN [NNN ...]
                            start one over these changes

### Call 4

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_modules.py tests/test_patch_round.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 32%]
    ........................................................................ [ 64%]
    ........................................................................ [ 96%]
    .........                                                                [100%]
    225 passed in 156.60s (0:02:36)

### Call 5

Command:
    grep -c 'train\.py' AGENTS.md plugins/factory/README.md; grep -c 'patch_round\.py' AGENTS.md plugins/factory/README.md; grep -n 'scripts/landing.py\|scripts/train.py\|scripts/patch_round.py' docs/CONTRIBUTING.md; grep -n 'landing\.py' scripts/board.py scripts/factory_records.py scripts/retro.py; sed -n 1,40p plugins/factory/scripts/landing.py | grep -n 'train.py\|patch_round.py'
Exit: 75
Output:
    500-train-and-patch-modules: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 6

Command:
    grep -c 'train\.py' AGENTS.md plugins/factory/README.md; grep -c 'patch_round\.py' AGENTS.md plugins/factory/README.md; grep -n 'scripts/landing.py\|scripts/train.py\|scripts/patch_round.py' docs/CONTRIBUTING.md; grep -n 'landing\.py' scripts/board.py scripts/factory_records.py scripts/retro.py; sed -n 1,40p plugins/factory/scripts/landing.py | grep -n 'train.py\|patch_round.py'
Exit: 0
Output:
    AGENTS.md:3
    plugins/factory/README.md:1
    AGENTS.md:2
    plugins/factory/README.md:1
    313:| `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    314:| `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    315:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    9:rebase it stacks a change with) are `train.py`'s, and the patch round's commands and their own
    10:readers `patch_round.py`'s (500), each reached as `factory.train.<name>` and
    17:also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    36:`train.py`, whose loop runs `RUN_STEPS` and no other command. Of those steps, two run a host's

