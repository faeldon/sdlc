# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4f8360f6-b408-4c42-81c1-5ca582e02864
Task: review

### Call 1

Command:
    ls .sdlc/work/368-undone-wrapped-lines .sdlc/work/368-undone-wrapped-lines/reviews/* .sdlc/work/368-undone-wrapped-lines/build; git log --oneline | head -5; git status --short
Exit: 0
Output:
    .sdlc/work/368-undone-wrapped-lines/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/368-undone-wrapped-lines/reviews/round-2:
    code.md
    security.md
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots
    38af0d95 Charge machine slots for an agent's commands, not its whole session
    f7e0d12c Close 365-land-probe
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
    ?? .sdlc/work/368-undone-wrapped-lines/

### Call 2

Command:
    W=.sdlc/work/368-undone-wrapped-lines; cat $W/intent.md $W/checks.md $W/build/round-2.gate.md $W/build/round-2.md $W/reviews/round-1/behaviour.md; git diff
Exit: 0
Output:
    +    tree = _ready(root, "noted", "noted's one")
    +    folder = _folder(tree)
    +    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {WRAP_NOTE}\n", encoding="utf-8")
    +    decision = folder / "decision.md"
    +    decision.write_text(
    +        decision.read_text(encoding="utf-8")
    +        + "\n- UNDONE: Rename the flag to what the docs call it,\n"
    +        "  once the docs settle on a name\n"
    +        "  → dropped: the flag went away in round 2\n",
    +        encoding="utf-8",
    +    )
    +    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    +    [entry] = batch["batch"]
    +    assert entry["undone"][0].get("dropped") == "the flag went away in round 2", entry["undone"]
    +    assert "seed" not in entry["undone"][0], entry["undone"]
    +
    +
     @needs_uv
     def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
         """114 R18: land-check checks a bug's severity against the process doc's words, its paths and

### Call 3

Command:
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover"
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 228 deselected in 7.85s

