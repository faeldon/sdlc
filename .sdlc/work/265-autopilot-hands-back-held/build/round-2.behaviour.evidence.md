# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fc5c56eb-091c-4e44-9f29-bb36582b161f
Task: review

### Call 1

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/build/round-2.gate.md | head -20; git status --short; grep -n "held" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    667:AUTOPILOT_HELD_RE = re.compile(r"^- \S+ held: (.+?)\s*$", re.M)
    671:    """Why autopilot held change `folder`, each hold its record holds, oldest first."""
    790:    add("held", *[f"autopilot held it: {why}" for why in autopilot_holds(folder)])
    928:# What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    936:def held_text(folder: Path) -> str:
    946:    for line in held_text(folder).splitlines():
    962:    lines = held_text(folder).splitlines()
    1359:        held = folder / ENTRIES
    1360:        text = held_text(folder)
    1390:        held.write_text(text, encoding="utf-8", newline="\n")
    1785:    # Autopilot's landings are held to the same rule as a batch that passed itself (216): no one
    2804:        held = factory._try_lock(fd)
    2806:            yield held
    2808:            if held:
    2816:    with run_lock(root) as held:
    2817:        return not held
    2833:    with run_lock(main) as held:
    2834:        if not held:
    2843:    lock = str(where / TRAIN_RUN_LOCK) if where else "held"
    2988:# 2026-11-18-69): an agent, a gate or a close lives on as an orphan. The run lock is held on the

### Call 2

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/checks.md; git diff main --stat 2>/dev/null | tail -15
Exit: 0
Output:
    [31m[bat error][0m: '.sdlc/work/265-autopilot-hands-back-held/checks.md': No such file or directory (os error 2)
     tests/test_inbox.py                                |    8 -
     tests/test_land.py                                 |  632 +-----
     tests/test_metrics.py                              |   21 +-
     tests/test_modules.py                              |    3 -
     tests/test_next_up.py                              |   70 -
     tests/test_nits.py                                 |   24 -
     tests/test_prompts.py                              |  139 --
     tests/test_records_ledger.py                       |    5 +-
     tests/test_retro.py                                |    4 +-
     tests/test_sdlc.py                                 |    9 +-
     tests/test_skills.py                               |   72 +-
     tests/test_train.py                                |  379 +---
     tests/test_update.py                               |   15 -
     tests/train_driver.py                              |   22 +-
     88 files changed, 1515 insertions(+), 6944 deletions(-)

### Call 3

Command:
    sed -n 660,690p plugins/factory/scripts/landing.py; grep -n "ESCALATE\|held_ready\|handed_back\|autopilot_holds\|\"held\"" tests/test_autopilot.py | head -30; git diff HEAD -- plugins/factory/scripts/autopilot.py | head -80
Exit: 0
Output:
    +        intent = tree / factory.work_rel(tree) / name / "intent.md"
    +        if not intent.is_file():
    +            continue
    +        if factory.frontmatter(intent.read_text(encoding="utf-8")).get("stage") != "build":
    +            continue
    +        result = run_step(main, commands("finish", num=name.split("-")[0])[0], tree)
    +        if why := _failed(result):
    +            note(main, state, name, f"not handed back at stage: test: {why}")
    +        else:
    +            note(main, state, name, "handed back at stage: test, held for your landing")
    +
    +
     def end_run(main: Path, state: dict) -> int:
         where = factory._slot_dir(main)
         if where:
             (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
    +    hand_back(main, state)
         state["ended"] = {"at": _stamp(), "reason": end_reason(state)}
         if isinstance(state.get("register"), dict):
             state["register"]["end"] = register_ids(main)

### Call 4

Command:
    sed -n 1405,1421p tests/test_autopilot.py; grep -n "def note" -A14 plugins/factory/scripts/autopilot.py | head -30; uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or held_escalate or held_ready" 2>&1 | tail -5
Exit: 0
Output:
    1361:def note(main: Path, state: dict, name: str, line: str) -> None:
    1362-    """A line in the change's `runs/autopilot.md`, committed with it: each call and hold."""
    1363-    mine = state["changes"][name]
    1364-    tree = Path(mine["worktree"])
    1365-    folder = tree / factory.work_rel(tree) / name
    1366-    if not folder.is_dir():
    1367-        return
    1368-    path = folder / "runs" / "autopilot.md"
    1369-    path.parent.mkdir(parents=True, exist_ok=True)
    1370-    if not path.is_file():
    1371-        path.write_text(
    1372-            "# Autopilot\n\n> What autopilot did in this change, its calls never the person's. "
    1373-            f"Run {state['id']}.\n\n", encoding="utf-8", newline="\n",
    1374-        )  # fmt: skip
    1375-    with path.open("a", encoding="utf-8", newline="\n") as f:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 101 deselected in 33.21s

