# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e1f96668-956b-4d53-b732-5f49bd116bf3
Task: review

### Call 1

Command:
    ls .sdlc/work/846-cards-follow-the-work .sdlc/work/846-cards-follow-the-work/build; cat .sdlc/work/846-cards-follow-the-work/intent.md; cat .sdlc/work/846-cards-follow-the-work/checks.md; cat .sdlc/work/846-cards-follow-the-work/build/round-1.gate.md | head -30; git diff --stat 6f0c7ab54326841b0113a7e41b938389d233286f
Exit: 0
Output:
     docs/REFERENCE.md                     |  43 +++++---
     plugins/factory/README.md             |   6 +-
     plugins/factory/scripts/factory.py    |  88 +++++++++------
     plugins/factory/scripts/landing.py    |   5 +-
     scripts/board.html                    |  12 ++-
     scripts/board.py                      |  60 ++++++++---
     scripts/run_records.py                |  45 +++++++-
     scripts/sdlc.py                       | 139 +++++++++++++++++-------
     skills/status/SKILL.md                |  11 +-
     tests/fixtures/board/changes/inbox.md |   5 +
     tests/test_board.py                   | 198 ++++++++++++++++++++++++++++++----
     tests/test_board_browser.py           |   5 +-
     tests/test_factory_seed.py            | 125 +++++++++++++++++++++
     tests/test_land.py                    |  54 +++++++++-
     tests/test_land_checks.py             |  34 +++++-
     tests/test_next_up.py                 |   6 +-
     tests/test_patch_lifecycle.py         |  31 ++++++
     tests/test_stage_lifecycle.py         |   6 ++
     tests/test_status.py                  |  83 ++++++++++++++
     19 files changed, 822 insertions(+), 134 deletions(-)

### Call 2

Command:
    grep -n -iE 'built +and +checked|nothing committed|lasts only|whatever its patch|Fixed in patch|left the register|put-back change' docs/REFERENCE.md skills/status/SKILL.md | head -20; grep -n 'PATCH-ROUNDS' plugins/factory/README.md | head; grep -n 'left the register\|goneLine' scripts/board.html; grep -n -A12 '^## Approach\|End to end\|## Verif' .sdlc/work/846-cards-follow-the-work/spec.md | head -40
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:2255:(`<id> left the register`, `<id> taken by <change>`), the group no longer holds it, and once its
    skills/status/SKILL.md:66:for one with a pull request), and a factory landing in flight. A put-back change with a patch round
    1636:                                patch rounds before it (PATCH-ROUNDS: <k>) and why, for the
    1207:// A seed that has left the register, or that an open change takes, no longer counts as the
    1209:function goneLine(g) {
    1211:  line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;
    1224:    (d.gone || []).map(goneLine),
    340:## Verification
    341-
    342-- `./check.sh` exits 0: ruff and the format check clean, the static tests passing, the suite's
    343-  summary line showing no failures and no errors, and both validates passing.
    344-- `uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_board.py
    345-  tests/test_status.py tests/test_factory_seed.py tests/test_land.py tests/test_land_checks.py`
    346-  passes. That includes the new cases for R1–R8 and R10–R14, and R6's in-flight test in both
    347-  files.
    348-- `uv run --quiet --script scripts/sdlc.py vet --strict` in the change's worktree prints
    349-  `Problems: 0`.
    350-- The landing reruns the two `checks.md` sections through `factory.py accept`, and both exit 0:
    351-  *The docs name the fixed landing and gone seeds*, and *The seed card names its gone seeds*.
    352-- For the person, optionally, in a scratch repo:

### Call 3

Command:
    sed -n 2040,2075p docs/REFERENCE.md; sed -n 2253,2257p docs/REFERENCE.md; sed -n 64,68p skills/status/SKILL.md; sed -n 352,370p .sdlc/work/846-cards-follow-the-work/spec.md
Exit: 0
Output:
    patching it, in patch round <k>: wait for it …`: say it as the wait it is, never as a landing to
    - For the person, optionally, in a scratch repo:
      - follow each entry's steps (stop a landing, then `/sdlc-factory:build NNN`; run `factory.py seed
        <id>`, then retire `<id>`), and look at `/sdlc:status` and the board while the round runs and
        again once it is done;
      - separately, look at a change while a train patches it, where it should stay under Landing.

      Nothing here needs a paid run or a remote gate (*Checks only a person runs*).

    ## Boundaries

    - **Always:**
      - A stop is cleared only by a patch round numbered above the count it recorded, and never while
        a landing is in flight.
      - When the order is unknown, the change shows under Needs you. When the register can't be read,
        every draft card is kept.
      - Old records keep reading.
    - **Ask first:** any change to what a landing takes, refuses or asks, or to the ask record's lines.
      Either would be its own decision.
    - **Never:**

### Call 4

Command:
    git diff 6f0c7ab -- tests/test_status.py | head -120
Exit: 0
Stages: 0 0
Output:
    +    by_cell = {cell: change[:3] for change, cell in made.items()}
    +    done = by_cell[("put_back", "done")]
    +    assert placed[done] == ("Ready", f"/sdlc-factory:land {done}"), placed[done]
    +    running = by_cell[("put_back", "running")]
    +    head, way = placed[running]
    +    assert head == "Building" and way.startswith("the factory is patching it, in patch round 1"), (
    +        placed[running]
    +    )
    +    assert land_fix_cells.CELLS[("put_back", "done")][0] == "ready"
    +
    +
    +def test_status_keeps_a_landing_in_flight_under_landing(cells, capsys, monkeypatch) -> None:
    +    """846 R6: a change a live train is landing, its own round running or done and not yet amended,
    +    prints under Landing in `status` too."""
    +    root, made = cells
    +    placed = _placed(_status(root, capsys, monkeypatch))
    +    flying = [c[:3] for c, (kind, _) in made.items() if kind == "in_flight"]
    +    assert len(flying) == 2
    +    for ident in flying:
    +        assert placed[ident][0] == "Landing", placed[ident]

### Call 5

Command:
    timeout 600 uv run --group dev pytest -q -p no:cacheprovider tests/test_status.py -k "fix_after_a_stop or put_back_change_fixed or landing_in_flight" 2>&1 | tail -5; timeout 600 uv run --group dev pytest -q tests/test_factory_seed.py tests/test_patch_lifecycle.py 2>&1 | tail -4; git status --short | head
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 23 deselected in 2.41s
    ........................................................................ [ 45%]
    ........................................................................ [ 90%]
    ...............                                                          [100%]
    159 passed in 42.60s
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/fixtures/board/changes/inbox.md

### Call 6

Command:
    timeout 800 uv run --group dev pytest -q tests/test_board.py -k "gone or draft or stop or patch or fix" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    .............s......sss..................ss...s.s.....sss..s..s.....ssss [ 39%]
    sssss..s.....s.s.....sss..s..ss.........ss.............................. [ 79%]
    .....................................                                    [100%]
    148 passed, 33 skipped, 640 deselected in 11.76s

