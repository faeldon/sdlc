# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3375e570-7a93-403d-8ef8-49e75a88f0b7
Task: review

### Call 1

Command:
    cd .sdlc/work/729-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md decisions.md 2>/dev/null
Exit: 1
Output:
    Changed: f3a42ab603d7e706d21c640ccc2abc1c87e3529eb58ba316af0c9f1057301818
    Build: 270b4e3824139f0f
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 305.6s, ended 2026-12-30T15:53:38Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): A resumed train's landings count each change's signals only as the state kept them, which is none before a change lands, so after a crash those landings add no change risk. Going ahead with that unless t
      - OPTION: kept signals only — no new state, and no second `land-check` on changes already in a train; change risk is low for those landings
      - OPTION: keep the kinds at `train --begin` — the risk is exact after a crash; the worker has to hand its `land-check` result to the state before `train --run`
      - WHY: the intent asks for no new state beyond the cost figure, and it's only the crash path; the gap is in `notes.md`
    - [ ] D2 (builder round 1, default): `--cancel` on a crashed run ends it through `end_run()` as the Approach says, and that includes `hand_back()`'s `stage NNN test` for a held change whose last reading was `done`. Going ahead with that.
      - OPTION: keep `hand_back()` — the crashed run ends as a live one would, held finished changes ready for the person's landing; `--cancel` runs a stage move
      - OPTION: skip `hand_back()` on `--cancel` — `--cancel` runs no subprocess at all; such a change stays at `stage: build` until a later `--run`
      - WHY: a stage move starts, stops and lands nothing, and the Approach names `end_run()`

### Call 2

Command:
    cd .sdlc/work/729-*/ && cat build/round-1.md | head -60; cd ../../..; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo main)..HEAD | tail -15; git status --short | head
Exit: 0
Output:
    - **Loop wakes while a train runs** (`timed = parked`): all three mid-train cases failed with "the loop never cancelled the train".
    - **A budget's stop is no cancel** (`and not budget` removed): the `usd` and `hours` cases failed, the reason reading `cancelled by autopilot --cancel`.
    - **A proposed train is left under way** (cancel-with-proposal branch removed): its test failed, `['train','--stop']` having run.
    - **No re-read once spent** (`not stops` removed): its test failed with `'train' not in {...}`.
    - **A train there begins nothing** (`if there is None` set to `if True`): the moving tests and the standing-still test failed.
    - **Its own train runs its checks first** (the `accept_due` append skipped): the own-train test failed with `[['train','--run']] == [['accept','002'], ...]`.
    - **The end reason names the train** (`end_reason` branch disabled): the standing-still test failed, the reason reading `no candidate is left…`.
    - **A landed change is counted** (`landed_meanwhile` loop emptied): the crash test failed with `'train' not in`.
    - **`--cancel` ends a crashed run** (branch disabled): its test failed on `1 == 0`, the command refusing.
    - **The preview warns** (warning disabled): the preview test failed on its `any(...)` assertion.

     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/autopilot/SKILL.md
     M scripts/board.py
     M tests/test_autopilot.py
     M tests/test_modules.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/

### Call 3

Command:
    uv run --group dev pytest tests/test_autopilot.py tests/test_modules.py::test_the_bands_figures_are_autopilots -q -n 2 -k "landed or mid_train or cancel or train or preview or bands or cap" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 4.07s

