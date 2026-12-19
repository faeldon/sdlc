# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac058f6d-1dc5-460e-8384-a12a570cd6ab
Task: review

### Call 1

Command:
    cd .sdlc/work/470-landing-track-slow-gate-and-train && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -100; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 372.8
    Waited: 221.6
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/470-landing-track-slow-gate-and-train && git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15; grep -n "slow gate\|\"build\"" scripts/board.py scripts/factory_records.py | head -20
Exit: 0
Output:
    scripts/board.py:93:TRACK = ("build", "gate", "review", "arbitrate", "rework", "approve")
    scripts/board.py:95:    "build": 0, "gate": 1, "fix": 1, "parked": 1, "review": 2, "arbitrate": 3, "rework": 4,
    scripts/board.py:108:# waiting its turn in one, a mend at the review, and the slow gate (`build`, 470) at the gate's,
    scripts/board.py:115:    "gate": 2, "build": 2, "recheck": 3, "review": 4, "mend": 4, "arbitrate": 5, "close": 6,
    scripts/board.py:119:    "build": "slow gate",
    scripts/board.py:132:LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "build", "recheck", "close")
    scripts/board.py:546:            if rec["stage"] == "build"
    scripts/board.py:562:            if rec["stage"] == "build"
    scripts/board.py:571:        if entry["progress"] and entry["progress"]["kind"] == "build":
    scripts/board.py:878:        (folder / sdlc.factory_records.STOPPED).is_file() and entry["stage"] == "build"
    scripts/board.py:905:        rec = {**blank, "step": "build", "round": 1, "at": mtime}
    scripts/board.py:955:        "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
    scripts/board.py:1016:        name = "build" if (mend["round"] or 1) <= 1 else "rework"
    scripts/board.py:1025:        "kind": "build", "steps": steps, "round": mend["round"], "limit": None, "step": "mend",
    scripts/board.py:1214:            out["rework" if built else "build"].append(seconds)
    scripts/board.py:1269:        if stage == "build"
    scripts/board.py:1324:    if ids and stage == "build":
    scripts/board.py:1350:    if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
    scripts/board.py:1379:    if stage == "build":
    scripts/factory_records.py:210:    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    +        return
    +    state = named[0]
    +    live = train_live(state)
    +    for other in live[: live.index(folder.name)]:
    +        where = state["changes"][other].get("worktree")
    +        if not where or not _stacked(state, other):
    +            continue
    +        mine = Path(where) / factory.work_rel(Path(where)) / other
    +        try:
    +            old = factory.read_land_step((mine / factory.LAND_STEP).read_text(encoding="utf-8"))
    +        except OSError:
    +            old = None
    +        if not mine.is_dir() or (old and old["step"] in ("stop", "eject")):
    +            continue
    +        factory._record_land(root, mine, step)
    +
    +
     def _ungated(main: Path, base: str) -> str | None:
         """Why the train gates nothing, or None while the base branch names a `[commands] check`
         (217 R6): read from the base branch each time, never stored in the train's state."""

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_train.py -k "build or slow or prefix or bisect or below or lower" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 60.40s (0:01:00)

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_board.py tests/test_modules.py -k "land or slow or pinned or record or copies" 2>&1 | tail -5
Exit: 0
Output:
    .....ss....................ss.........ss.....s.........ss..............s [ 36%]
    s...........................sss......................................... [ 73%]
    ...................................................                      [100%]
    181 passed, 14 skipped in 22.12s

