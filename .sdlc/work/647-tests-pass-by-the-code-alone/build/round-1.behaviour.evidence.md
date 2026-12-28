# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8535fab5-527e-49f5-829b-95f382d7398d
Task: review

### Call 1

Command:
    cd .sdlc/work/647-tests-pass-by-the-code-alone && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 9b147fdd3e3c1d04de06b0ce1b41b736ea86c030
    Changed: b1091799ec67706a76612c63f3153581a239c1caa2320e2f69f597a68ddd9b5b
    Build: 930b3e8a2d6e6403
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 461.8s, ended 2026-12-28T02:42:26Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    566c0d79 Close 644-gate-fresh-while-code-unchanged
    3f3f6114 A round gate stays fresh while the code it passed is unchanged
    480dd8e8 Close 643-failed-build-resumes-its-session
    020fad46 A failed build resumes its own session for the report
    26fa50de File 2026-12-28-6, 2026-12-28-7

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/647-tests-pass-by-the-code-alone && cat .sdlc/work/647-tests-pass-by-the-code-alone/build/round-1.md | head -80; git diff --stat $(git merge-base HEAD main) | tail; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/train.py
Exit: 0
Output:
         branch left at `head`, the stacked commit that holds their code (581 R15, 640): the put-back
         by hand, then, for `train --eject`, the eject again and a patch round to build them anew."""
         by_hand = (f"its branch stays at {head[:12]}, which holds their code: put it back by hand "
    -               f"with git -C {tree} reset --keep {back[:12]}, carrying what you keep of them "
    -               f"from {head[:12]}")  # fmt: skip
    +               f"with git -C {shlex.quote(str(tree))} reset --keep {back[:12]}, carrying what "
    +               f"you keep of them from {head[:12]}")  # fmt: skip
         if caller == "stop":
             return by_hand
         return (f"{by_hand}, then run train --eject {num} again, and /sdlc-factory:build {num} for "
    @@ -1027,7 +1027,8 @@ def _bring_up_behind(
             tree = Path(r["worktree"])
             head = factory._git(tree, "rev-parse", "HEAD") or ""
             state["changes"][r["change"]]["moved"] = {
    -            "from": head, "undo": f"git -C {tree} reset --keep {head}", "state": None,
    +            "from": head, "undo": f"git -C {shlex.quote(str(tree))} reset --keep {head}",
    +            "state": None,
             }  # fmt: skip
         if due:
             write_train(main, state)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space 2>&1 | tail -3; grep -n 'git -C {' plugins/factory/scripts/train.py; grep -n 'import shlex' plugins/factory/scripts/train.py
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.15s
    731:                f"git -C {shlex.quote(str(tree))} reset --keep {back[:12]}")  # fmt: skip
    740:               f"with git -C {shlex.quote(str(tree))} reset --keep {back[:12]}, carrying what "
    1030:            "from": head, "undo": f"git -C {shlex.quote(str(tree))} reset --keep {head}",
    70:import shlex

