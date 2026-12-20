# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 089a6e4c-2aeb-4d6d-a341-3eb987ded4cf
Task: review

### Call 1

Command:
    cd .sdlc/work/487-put-back-changes-and-quiet-notices && ls && cat intent.md && ls build; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 1
Output:
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 402.9
    Waited: 322.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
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
    cat: checks.md: No such file or directory

### Call 2

Command:
    cd .sdlc/work/487-put-back-changes-and-quiet-notices && cat build/round-1.md | head -60; cd ../../..; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    ```
    $ uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests && uv run --group dev pytest -q tests/test_modules.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing test
    $ uv run --group dev pytest -q tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_modules.py::test_landed_tip_is_the_factorys tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version tests/test_
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 487
    ```
     docs/REFERENCE.md                  |  5 ++++-
     plugins/factory/README.md          |  5 +++--
     plugins/factory/scripts/factory.py | 31 +++++++++++++++++++++++++++++--
     plugins/factory/scripts/landing.py | 15 ++++++++++++---
     scripts/board.py                   | 11 ++++++++++-
     scripts/factory_records.py         | 33 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                    | 32 +++++++++++++++++++++++++++++---
     skills/status/SKILL.md             |  7 ++++---
     tests/test_board.py                | 24 ++++++++++++++++++++++++
     tests/test_machine.py              | 30 ++++++++++++++++++++++++++++++
     tests/test_modules.py              | 22 ++++++++++++++++++++++
     tests/test_train.py                |  8 +++++---
     tests/test_update.py               | 21 +++++++++++++++++++++
     13 files changed, 226 insertions(+), 18 deletions(-)

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_modules.py::test_landed_tip_is_the_factorys tests/test_machine.py::test_agent_says_a_newer_claude_once_per_version tests/test_update.py::test_a_clone_beside_an_older_install_is_never_told tests/test_train.py::test_a_green_train_of_three_gates_once 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 9.46s

### Call 4

Command:
    grep -n "STEP_GIT_BOUND" -B4 tests/test_train.py | head -30
Exit: 0
Output:
    1284-
    1285-    310 R2: the plain readings of the train, driven to `done`, start no more git calls than
    1286-    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    1287-    `land`, `gate --land` and `land --close` start in process over it stay within
    1288:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    --
    1310-    readings = drive_train(factory, root, capsys, strict=True)
    1311-    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    1312-    read = sum(end - start for start, end in spans)
    1313-    assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    1314:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    --
    5695-# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    5696-# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    5697-# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    5698-# change that adds a git call to a landing step has room.
    5699:STEP_GIT_BOUND = 171

