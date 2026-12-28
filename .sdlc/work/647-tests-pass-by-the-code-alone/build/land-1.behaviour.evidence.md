# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 053ab5ba-0056-4266-9113-7491fce36477
Task: land-review

### Call 1

Command:
    ls .sdlc/work/647-tests-pass-by-the-code-alone .sdlc/work/647-tests-pass-by-the-code-alone/build; git diff 3d0abcb65705c773986d153381d6b926278db4a9...HEAD --stat | tail -30
Exit: 0
Stages: 0 0
Output:
     .../runs/costs.jsonl                               |    8 +
     .../runs/land-step.md                              |    7 +
     .../runs/land-times.jsonl                          |    1 +
     .../runs/machine-use.jsonl                         |   78 ++
     .../runs/machine-waits.jsonl                       |    4 +
     .../runs/marshal-1.checked.md                      |    5 +
     .../runs/marshal-1.md                              |    9 +
     .../runs/marshal.sessions                          |    1 +
     .../647-tests-pass-by-the-code-alone/runs/owed.md  |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../647-tests-pass-by-the-code-alone/runs/step.md  |    6 +
     plugins/factory/scripts/train.py                   |    9 +-
     tests/test_train.py                                |   26 +
     38 files changed, 1878 insertions(+), 4 deletions(-)

### Call 2

Command:
    git diff 3d0abcb65705c773986d153381d6b926278db4a9...HEAD --stat | head -12; git diff 3d0abcb65705c773986d153381d6b926278db4a9...HEAD -- plugins tests; cat .sdlc/work/647-tests-pass-by-the-code-alone/notes.md .sdlc/work/647-tests-pass-by-the-code-alone/build/round-1.md; ls .sdlc/work/647-tests-pass-by-the-code-alone/checks.md; cat .sdlc/work/647-tests-pass-by-the-code-alone/build/land-1.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 97fd3c6e41644f0a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 732.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo 2>&1 | tail -5; grep -n "reset --keep" plugins/factory/scripts/*.py | grep -v shlex | head
Exit: 0
Stages: 0 0 0
Output:
    ..                                                                       [100%]
    2 passed in 1.75s
    plugins/factory/scripts/train.py:26:to its pre-train commit by `git reset --keep`, its landing records amended into its commit first
    plugins/factory/scripts/train.py:418:    it, 422), `git reset --keep`, its records from the
    plugins/factory/scripts/train.py:475:            why = f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
    plugins/factory/scripts/train.py:477:        undo = f"git reset --keep {kept}"
    plugins/factory/scripts/train.py:487:            why = f"{why}: git reset --keep {kept[:12]} restores it"
    plugins/factory/scripts/train.py:531:    index and the worktree, so `reset --keep` and a done round's `apply --index` find them clean

