# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4e7f478c-3d91-4678-a9f1-cc8a33e48cbc
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_land.py
Exit: 0
Output:
    1122:<<<<<<< HEAD
    1123:=======
    6608:>>>>>>> 2d2417c4 (A review leaves the change as it found it, and no direction or finding is lost during a run)

### Call 2

Command:
    sed -n 1105,1135p tests/test_land.py; sed -n 6595,6615p tests/test_land.py; wc -l tests/test_land.py; git show 2d2417c4 --stat | head -30; git show 240255e3 --stat | head -20
Exit: 0
Stages: 0 0
Output:
     .../entries.md                                     |    3 +
    commit 240255e37bc13a83cf83824aebe0faa519a6d92a
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Thu Dec 31 03:07:57 2026 +0800

        A stopped patch round says what it wrote, so a private file added later is refused

        **A private file added after a stopped patch round can still be committed.** 733 made the landing refuse an untracked file no round wrote. See .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote/.

        Retired nits:
        - 2026-12-31-1: taken in by 752-a-stopped-patch-round-says-what-it-wrote
        - 2026-12-31-6: taken in by 752-a-stopped-patch-round-says-what-it-wrote

        Carried forward:
        - `factory.cost_rows()` still reads `runs/costs.jsonl` itself, as text, keeping every dict row, → 2026-12-31-13

        Shown at landing:
        - `run_records.parse_costs()` serves the board's and the factory's totals, but `factory.cost_rows()` still parses `runs/costs.jsonl` itself. That leaves the Outcome's "parsed in one place" only partly met (D2 and the `notes.md` item). T
        - A stopped round that was recorded before this change has no snapshot. A file it wrote is now refused by name at landing, and the person can stage it by hand. That is what the intent's Outcome and Downstream sections say.
        - The builder also moved `register_github._posted()`, a third copy of the comment ordering, onto the shared `_comment_order()`. The intent did not name it.

### Call 3

Command:
    git show 240255e3 --stat -- tests/ | cat; git show 2d2417c4 --stat -- tests/ | cat; git show 240255e3 -- tests/test_land.py | head -80; git show 2d2417c4 -- tests/test_land.py | head -150
Exit: 0
Stages: 0 0
Output:
         code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
         assert code == 0, out
         assert calls[0][-2:] == ["--resume", "s-b"]
    -    assert calls[0][calls[0].index("-p") + 1] == factory.prompt_part("mend", "no-change")
    +    before = factory.prompt_part("common", "before", fork=factory._fork(tree, "land-mend"))
    +    told = factory.prompt_part("mend", "no-change") + "\n\n" + before
    +    assert calls[0][calls[0].index("-p") + 1] == told
         code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
         assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
         code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    @@ -5473,7 +5476,8 @@ def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatc
         assert code == 0 and "unrun" not in out, out
         [(argv, commands, weight)] = seen
         assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
    -    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
    +    before = factory.prompt_part("common", "before", fork=factory._fork(tree, "land-mend"))
    +    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun") + "\n\n" + before
         assert commands is None and weight > 0, "held whole, with no per-command wrapper"
         code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
         assert out["next"] == "pass" and "behaviour" in out["reviews"], out

### Call 4

Command:
    git show HEAD:tests/test_land.py > /tmp/head_land.py; wc -l /tmp/head_land.py; git show 2d2417c4^:tests/test_land.py | wc -l; git show 2d2417c4:tests/test_land.py | wc -l; git diff 2d2417c4^ HEAD --stat -- tests/test_land.py | cat
Exit: 0
Stages: 0 0
Output:
        2079 /tmp/head_land.py
        9481
        9485
     tests/test_land.py | 8208 +++-------------------------------------------------
     1 file changed, 403 insertions(+), 7805 deletions(-)

### Call 5

Command:
    git log --oneline -5 HEAD | cat; grep -rln "test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped\|test_a_landing_bare_changes_is_mended_never_arbitrated\|test_a_landing_unrun_pass_is_mended_not_counted" tests/; git status --short | head
Exit: 0
Stages: 0 0
Output:
    47596687 Close 691-landing-tests-split-by-subject
    94be1645 The train's and the landing's tests are in files by subject, each under 2,600 lines
    e4467302 Close 739-a-held-entry-whose-id-is-taken-lands-once
    735f1aab An entry a change holds is filed once, under a free id, however the change lands
    9698041e Close 695-a-feature-change-leaves-agents-md-alone
    tests/test_land_base.py
    tests/test_land.py
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/base-shots.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/land-accept.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.behaviour.evidence.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.evidence.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.files
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.gate.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build/round-1.panel.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/checks.md
    A  .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/decision.md

### Call 6

Command:
    cp /tmp/head_land.py tests/test_land.py; grep -c '<<<<<<<\|>>>>>>>' tests/test_land.py; grep -n "def test_a_landing_reply_with_no_verdict\|def test_a_landing_bare_changes\|def test_a_landing_unrun_pass" tests/test_land_base.py; grep -c "before = factory.prompt_part" tests/test_land_base.py; git diff HEAD --stat -- tests/test_land_base.py | cat
Exit: 0
Stages: 0 0
Output:
    0
    985:def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(
    1020:def test_a_landing_bare_changes_is_mended_never_arbitrated(tmp_path, capsys, monkeypatch) -> None:
    1048:def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
    0

### Call 7

Command:
    git status --short | grep -v '^A  .sdlc' | head -20; sed -n 985,1060p tests/test_land_base.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 0, out
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop" and "/sdlc:ship 001" in out["problems"][-1], out


    @needs_uv
    def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
        """419 R12: a landing reviewer whose every command was refused for the machine's room has its
        PASS left out of `reviews`: `land-verdicts` names `mend`, never `pass`; the `land-mend`
        resumes it, told the `unrun` part, under the whole-session hold; once its session runs its
        commands, the PASS counts."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        busy = f"Exit code 75\n{folder.name}: the machine's slots stayed short for 300s, so the "
        busy += "command didn't run"
        refused = [{"command": "head -5 intent.md", "exit": 75, "why": None, "output": busy}]
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [PASSED], None, None, refused))
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
        assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out

### Call 8

Command:
    uv run --quiet --group dev pytest -q tests/test_land_base.py -k "no_verdict or bare_changes or unrun_pass" 2>&1 | tail -5; grep -c '^<<<<<<<' tests/test_land.py tests/test_land_base.py
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 77 deselected in 3.34s
    tests/test_land.py:0
    tests/test_land_base.py:0

