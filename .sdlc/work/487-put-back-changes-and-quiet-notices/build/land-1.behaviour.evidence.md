# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7e504648-83bf-44b9-a889-efc58819ea5b
Task: land-review

### Call 1

Command:
    cd .sdlc/work/487-put-back-changes-and-quiet-notices && ls; cat intent.md | head -80; git diff --stat f458baca86c432570baede7bc1f96f49010af259...HEAD | tail -30
Exit: 0
Output:
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../runs/step.md                                   |    6 +
     docs/REFERENCE.md                                  |    5 +-
     plugins/factory/README.md                          |    5 +-
     plugins/factory/scripts/factory.py                 |   31 +-
     plugins/factory/scripts/landing.py                 |   15 +-
     scripts/board.py                                   |   11 +-
     scripts/factory_records.py                         |   33 +
     scripts/sdlc.py                                    |   32 +-
     skills/status/SKILL.md                             |    7 +-
     tests/test_board.py                                |   24 +
     tests/test_machine.py                              |   30 +
     tests/test_modules.py                              |   22 +
     tests/test_train.py                                |    8 +-
     tests/test_update.py                               |   21 +
     49 files changed, 2907 insertions(+), 18 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/487-put-back-changes-and-quiet-notices && git diff f458baca86c432570baede7bc1f96f49010af259...HEAD -- scripts plugins/factory/scripts tests/test_train.py | head -400; ls .sdlc/work/487-put-back-changes-and-quiet-notices/build; cat .sdlc/work/487-put-back-changes-and-quiet-notices/checks.md 2>/dev/null
Exit: 1
Output:
     # start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
     # 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    -# and the base's `factory.toml` read once a commit (388 R9, its notes.md), the bound that plus 10%.
    -# Still 142 with 407's cuts to the readings, so left as it was (407's notes.md, `## Bounds`).
    -STEP_GIT_BOUND = 156
    +# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    +# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    +# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    +# change that adds a git call to a landing step has room.
    +STEP_GIT_BOUND = 171


     # ---------------------------------------------------------------- a kept change at landing (311)
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    (eval):1: no matches found: .sdlc/work/487-put-back-changes-and-quiet-notices/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/487-put-back-changes-and-quiet-notices && git diff f458baca86c432570baede7bc1f96f49010af259...HEAD -- scripts/sdlc.py scripts/board.py scripts/updates.py tests/test_update.py | grep -n 'in_place\|nudge' | head -20; git diff f458baca86c432570baede7bc1f96f49010af259...HEAD --stat -- scripts
Exit: 0
Output:
    94:@@ -372,6 +372,27 @@ def test_in_place_is_never_told(
    112:+    assert sdlc.updates.update_nudge(host) is None
    119: def test_an_unreadable_git_is_read_in_place(tmp_path: Path, monkeypatch) -> None:
     scripts/board.py           | 11 ++++++++++-
     scripts/factory_records.py | 33 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py            | 32 +++++++++++++++++++++++++++++---
     3 files changed, 72 insertions(+), 4 deletions(-)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/487-put-back-changes-and-quiet-notices && uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_machine.py tests/test_modules.py tests/test_update.py -k "put_back or told or rules or in_place or clone or pinned or landed_tip" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 45.98s

