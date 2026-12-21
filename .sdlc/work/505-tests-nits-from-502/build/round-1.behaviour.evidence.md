# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4577b804-bb50-437a-9aa9-09d68f83aafa
Task: review

### Call 1

Command:
    cd .sdlc/work/505-tests-nits-from-502 && ls && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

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
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    6905e334 Release 2.1.0
    5acc8ef1 Close 503-remove-older-deploy-shim
    1171e604 Remove the older-deploy-record shim

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/505-tests-nits-from-502 && git status --short | head; git diff --stat HEAD~0; git log --oneline -3; git diff main --stat | tail -8
Exit: 0
Output:
     M tests/test_indicators.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/505-tests-nits-from-502/
     tests/test_factory_depth.py |  3 +++
     tests/test_factory_seed.py  |  9 ++++++-
     tests/test_indicators.py    | 59 +++++++++++++++++++++++++++++++++++++++++++++
     tests/test_train.py         | 39 +++++++++++++++++++++++++++---
     tests/train_driver.py       |  7 +-----
     5 files changed, 106 insertions(+), 11 deletions(-)
    6905e334 Release 2.1.0
    5acc8ef1 Close 503-remove-older-deploy-shim
    1171e604 Remove the older-deploy-record shim
     .sdlc/work/inbox.md         | 10 --------
     tests/test_factory_depth.py |  3 +++
     tests/test_factory_seed.py  |  9 ++++++-
     tests/test_indicators.py    | 59 +++++++++++++++++++++++++++++++++++++++++++++
     tests/test_train.py         | 39 +++++++++++++++++++++++++++---
     tests/train_driver.py       |  7 +-----
     6 files changed, 106 insertions(+), 21 deletions(-)

### Call 3

Command:
    git diff
Exit: 0
Output:
     from factory_helpers import _recorded

    -# Every `next` a reading names that the driver takes, `done` and `stop` included.
    -DRIVER_STEPS = frozenset(
    -    {"commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    -     "arbitrate", "mend", "reask", "close", "stop", "done"}
    -)  # fmt: skip
    -

     def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
         capsys.readouterr()
    @@ -190,6 +184,7 @@ def drive_train(
                     else:
                         reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                         reply.write_text(verdict(factory, role), encoding="utf-8")
    +                    _recorded(reply)
                     with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                         f.write(f"{role} land-{n} reask\n")
             elif nxt == "close":

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_indicators.py tests/test_train.py tests/test_factory_seed.py tests/test_factory_depth.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........s............................................................... [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    ........................................................................ [100%]
    575 passed, 1 skipped in 320.20s (0:05:20)

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py -k "landing_reask_with_no_mend or takes_every_step" -rs 2>&1 | tail -5; grep -n "_docs_round_can" tests/*.py plugins/factory/scripts/*.py | head
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 312 deselected in 33.27s
    tests/test_factory_depth.py:941:    assert factory._docs_round_can(out), "a light run could take its docs round here"
    plugins/factory/scripts/factory.py:2088:def _docs_round_can(start: dict) -> bool:
    plugins/factory/scripts/factory.py:2147:    names the docs round only where one can run (`_docs_round_can()`); the
    plugins/factory/scripts/factory.py:2212:            if _docs_round_can(start)
    plugins/factory/scripts/factory.py:2247:    docs round is named where the question names it (`_docs_round_can()`), with a `sensitive`
    plugins/factory/scripts/factory.py:2259:        f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "

## Run 2

Session: 55717a60-42ea-4e4a-885b-25847cce80b9
Task: mend
Replaced: dc58401475b2cf36

### Call 1

Command:
    cd .sdlc/work/505-tests-nits-from-502 && ls . build reviews 2>/dev/null; cat intent.md | head -80; git -C ../../.. diff --stat $(git -C ../../.. merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    - `tests/test_indicators.py` has a unit test for each of the four functions. Each covers its
      threshold or edge, for example three changes within seven days for `repeat_runs` and the
      `least` length for `rework_chains`, so a wrong bound fails.
    - `./check.sh` passes, and no production code changes.

    ## Adds or removes

    The change adds tests and removes the hand-kept `DRIVER_STEPS` list where the driver's own
    branches can replace it. Nothing is added to `scripts/` or `plugins/`.

    ## Affected

    `tests/train_driver.py`, `tests/test_train.py`, `tests/test_factory_seed.py`,
    `tests/test_factory_depth.py` and `tests/test_indicators.py`. The only readers are the gate, CI
    and the next person to change these functions. No host sees any of it. It waits on no open
    change. 504 also edits `tests/test_supervisor.py`, which this change doesn't touch.

    ## Constraints

    - Every test still passes on its own and under `-n auto --dist worksteal`, and anything marked

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/505-tests-nits-from-502 && git status --short | head -20; git diff --stat HEAD~1 2>/dev/null | tail -8; grep -n "DRIVER_STEPS" -r tests plugins scripts | head; ls .sdlc/work/505-tests-nits-from-502/checks.md 2>&1 | tail -1; head -20 .sdlc/work/505-tests-nits-from-502/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 00ca3872ed170bfbf2e44653de751de5d7e8c7e9
    Changed: 096c8c8e1aa7bbfafe4411ac6fe86663f4c898aa7f83acee0f4f68ffde9da3dc
    Build: 94f6b3228e12e0ea
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 404.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent

### Call 3

Command:
    git diff -- tests/test_train.py tests/train_driver.py tests/test_factory_seed.py tests/test_factory_depth.py
Exit: 0
Output:
     from factory_helpers import _recorded

    -# Every `next` a reading names that the driver takes, `done` and `stop` included.
    -DRIVER_STEPS = frozenset(
    -    {"commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    -     "arbitrate", "mend", "reask", "close", "stop", "done"}
    -)  # fmt: skip
    -

     def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
         capsys.readouterr()
    @@ -190,6 +184,7 @@ def drive_train(
                     else:
                         reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                         reply.write_text(verdict(factory, role), encoding="utf-8")
    +                    _recorded(reply)
                     with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                         f.write(f"{role} land-{n} reask\n")
             elif nxt == "close":

### Call 4

Command:
    git diff -- tests/test_indicators.py
Exit: 0
Output:
    +    units = [
    +        ("Ship > - **Run the gate**", "- **Run the gate** before the review."),
    +        ("Ship > a paragraph", "Prose."),
    +        ("Ship > - **Ask once** (2)", "- **Ask once** again."),
    +        ("Ship > - **not a lead** trailing", "text"),
    +    ]
    +    assert indicators.bullet_leads(units) == ["Run the gate", "Ask once"]
    +
    +
    +def test_prompt_keys_names_each_prompt_by_its_block() -> None:
    +    """Each prompt line once, named by its block's key; a block with none is left out."""
    +    prompt = re.compile(r"^<[^>]", re.M)
    +    units = [
    +        ("Process > Tests", "<how you test>\n<what you run>"),
    +        ("Process > Review", "Each change is reviewed."),
    +        ("Process > Ship", "Ship it.\n<when it ships>"),
    +    ]
    +    assert indicators.prompt_keys(units, prompt) == [
    +        "Process > Tests", "Process > Tests", "Process > Ship",
    +    ]  # fmt: skip

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_indicators.py tests/test_train.py tests/test_factory_seed.py tests/test_factory_depth.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........s............................................................... [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    ........................................................................ [100%]
    575 passed, 1 skipped in 322.21s (0:05:22)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py -k "landing_reask_with_no_mend or takes_every_step" -rs
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 312 deselected in 4.16s

### Call 7

Command:
    grep -n "_docs_round_can" tests/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    tests/test_factory_depth.py:941:    assert factory._docs_round_can(out), "a light run could take its docs round here"
    plugins/factory/scripts/factory.py:2088:def _docs_round_can(start: dict) -> bool:
    plugins/factory/scripts/factory.py:2147:    names the docs round only where one can run (`_docs_round_can()`); the
    plugins/factory/scripts/factory.py:2212:            if _docs_round_can(start)
    plugins/factory/scripts/factory.py:2247:    docs round is named where the question names it (`_docs_round_can()`), with a `sensitive`
    plugins/factory/scripts/factory.py:2259:        f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "

