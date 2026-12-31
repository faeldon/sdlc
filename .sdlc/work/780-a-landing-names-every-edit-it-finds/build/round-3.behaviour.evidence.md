# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ef30d3ef-712a-4f55-9d7f-152fff194b46
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds; D=.sdlc/work/780-a-landing-names-every-edit-it-finds; ls $D $D/build | head -50; cat $D/checks.md; tail -30 $D/build/round-3.gate.md; git diff --stat c35f45073e02bda68616fdb5207ec6b668f1f811 | tail -15
Exit: 0
Stages: 0 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     plugins/factory/skills/build/patch-round.md |   5 +-
     plugins/factory/skills/land/SKILL.md        |   3 +
     plugins/factory/skills/land/pr.md           |   3 +-
     tests/prompts/resolve-inbox.txt             |   3 -
     tests/prompts/resolve.txt                   |   3 -
     tests/test_factory_agent.py                 |  22 +++-
     tests/test_land.py                          |  20 ---
     tests/test_land_base.py                     | 195 +++++++++++++++++++++++++++-
     tests/test_land_pr.py                       |  31 +++++
     tests/test_modules.py                       |   2 +
     tests/test_prompts.py                       |   9 --
     tests/test_stage_lifecycle.py               |   3 +-
     tests/test_train_gate.py                    |  34 +++++
     tests/test_train_resolve.py                 |  12 +-
     20 files changed, 470 insertions(+), 141 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds; grep -n "def unmade_edits" -A70 plugins/factory/scripts/landing.py | head -130; git diff c35f450 -- tests/test_land_base.py | grep -n "^+def test" 
Exit: 0
Stages: 0 0
Output:
    3837-        return "git couldn't read its worktree's status or a patch round's records"
    3838-    if paths:
    3839-        return f"{UNMADE_SAID}: {', '.join(paths)}: remove each, then rerun the landing"
    3840-    return None
    3841-
    3842-
    3843-def _amend_record(
    3844-    root: Path,
    3845-    folder: Path,
    3846-    also: list[str] = (),
    3847-    message: str | None = None,
    3848-    leave: list[str] = (),
    3849-) -> str | None:
    54:+def test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings(tmp_path) -> None:
    92:+def test_a_put_back_change_names_an_edit_no_patch_round_made(tmp_path, capsys, staged) -> None:
    125:+def test_a_patch_round_s_own_deletion_is_no_unmade_edit(tmp_path, capsys) -> None:
    150:+def test_a_deletion_after_a_reviewed_round_is_named_and_refused(tmp_path, capsys, how) -> None:
    178:+def test_a_train_s_first_step_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    201:+def test_a_train_s_amend_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    219:+def test_a_patch_round_opening_names_an_edit_no_round_made(tmp_path, capsys) -> None:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds; uv run --group dev pytest -q -p no:cacheprovider tests/test_land_base.py -k "deletion or unmade or no_patch_round or reviewed_round" 2>&1 | tail -8; grep -n "fixes_unknown" plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 84 deselected in 13.70s
    4326:    commits of its own it proposed (R13), and close's `fixes_unknown` (780), which it prints and
    4383:    if unknown := closed.get("fixes_unknown"):
    4384:        mine["fixes_unknown"] = out["fixes_unknown"] = unknown
    4402:    its proposal's close recorded as `unknown` (`fixes_unknown`, 780) named again. Where the pull
    4450:            if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):
    4451:                closed["fixes_unknown"] = mine["fixes_unknown"]

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/780-a-landing-names-every-edit-it-finds; grep -n "def test_a_deletion_after_a_reviewed_round" -B6 -A28 tests/test_land_base.py
Exit: 0
Output:
    2233-    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    2234-    _patch_round(tree, 1, {"README.md": "later's one, by the round\n"}, reviewed=True)
    2235-    if how == "rm":
    2236-        _git(tree, "rm", "-q", "--", "guard.txt")
    2237-    else:
    2238-        _git(tree, "mv", "--", "guard.txt", "moved.txt")
    2239-    signal, refusal = _unmade("guard.txt")
    2240-    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    2241-    signals = out["batch"][0]["signals"]
    2242-    assert signal in signals and out["clear"] is False, out
    2243-    if how == "mv":
    2244-        assert "changed since its last review: moved.txt" in signals, signals
    2245-    head = _git(tree, "rev-parse", "HEAD")
    2246-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    2247-    assert (code, out.get("refusals")) == (1, [refusal]), out
    2248-    assert _git(tree, "rev-parse", "HEAD") == head
    2249-
    2250-
    2251-@needs_uv
    2252-def test_a_train_s_first_step_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:

