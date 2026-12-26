# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f0853a5d-7152-47a2-ae2c-e57017d22f2d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/583-left-out-at-begin-needs-you; ls .sdlc/work/583-left-out-at-begin-needs-you/ .sdlc/work/583-left-out-at-begin-needs-you/build; cat .sdlc/work/583-left-out-at-begin-needs-you/intent.md | head -80; git diff 8161cd11f3b4225f9272ec3ecb7d1a970de64f27...HEAD --stat
Exit: 0
Output:
     .../583-left-out-at-begin-needs-you/runs/owed.md   |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../583-left-out-at-begin-needs-you/runs/step.md   |    6 +
     docs/REFERENCE.md                                  |    5 +-
     plugins/factory/README.md                          |    7 +-
     plugins/factory/scripts/factory.py                 |   15 +-
     plugins/factory/scripts/train.py                   |   24 +
     scripts/run_records.py                             |    3 +
     scripts/sdlc.py                                    |   36 +-
     tests/test_board.py                                |   31 +
     tests/test_land.py                                 |   42 +
     tests/test_sdlc.py                                 |   20 +
     46 files changed, 2028 insertions(+), 23 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/583-left-out-at-begin-needs-you; sed -n 80,113p .sdlc/work/583-left-out-at-begin-needs-you/intent.md; cat .sdlc/work/583-left-out-at-begin-needs-you/build/land-1.md .sdlc/work/583-left-out-at-begin-needs-you/build/land-1.gate.md; ls .sdlc/work/583-left-out-at-begin-needs-you/checks.md; git diff 8161cd11f3b4225f9272ec3ecb7d1a970de64f27...HEAD -- plugins scripts
Exit: 0
Output:
    +    (`refs`, `run_records.reading()`) is ticked (471); a Tier 2 at `plan` whose `spec.md` is
    +    written but whose stage never moved, its approval; and last, at `test` for either decision
    +    (456 R5): a stopped patch round (`patch`,
         `run_records.patch_reading()`), `patch round <k> stopped: <why>`, and, while no patch round
         runs, the answers the build doesn't follow (`unbuilt`), `build answers D<n>, …`. An open
         finding is never a need (479 R1): it asks nothing, and the landing lists it for the yes."""
    @@ -8879,7 +8880,12 @@ def needs_of(rec: dict) -> list[str]:
             # Ship has it: whose turn it is is ship's, but for the question it asks the person.
             return needs + (["answer ship's question"] if ship.get("step") == "asking" else [])
         if stage in ("test", "shipped") and (stop := rec.get("land_stop")):
    -        needs.append(f"landing stopped at {stop.get('after') or 'a step'}")
    +        said = f"landing stopped at {stop.get('after') or 'a step'}"
    +        # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
    +        # without a comma, which `status` joins needs with (583).
    +        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
    +            said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
    +        needs.append(said)
         elif stage in ("test", "shipped") and rec.get("loop_idle"):
             needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
         if stage in ("shipped", "dropped"):

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/583-left-out-at-begin-needs-you; cat .sdlc/work/583-left-out-at-begin-needs-you/decision.md .sdlc/work/583-left-out-at-begin-needs-you/decisions.md; git diff 8161cd11f3b4225f9272ec3ecb7d1a970de64f27...HEAD -- tests | grep '^+def test'; grep -n "rebase and ship again" scripts/*.py | head
Exit: 0
Output:
    - Published interface: the `runs/land-step.md` shape. It is extended with `AFTER: begin` and not redefined, as the intent's Contracts name it.

    - IMPACT: patch — a change the train leaves out now shows under Needs you with its reason, and nobody holding the previous release has to do anything differently.

    - UNDONE: A conflict's reason from `fresh_branch()` already ends `for the person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve`, so begin's problem for a conflict repeats its way on. 580 keeps a conflict in the train, aft
    - UNDONE: The board's next step for any landing stop reads `fix what it names, then /sdlc-factory:land NNN, or /sdlc:close NNN by hand` (shipped). For begin's stop the close by hand is no way on, as the branch is behind the base. The need i
    # Decisions

    - [x] D1 (builder round 1, default): The record says `AFTER: begin`, not `train --begin` as the intent words it. Going ahead with `begin` unless told otherwise. OPTION: `begin`: the existing `AFTER_RE` (`[a-z]+`) already reads it, so the re
      - WHY: the intent says the `runs/land-step.md` shape is extended, never redefined
    - [x] D2 (builder round 1, default): Only begin's stop is worded from its problem; every other stop keeps `landing stopped at <step>`. Going ahead unless told otherwise. OPTION: begin's stop only: other stops already have a step to fix and
      - OPTION: begin's stop only — no existing board, status or lifecycle test changes, and the Outcome only requires begin's need. Other stops keep the shorter `landing stopped at <step>`.
      - OPTION: every stop that names a problem — matches the Approach's literal wording and makes every need self-explanatory. It makes every need longer and would change about ten existing board, status and lifecycle tests.
      - OPTION: send it back to rebuild as a separate change for the other stops — keeps this change small, at the cost of a second change.
      - WHY: other stops already name a step to fix and rerun, and the board shows their problems. Begin's stop names no step, so only its need has to say why.
      - WHY: other stops already name their step; begin's stop doesn't, so its need has to say why
    +def test_a_change_left_out_at_begin_needs_you(repo, monkeypatch, capsys, stage) -> None:
    +def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    +def test_a_stop_at_begin_names_its_way_on() -> None:
    scripts/sdlc.py:15968:        mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/583-left-out-at-begin-needs-you; uv run --group dev pytest -q -n 0 -p no:cacheprovider tests/test_land.py tests/test_board.py tests/test_sdlc.py -k "left_out or begin_stop or begin" 2>&1 | tail -8
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 1435 deselected in 4.54s

