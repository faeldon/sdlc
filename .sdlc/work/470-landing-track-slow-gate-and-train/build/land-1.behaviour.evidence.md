# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5411acf3-142c-4da4-81ba-817c2cc6f2cb
Task: land-review

### Call 1

Command:
    cd .sdlc/work/470-landing-track-slow-gate-and-train && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git diff --stat e03dbbe890dcea770a96667a794bce5aeb5f6273...HEAD
Exit: 0
Output:
     .../runs/machine-waits.jsonl                       |  43 ++
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/reviewer-ui.sessions                      |   1 +
     .../runs/reviewer-ux.sessions                      |   1 +
     .../runs/session-start.jsonl                       |   9 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   5 +-
     plugins/factory/scripts/factory.py                 |  13 +-
     plugins/factory/scripts/landing.py                 |  31 +
     scripts/board.py                                   |   8 +-
     scripts/factory_records.py                         |   2 +-
     tests/test_board.py                                |   5 +-
     tests/test_modules.py                              |   1 +
     tests/test_train.py                                |  64 ++
     41 files changed, 1639 insertions(+), 12 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/470-landing-track-slow-gate-and-train && git diff e03dbbe890dcea770a96667a794bce5aeb5f6273...HEAD -- plugins scripts docs tests/test_train.py | head -330; ls .sdlc/work/470-landing-track-slow-gate-and-train/checks.md
Exit: 1
Output:
    +    root, trees = _three(tmp_path, check="test ! -f cc.txt")
    +    names = [t.name for t in trees]
    +    _begin(root, capsys)
    +    readings = drive_train(
    +        factory, root, capsys, until=lambda o: o.get("next") == "gate" and o.get("prefix") == 2
    +    )
    +    assert readings[-1]["change"] == names[1], readings[-1]
    +    # Change 1 was gated alone as prefix 1: set aside, so only prefix 2's gate can mark it.
    +    factory._record_land(trees[0], _folder(trees[0]), "wait", waits="nothing")
    +    assert _waits(trees[2])[0] == "wait", "the tip waits while the prefix is gated"
    +    assert _run(capsys, factory.cmd_gate, trees[1], names[1].split("-")[0], True)[0] == 0
    +    first = factory.read_land_step((_folder(trees[0]) / factory.LAND_STEP).read_text("utf-8"))
    +    assert (first["step"], first["train"]) == ("gate", {"k": 1, "n": 3}), first
    +    assert _waits(trees[2])[0] == "wait", "outside the prefix: left as it is"
    +
    +
     @needs_uv
     def test_gate_build_refuses_without_a_build(tmp_path, capsys) -> None:
         """185 R11: with no `[commands] build` on the base branch, `gate --land --build` refuses and
    (eval):1: no matches found: .sdlc/work/470-landing-track-slow-gate-and-train/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/470-landing-track-slow-gate-and-train && uv run --group dev pytest -q -n 1 tests/test_train.py -k "own_landing_step or lower_changes_show or bisected_gate_marks" tests/test_modules.py tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...                                                                      [100%]
    3 passed in 38.67s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/470-landing-track-slow-gate-and-train && git diff e03dbbe890dcea770a96667a794bce5aeb5f6273...HEAD -- scripts/board.py; sed -n 3830,3855p plugins/factory/scripts/landing.py
Exit: 0
Output:
        for other in live[: live.index(folder.name)]:
            where = state["changes"][other].get("worktree")
            if not where or not _stacked(state, other):
                continue
            mine = Path(where) / factory.work_rel(Path(where)) / other
            try:
                old = factory.read_land_step((mine / factory.LAND_STEP).read_text(encoding="utf-8"))
            except OSError:
                old = None
            if not mine.is_dir() or (old and old["step"] in ("stop", "eject")):
                continue
            factory._record_land(root, mine, step)


    def _ungated(main: Path, base: str) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6): read from the base branch each time, never stored in the train's state."""
        if factory._base_check(main, base) is not None:
            return None
        return f"{base}'s .sdlc/config.toml names no [commands] check"

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_modules.py tests/test_board.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 81%]
    ........................................................................ [ 90%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    730 passed, 68 skipped in 62.90s (0:01:02)

