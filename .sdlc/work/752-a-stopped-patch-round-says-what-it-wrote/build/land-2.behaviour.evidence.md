# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 371c6270-e3b9-4aaa-8fbc-8307b02ab86d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; D=.sdlc/work/752-a-stopped-patch-round-says-what-it-wrote; cat $D/intent.md; ls $D $D/build; cat $D/checks.md; git diff --stat efd51f550a200fefe8407ee95292c4cade575745...HEAD; cat $D/decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
     .../runs/step.md                                   |    6 +
     plugins/factory/README.md                          |    6 +-
     plugins/factory/scripts/factory.py                 |   38 +-
     plugins/factory/scripts/landing.py                 |   34 +-
     plugins/factory/scripts/patch_round.py             |   25 +-
     scripts/register_github.py                         |   18 +-
     scripts/run_records.py                             |   41 +-
     scripts/trackers/github.py                         |    6 +-
     tests/test_board.py                                |   33 +
     tests/test_land.py                                 |   88 +-
     tests/test_register_github.py                      |   19 +-
     46 files changed, 2811 insertions(+), 76 deletions(-)
    # Decisions

    - [x] D1 (builder round 1, default): Put a comment with no id last among comments of the same creation time, not last overall? Going ahead with last among its time unless told otherwise. → decided: the assumed default, confirmed when landin
      - OPTION: last among its time — keeps `view()`'s time-first order; only ties move
      - OPTION: last overall — what `_newest()` did before; moves `view()`'s order for an id-less comment much further
      - WHY: the intent's order is creation time first, and only GitHub's tie between equal times needs the id
      - REASON: spec
    - [x] D2 (builder round 1, finding): The Outcome's "`runs/costs.jsonl` is parsed in one place" isn't fully met. The board's and the factory's cost totals share `parse_costs()`, but `factory.cost_rows()` (rows for `purpose_of()`) still parse

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; git diff efd51f550a200fefe8407ee95292c4cade575745...HEAD -- tests/test_land.py | grep '^+def test\|^+.*def test'; cat .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote/build/land-2.gate.md | head -20; uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_register_github.py tests/test_board.py -k "stop or snapshot or cost or order or newest or aside or stray" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    Weighed: check 1070.2s here, land_remote 64.5s overhead, so remote
    Remote: land_remote
    Build: d16be914ded76c09
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 439.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
    bringing up nodes...
    bringing up nodes...

    ...............................................s................ss...... [ 51%]
    ...ss................................................................    [100%]
    136 passed, 5 skipped in 84.86s (0:01:24)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_register_github.py tests/test_board.py -k "ended_unfinished or no_snapshot or no_done_round or no_base_branch or stopped_notes or cost" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 1.76s

