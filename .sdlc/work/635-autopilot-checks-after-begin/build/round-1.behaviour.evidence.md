# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b06f784d-d435-45e4-9c60-c733f8d19a0c
Task: review

### Call 1

Command:
    cd .sdlc/work/635-autopilot-checks-after-begin && ls -R . | head -50 && cat intent.md && cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Autopilot's checks are said to run after --begin

    635 R12: only an edit putting the old order back in the docs could fail it.

    ```sh
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, before its train" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): Should `moved_undo` appear on every `train --eject`, not only the new checks fault? Going ahead with every eject, unless told otherwise.
      - OPTION: every eject — it's exactly the `--stop` rule R7 asks for. A gate-faulted change `--begin` brought up now also shows the undo that `--stop` would have shown.
      - OPTION: only the checks fault — a narrower change to the output, but the two put-back paths would answer differently for the same change.
      - WHY: R7 asks for a single helper shared by `--stop` and `--eject` with the same rule, and that rule only offers the undo when it is safe.
      - REASON: spec

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/635-autopilot-checks-after-begin && sed -n 1,200p .sdlc/work/635-autopilot-checks-after-begin/spec.md | head -150; git status --short | head; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
    - For the person: on a host with acceptance checks, watch one autopilot run land a batch that has a far-behind change. Its train should reach that change's commit, with `land-accept.md` showing one `By: autopilot` attempt on the brought-up

     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/635-autopilot-checks-after-begin/
     docs/REFERENCE.md                    |   2 +-
     plugins/factory/README.md            |   9 +-
     plugins/factory/scripts/autopilot.py |  75 ++++++++----
     plugins/factory/scripts/factory.py   |   8 +-
     plugins/factory/scripts/landing.py   |   3 +-
     plugins/factory/scripts/train.py     |  88 ++++++++++----
     tests/test_autopilot.py              | 214 ++++++++++++++++++++++++++++-------
     tests/test_train.py                  | 116 +++++++++++++++++++
     8 files changed, 420 insertions(+), 95 deletions(-)

### Call 3

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest -q -n 2 tests/test_autopilot.py tests/test_train.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject or every_change_left or out_of_time or current_pass or couldnt_be_brought_up or unlisted_command" 2>&1 | tail -8
    for p in "autopilot's, before its train" "and autopilot before its" "autopilot's, after its train begins"; do echo "== $p"; for f in docs/REFERENCE.md plugins/factory/scripts/factory.py plugins/factory/README.md; do tr -s '[:space:]' ' ' < $f | grep -cF "$p" | sed "s|^|$f: |"; done; done
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'is checks still due before the commit'
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................................                               [100%]
    42 passed in 47.28s
    == autopilot's, before its train
    docs/REFERENCE.md: 0
    plugins/factory/scripts/factory.py: 0
    plugins/factory/README.md: 0
    == and autopilot before its
    docs/REFERENCE.md: 0
    plugins/factory/scripts/factory.py: 0
    plugins/factory/README.md: 0
    == autopilot's, after its train begins
    docs/REFERENCE.md: 1
    plugins/factory/scripts/factory.py: 0
    plugins/factory/README.md: 0
    1

### Call 4

Command:
    git diff plugins/factory/scripts/autopilot.py | grep -E '^[+-]' | head -150
Exit: 0
Stages: 0 0 0
Output:
    +        tree = Path(state["changes"][name]["worktree"])
    +        result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
    +        results.append(result)
    +        out = result["out"] or {}
    +        if _failed(result) or out.get("verdict") not in (None, "PASS"):
    +            held[name] = CHECKS_TIMED_OUT if out.get("timed_out") else CHECKS_FAILED
    +            failing.append(name)
    +    for name in failing:
    +        num = name.split("-")[0]
    +        eject = [part.format(num=num) for part in TRAIN_COMMANDS["eject"]]
    +        results.append(result := run_step(main, eject, main))
    +        if why := _failed(result):
    +            held[name] = f"train --eject {num}: {why}"
    +            return held[name]
    +    return None
    +
    +
    -        held[e["change"]] = f"ejected by the train: {e.get('reason')}"
    +        # A hold `land_batch()` gave before the run keeps its words (635 R3).
    +        held.setdefault(e["change"], f"ejected by the train: {e.get('reason')}")

