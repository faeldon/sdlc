# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 42dfd4b6-90c7-43f5-926e-c34946a63863
Task: review

### Call 1

Command:
    ls -R .sdlc/work/291-hold-until-dependencies-land && git log --oneline -5 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    step.md
    65a6a712 Close 289-landing-lands-first-time
    ee8f1adb A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap
    cdc9589c Close 290-spurious-stops-by-cause
    e1a81d34 The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes
    e169b0aa File 2026-12-07-16
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_seed.py
     M tests/test_modules.py
     M tests/test_sdlc.py
    ?? .sdlc/work/291-hold-until-dependencies-land/
    ?? tests/test_factory.py

### Call 2

Command:
    ls .sdlc/work/291-hold-until-dependencies-land; git diff HEAD -- scripts plugins docs
Exit: 0
Output:
    -  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    +  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold<br/>builder, reviewers, arbiter and approver in rounds"]
       fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
       build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]
       build --> test["stage: test<br/>the gate: the host's check; the hand gate: sdlc.py gate"]
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 05cdc720..c6cf3ad1 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -857,7 +857,12 @@ any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own
     its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
     how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
     spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    -takes its place, or `seed --discard` removes the folder. A
    +takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    +open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    +290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    +(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    ...
    </persisted-output>

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    .......................                                                  [100%]
    1362 passed, 29 skipped in 69.65s (0:01:09)

### Call 4

Command:
    grep -n "hold" plugins/factory/skills/build/SKILL.md | head -30; grep -n "def cmd_hold" -A70 plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    5916-    if held_text != text:
    5917-        intent.write_text(held_text, encoding="utf-8", newline="\n")
    5918-    record = folder / HELD
    5919-    if held(folder) != ids:
    5920-        record.parent.mkdir(parents=True, exist_ok=True)
    5921-        stamp = _stamp_of(_clock())
    5922-        record.write_text(f"HELD: {', '.join(ids)}\nSINCE: {stamp}\n", encoding="utf-8",
    5923-                          newline="\n")  # fmt: skip
    5924-    out.update(depends_on=ids, held=record.relative_to(root).as_posix())
    5925-    return emit(out)
    5926-
    5927-
    5928-@command(
    5929-    "hold",
    5930-    "hold a change until what it waits on lands: its depends_on:, and no agent",
    5931-    arg("id"),
    5932-    arg("--on", required=True, help="the changes it waits on, by number: 288,290"),
    5933-)
    5934-def cli_hold(root: Path, args) -> int:
    5935-    return cmd_hold(root, args.id, args.on)

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py hold 291 --on 999; echo "exit $?"; git status --short | head -3
Exit: 0
Output:
    {
      "change": "291-hold-until-dependencies-land",
      "refusals": [
        "a hold is for tier 1 at stage: plan or tier 2 at stage: design or tier 2 at stage: plan, before any builder; 291-hold-until-dependencies-land is tier 2 at stage: build"
      ]
    }
    exit 1
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md

