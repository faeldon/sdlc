# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e4112c52-91a4-4f88-a107-850b522c57a9
Task: review

### Call 1

Command:
    cd .sdlc/work/780-a-landing-names-every-edit-it-finds && ls && cat intent.md spec.md 2>/dev/null | head -150 && cat checks.md && cat build/round-1.gate.md | head -30 && git diff --stat c35f45073e02bda68616fdb5207ec6b668f1f811 HEAD
Exit: 0
Output:
    Nits taken in: 2026-12-31-32.

    **The edits.** One function in `landing.py` lists a put-back change's uncommitted paths outside its folder, less those
    its finished, not yet landed patch rounds changed (`_patch_item()`) and those `_counted_dirty()` already leaves out.
    `land_signals()` names what it finds, saying to remove it before the yes. The train's first step for the change
    refuses the same list. `_amend_patch()` checks it too, before it stages anything, so `land --patched` in a running
    train is covered. Opening a patch round names such a path in what it prints, and refuses nothing.

    **The bug's note.** `land --close` passes `fixes_unknown` on when it proposes a change, and the train's state keeps it
    until the change is finished. `_run_steps()` gathers it from each close and `_run_end()` prints it, as `released` is.
    Step 4 of the land skill says it.

    **The `resolve` task.** Remove it from the task tables, `_land_task()`, `prompts/resolve.md` and the tests that start
    it. What reads a past run's cost row or step keeps the name.

    **The hashes.** Prove the mismatch first with a repo whose `.gitattributes` converts line endings, then compare both
    sides in one form, without changing what a snapshot holds. If that can't be done without changing it, say so in
    `_hashes_at()`'s docstring instead and report it as a finding.
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)

### Call 2

Command:
    ls .sdlc/work/780-a-landing-names-every-edit-it-finds/build; head -30 .sdlc/work/780-a-landing-names-every-edit-it-finds/build/round-1.gate.md; git diff --stat c35f45073e02bda68616fdb5207ec6b668f1f811 | tail -30; git status --short | head
Exit: 0
Stages: 0 0
Output:
     tests/test_factory_agent.py                 |  22 ++++-
     tests/test_land.py                          |  20 ----
     tests/test_land_base.py                     | 142 ++++++++++++++++++++++++++--
     tests/test_land_pr.py                       |  31 ++++++
     tests/test_modules.py                       |   2 +
     tests/test_prompts.py                       |   9 --
     tests/test_stage_lifecycle.py               |   3 +-
     tests/test_train_gate.py                    |  34 +++++++
     tests/test_train_resolve.py                 |  12 ++-
     20 files changed, 392 insertions(+), 141 deletions(-)
     M plugins/factory/README.md
     D plugins/factory/prompts/resolve.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     D tests/prompts/resolve-inbox.txt

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py agent 780 --task resolve 2>&1 | tail -5; echo exit $?; git diff c35f450 -- plugins/factory/scripts/landing.py | grep -n -i -B2 -A12 "_hashes_at\|crlf\|line ending" | head -60; grep -n -i "crlf\|eol\|gitattributes" tests/test_land*.py tests/test_patch*.py | head
Exit: 0
Stages: 0 0
Output:
    22:+    --filters`: the line endings `.gitattributes` converts, and a filter's smudge such as Git
    23-+    LFS's), since a snapshot hashes the file on disk, never what git stores (780)."""
    24-     if factory._git(root, "cat-file", "-t", rev) is None:
    25-         return None
    26-     found = {}
    27-     for p in paths:
    28--        done = _git_run(root, ["cat-file", "blob", f"{rev}:{p}"], binary=True)
    29-+        done = _git_run(root, ["cat-file", "--filters", f"{rev}:{p}"], binary=True)
    30-         found[p] = hashlib.sha256(done.stdout).hexdigest() if done.returncode == 0 else "deleted"
    31-     return found
    32-
    33-@@ -2006,6 +2008,13 @@ def land_signals(
    34-         add("unreviewed", UNREVIEWED_UNKNOWN)
    tests/test_land_base.py:2023:    """780 (2026-12-31-32): where `.gitattributes` has git store LF and check out CRLF, what git
    tests/test_land_base.py:2027:    (root / ".gitattributes").write_text("*.md text eol=crlf\n", encoding="utf-8", newline="\n")
    tests/test_land_base.py:2028:    _git(root, "add", "--", ".gitattributes")
    tests/test_land_base.py:2029:    _git(root, "commit", "-q", "-m", "check out CRLF")
    tests/test_land_base.py:2030:    tree = _ready(root, "crlf", "crlf's one")
    tests/test_land_base.py:2033:    (tree / "README.md").write_bytes(b"crlf's one\r\ntwo\r\nthree\r\n")
    tests/test_land_base.py:2038:    _patch_round(tree, 1, {"README.md": "crlf's one, by the round\r\n"}, reviewed=True)

### Call 4

Command:
    git diff c35f450 -U0 -- tests | grep -E "^\+def test_" ; 
Exit: 0
Stages: 0 0
Output:
    +def test_the_builder_s_resolve_task_is_gone(tmp_path) -> None:
    +def test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings(tmp_path) -> None:
    +def test_a_put_back_change_names_an_edit_no_patch_round_made(tmp_path, capsys, staged) -> None:
    +def test_a_train_s_first_step_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    +def test_a_train_s_amend_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    +def test_a_patch_round_opening_names_an_edit_no_round_made(tmp_path, capsys) -> None:
    +def test_a_bug_close_couldn_t_read_is_named_proposed_and_finished(
    +def test_the_loop_names_each_bug_its_closes_couldn_t_read(tmp_path, capsys, monkeypatch) -> None:
    +def test_the_land_skill_reports_each_bug_close_couldn_t_read() -> None:

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_land_base.py tests/test_land_pr.py tests/test_train_gate.py tests/test_factory_agent.py -k "resolve_task or line_endings or no_patch_round_made or no_round_made or couldn_t_read" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 5.98s

