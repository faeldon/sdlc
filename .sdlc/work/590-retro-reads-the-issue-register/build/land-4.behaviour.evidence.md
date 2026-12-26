# Evidence: reviews/land-4/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b2b6042e-04d2-428f-b03a-1029a60b35e9
Task: land-review

### Call 1

Command:
    ls .sdlc/work/590-retro-reads-the-issue-register .sdlc/work/590-retro-reads-the-issue-register/build; cat .sdlc/work/590-retro-reads-the-issue-register/build/land-4.md | head -60; git diff --stat 1a4445b5fc96776ee81cc9c5f4ed5ed43af3c919...HEAD
Exit: 0
Output:
     AGENTS.md                                          |    8 +-
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   33 +-
     scripts/closing.py                                 |    8 +-
     scripts/register_github.py                         |  110 +
     scripts/retro.py                                   |  620 +-
     scripts/sdlc.py                                    |  105 +-
     scripts/trackers/github.py                         |   84 +-
     tests/conftest.py                                  |   44 +-
     tests/issue_history.py                             |   78 +
     tests/round_gate.py                                |    2 +
     tests/test_archive.py                              |  113 +
     tests/test_bugs.py                                 |  140 +
     tests/test_modules.py                              |    1 +
     tests/test_record_pull_request.py                  |   13 +-
     tests/test_register_github.py                      |  152 +
     tests/test_retro.py                                |  380 ++
     tests/test_retro_hosts.py                          |   20 +
     tests/test_stage_lifecycle.py                      |    2 +-
     82 files changed, 11676 insertions(+), 73 deletions(-)

### Call 2

Command:
    cat .sdlc/work/590-retro-reads-the-issue-register/intent.md; cat .sdlc/work/590-retro-reads-the-issue-register/checks.md
Exit: 0
Output:
    - ~~Does `_close_apart()`'s archive put the reason and stage on the issue in a readable shape?~~ Resolved: the reason is there, the stage and proposals aren't, so a `<!-- sdlc:dropped reached=… proposed=… -->` line is added; older drops rea
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the issue register's history

    R21: the docs say how the retrospective reads the register span by span, the drops through a pull
    request and the `Sdlc-Seeds` line; only an edit undoing that prose could fail it.

    ```sh
    ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref"
    ```

### Call 3

Command:
    head -30 .sdlc/work/590-retro-reads-the-issue-register/build/land-4.gate.md; for s in '**Where the register was.**' 'window splits into spans' 'reads the drops back from their closed GitHub issues' '`Sdlc-Seeds: <ids>` line' 'beside `Sdlc-Counted`' '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$s"; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF '`switched`, the date of the first commit in the window that put the register on issues'; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF 'reads a drop made through a pull request back from its closed issue'; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF 'drops through a pull request back from their issues'
Exit: 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    1
    1
    1
    1
    1
    1
    1
    1
    1

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_retro.py tests/test_register_github.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 97%]
    ............                                                             [100%]
    516 passed in 177.71s (0:02:57)

