# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a63e27b2-cc12-4ca0-82f2-948fb8ed69a9
Task: land-review

### Call 1

Command:
    ls .sdlc/work/615-land-skill-loop-steps-aside .sdlc/work/615-land-skill-loop-steps-aside/build; git diff a029666f3688b75bb7296935eeccd51c48f1e06e...HEAD --stat
Exit: 0
Output:
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |   6 +
     .../runs/marshal-2.checked.md                      |   5 +
     .../runs/marshal-2.md                              |  12 +
     .../runs/marshal.sessions                          |   2 +
     .../runs/mend-causes                               |   1 +
     .../615-land-skill-loop-steps-aside/runs/mended    |   1 +
     .../615-land-skill-loop-steps-aside/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   8 +
     .../615-land-skill-loop-steps-aside/runs/step.md   |   6 +
     plugins/factory/skills/land/SKILL.md               |  88 +--
     plugins/factory/skills/land/steps.md               |  92 +++
     tests/test_retro.py                                |   4 +-
     tests/test_skills.py                               |  11 +-
     50 files changed, 1695 insertions(+), 88 deletions(-)

### Call 2

Command:
    git diff a029666f3688b75bb7296935eeccd51c48f1e06e...HEAD -- plugins tests; cat .sdlc/work/615-land-skill-loop-steps-aside/checks.md; head -40 .sdlc/work/615-land-skill-loop-steps-aside/build/land-1.gate.md; wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
            @pytest.mark.parametrize("shell", STAGE_SHELLS)
            def test_every_captured_run_leaves_one_stage_line(tmp_path, monkeypatch, capfd, shell) -> None:
                """611 R5: every Bash call `command-run` runs with a capture leaves exactly one line in the
                stage file: its stage exits when the capture ran, else its key alone, for a call errexit or an
                `exit` stopped before its capture, and one refused as busy past `COMMAND_WAIT`, which never
                ran; no scratch file is left beside the stage file. A call with no capture (`exit` ending a
                call whose final pipeline is one stage) writes none."""
                root = _pool(tmp_path, monkeypatch)
                monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
                monkeypatch.chdir(root)
                stages = _stage_file(tmp_path)
                key = factory.evidence.stage_key
                stopped, exited, bare = "set -e; echo a | false", "exit 3; echo a | cat", "echo a | cat; exit 3"
                assert _staged_run(root, _tool(stopped), stages) == 1
                assert _staged_run(root, _tool(exited), stages) == 3
                assert _staged_run(root, _tool(bare), stages) == 3
                busy = "sh -c 'echo b' | cat"
                monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
       25654 plugins/factory/skills/land/SKILL.md

### Call 3

Command:
    B=a029666f3688b75bb7296935eeccd51c48f1e06e
    git show $B:plugins/factory/skills/land/SKILL.md | sed -n '/^\*\*What the loop does/,/^\*\*When Step 0/p' | sed '$d' > /tmp/old615.txt
    sed -n '/^\*\*What the loop does/,$p' plugins/factory/skills/land/steps.md > /tmp/new615.txt
    diff <(sed '/^$/d' /tmp/old615.txt) <(sed '/^$/d' /tmp/new615.txt) && echo SAME
    grep -n "steps.md\|resume.md\|cases.md" plugins/factory/skills/land/SKILL.md | head -20
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_retro.py -k "land or side or factory_skills or nit or budget" 2>&1 | tail -5
Exit: 0
Output:
    SAME
    78:(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    140:**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the
    228:  `noted`, the run `cases.md` names.
    263:`marshal`, `eject`, `review`, `accept`, `checks`, `close`). `steps.md` says what each does: read it
    268:has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.
    bringing up nodes...

    ........................................................................ [ 80%]
    ..................                                                       [100%]
    90 passed in 10.26s

