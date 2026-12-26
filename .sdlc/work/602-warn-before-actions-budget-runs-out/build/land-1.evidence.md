# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1b1eb82-223e-4626-8dfc-c06c00e6edc7
Task: train-resolve

### Call 1

Command:
    git status --short | head -20; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/sdlc.py tests/test_factory_spike.py
Exit: 0
Output:
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/decisions.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/entries.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/findings.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/intent.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/notes.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/plan.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/reviews/round-1/behaviour.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/reviews/round-1/code.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/reviews/round-1/docs.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/reviews/round-1/security.md
    A  .sdlc/work/602-warn-before-actions-budget-runs-out/reviews/round-1/test.md
    scripts/sdlc.py:5311:<<<<<<< HEAD
    scripts/sdlc.py:5317:=======
    scripts/sdlc.py:5321:>>>>>>> e4924a1b (Warn before the remote gate's Actions budget runs out)
    scripts/sdlc.py:5327:<<<<<<< HEAD
    scripts/sdlc.py:5335:=======
    scripts/sdlc.py:5339:>>>>>>> e4924a1b (Warn before the remote gate's Actions budget runs out)
    tests/test_factory_spike.py:699:<<<<<<< HEAD
    tests/test_factory_spike.py:713:=======
    tests/test_factory_spike.py:741:>>>>>>> e4924a1b (Warn before the remote gate's Actions budget runs out)

### Call 2

Command:
    sed -n 5300,5345p scripts/sdlc.py; sed -n 690,745p tests/test_factory_spike.py
Exit: 0
Output:
        the spike's own and deletes neither of the others."""
        root, _ = _begun(tmp_path, capsys)
        other_tree = root / ".claude" / "worktrees" / "elsewhere"
        _git(root, "worktree", "add", "-q", "-b", "other-branch", str(other_tree))
        path = _folder(root) / "state.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        state.update(worktree=".claude/worktrees/elsewhere", branch="other-branch")
        path.write_text(json.dumps(state), encoding="utf-8")
        code, out = _spike(capsys, root)
        assert (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
        code, out = _spike(capsys, root, "begin")
        assert code == 0 and (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
        asked = _asked(capsys, root)
        removes = f"Removes: .claude/worktrees/spike-{IDEA} and branch {BRANCH}"
        assert removes in asked["preview"].splitlines(), asked["preview"]
        code, out = _run(capsys, factory.cmd_spike, other_tree, IDEA, "end", False)
        assert code == 0 and out["refusals"] == [], out
        _cleaned(root)
        assert other_tree.is_dir() and _git(root, "branch", "--list", "other-branch"), "kept"
    >>>>>>> e4924a1b (Warn before the remote gate's Actions budget runs out)

### Call 3

Command:
    python3 - <<'E'
    import re
    p='scripts/sdlc.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n    (`run_records.seen_note')
    b=s.index('>>>>>>> e4924a1b',a); b=s.index('\n',b)+1
    s=s[:a]+'''    (`run_records.seen_note()`, 425), or None; and `remote_warning`, the last warning a host's
        remote printed (`run_records.read_remote_warning()`, 602), or None. And the rooms agents hold
        (598 R9): `agents`,
        `{used, size}`, the slots live agent holds take inside the agents' room
        (`run_records.slot_range()`) and its size; and `small`, the same over the wide room, which an
        agent's `small` command may take where the base branch's round gates run remotely first
        (`_machine_at()`'s `wide`), else None. Read-only: each hold's lock is opened read-only
    '''+s[b:]
    a=s.index('<<<<<<< HEAD\n    machine = ')
    b=s.index('>>>>>>> e4924a1b',a); b=s.index('\n',b)+1
    s=s[:a]+'''    machine = _machine_at(home, trunk)
        room = records.slot_range("agent", machine["slots"])
        wide = records.slot_range("agent", machine["slots"], wide=True)
        out = {"slots": machine["slots"], "used": 0, "by_kind": {},
               "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None,
               "remote_warning": None,
               "agents": {"used": 0, "size": len(room)},
               "small": {"used": 0, "size": len(wide)} if machine["wide"] else None}  # fmt: skip
    '''+s[b:]
    open(p,'w').write(s)
    p='tests/test_factory_spike.py'
    s=open(p).read()
    s=s.replace('<<<<<<< HEAD\n@pytest.mark.portable','@pytest.mark.portable',1)
    s=s.replace('''    ]
    =======
    # ----''','''    ]


    # ----''',1)
    s=re.sub(r'>>>>>>> e4924a1b[^\n]*\n','',s)
    open(p,'w').write(s)
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/sdlc.py tests/test_factory_spike.py; uv run --quiet --group dev pytest -q tests/test_factory_spike.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ..........................................                               [100%]
    42 passed in 18.77s

### Call 4

Command:
    uv run --quiet --group dev pytest -q -k "machine_use or remote_warning or board" tests 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    ...............................                                          [100%]
    736 passed, 87 skipped, 9960 deselected in 198.86s (0:03:18)

