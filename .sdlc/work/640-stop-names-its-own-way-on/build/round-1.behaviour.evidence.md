# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2817f7bd-20fa-426c-97dc-6a3936469fb4
Task: review

### Call 1

Command:
    ls .sdlc/work/640-stop-names-its-own-way-on/ .sdlc/work/640-stop-names-its-own-way-on/build; cat .sdlc/work/640-stop-names-its-own-way-on/intent.md; cat .sdlc/work/640-stop-names-its-own-way-on/spec.md 2>/dev/null | head -80; cat .sdlc/work/640-stop-names-its-own-way-on/checks.md; cat .sdlc/work/640-stop-names-its-own-way-on/build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
    Build: 4180ecf8d06b3f00
    Exit: 1
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 641.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

                _begin(root, capsys, "person")
                said = tmp_path / "loop.out"
                loop = subprocess.Popen(
                    [sys.executable, str(SCRIPT), "train", "--run"],
                    cwd=root,
                    start_new_session=True,
                    stdout=said.open("w", encoding="utf-8"),
                    stderr=subprocess.STDOUT,
                )
                started = Path(str(flag) + ".started")
                try:

### Call 2

Command:
    grep -n "Attempt\|Verdict\|GATE" .sdlc/work/640-stop-names-its-own-way-on/build/round-1.gate.md; git log --oneline -3; git diff $(git merge-base HEAD main) HEAD -- plugins/factory/scripts/train.py
Exit: 0
Output:
    1:GATE: PASS
    3:## Attempt 1
    5:Verdict: FAIL
    101:## Attempt 2
    103:Verdict: PASS
    ea91d63a Close 635-autopilot-checks-after-begin
    6272e16d Autopilot runs a change's acceptance checks once, after the train begins
    17ec5b51 Close 639-put-back-removes-inside-its-worktree

### Call 3

Command:
    git status --short; git diff HEAD -- plugins/factory/scripts/train.py plugins/factory/skills plugins/factory/README.md
Exit: 0
Output:
    +++ b/plugins/factory/skills/land/resume.md
    @@ -70,11 +70,13 @@ for, and this skill runs that one command, then the loop again in the background
       Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
       ejection, carrying the code of each patch round the train ran on it; where that code won't
       apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
    -  it was. A running or stopped round's edits, and anything else uncommitted outside the change's
    -  folder, come back uncommitted on the pre-train commit, never committed (the output's `edits`
    -  names their tree and paths); where they won't apply there, `--eject` refuses naming each path,
    -  nothing moved, for the person to keep or discard them in the worktree before this step runs
    -  again. Every put-back keeps the landing's records and the train's patch rounds, and a patch
    +  it was, the refusal naming the `git -C <worktree> reset --keep <sha>` that puts it back by hand
    +  before this step runs again. A running or stopped round's edits, and anything else uncommitted
    +  outside the change's folder, come back uncommitted on the pre-train commit, never committed (the
    +  output's `edits` names their tree and paths); where they won't apply there, `--eject` refuses
    +  naming each path, nothing moved, for the person to change or discard them in the worktree before
    +  this step runs again. `--stop` reports either as a problem for that change whose way on is that
    +  reset by hand, never an eject. Every put-back keeps the landing's records and the train's patch rounds, and a patch
       round built since the change's own commit is amended into it at its next `commit`. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
       `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
       train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing

### Call 4

Command:
    git diff HEAD --stat tests; git diff HEAD -- tests | grep '^+def test\|^-def test'; uv run --group dev pytest tests/test_train.py -q -k "way_on or put_back or left or eject or stop" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
     tests/test_train.py | 37 ++++++++++++++++++++++++++++---------
     1 file changed, 28 insertions(+), 9 deletions(-)
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 138.35s (0:02:18)

### Call 5

Command:
    git diff HEAD -- tests
Exit: 0
Output:
         )
         assert readings[-1]["change"] == bb.name, readings[-1]
         head = _git(bb, "rev-parse", "HEAD")
    +    by_hand = f"git -C {bb} reset --keep {_back_of(root, bb.name)[:12]}"
         code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
         assert code == 1, out
         said = out["refusals"][0]
    -    assert "README.md" in said and f"train --eject {bb.name[:3]}" in said, said
    -    assert str(bb) in said, said
    +    assert "README.md" in said and f"train --eject {bb.name[:3]} again" in said, said
    +    assert str(bb) in said and by_hand not in said, said
         assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
         assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"
         code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    -    assert any(bb.name in p and "README.md" in p for p in out["problems"]), out
    +    problem = next(p for p in out["problems"] if bb.name in p and "README.md" in p)
    +    # 640: the stop's way on, the branch put back by hand, never an eject.
    +    assert by_hand in problem and "train --eject" not in problem, problem
         assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
         assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"

