# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 413df129-d4cd-447e-b65d-40cc30bab68f
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes; ls .sdlc/work/251-ship-rereview-reads-fixes .sdlc/work/251-ship-rereview-reads-fixes/build; git diff --stat 3aec10708cdb7e790628c8d7d46c95d3bf2f84f4...HEAD; cat .sdlc/work/251-ship-rereview-reads-fixes/intent.md
Exit: 0
Output:
      - `findings.md` is one of the named writes before a WAIT. It decides nothing, it is rewritten each run, and ids are kept across runs.
      - Never a stash (the stash stack is shared across worktrees), so the base of the last review can't be kept that way.
      - `sdlc.py ship --fixed --through` refuses when anything new was raised.
      - Every bash block still needs its exact `allowed-tools` rule.
      - Ship's skill keeps exactly one heading containing WAIT.

    ## Constraints

    - A fix round still runs the gate and still gets a fresh review. Only the review's scope gets narrower. A deep diff never lands with its fresh review silently missing, and the `Fresh review:` note line keeps its meaning.
    - The narrower scope can't let a fix's effect on paths no earlier round read go unreviewed.
    - Ending the loop stays the person's call. The new lead only changes what `yes` recommends. The other options (`fix all N first`, `edit the message`) stay available.
    - Any new record of rounds goes in a write ship already makes before its WAIT (`findings.md`, or the ship marker). It adds no new write.
    - No effect on the factory's landing or on autopilot.

    ## Open questions

    - Should N be 2 or 3, and fixed or a config key? The seed says "2 or 3".
    - Where are the round count and the base of the last review recorded? The diff under review is `git diff HEAD` in an uncommitted worktree, so "what changed since the last review" needs a snapshot taken without a stash and without a commit.
    - How are "the paths a round read" recorded, so the script, not the skill, decides when a full re-review is due?
    - In this mode, do ship's own four passes (correctness, contract, cost, context) also read only the fix diff, or does only the fresh reviewer's input narrow?

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes; cat .sdlc/work/251-ship-rereview-reads-fixes/spec.md | head -200; cat .sdlc/work/251-ship-rereview-reads-fixes/build/round-1.gate.md | head -20; ls .sdlc/work/251-ship-rereview-reads-fixes/checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 243fcdf5e33cebf0
    Exit: 0
    Seconds: 265.3
    Waited: 29.6
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: .sdlc/work/251-ship-rereview-reads-fixes/checks.md: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes; uv run --group dev pytest -q -n auto tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_skills.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    .......................................                                  [100%]
    615 passed in 20.28s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes; uv run --quiet --script scripts/sdlc.py preflight 251-ship-rereview-reads-fixes --fixes; echo "exit $?"
Exit: 0
Output:
    {
      "round": 1,
      "scope": "full",
      "why": "no review round is recorded (round 1, a stale one, or no --shipping)",
      "since": null,
      "paths": [],
      "new_paths": [],
      "answers": [],
      "diff": ""
    }
    exit 0

