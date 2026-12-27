# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6e0f766c-2b32-42d5-95d0-8712ac0c9f4c
Task: review

### Call 1

Command:
    ls .sdlc/work/639-put-back-removes-inside-its-worktree/ .sdlc/work/639-put-back-removes-inside-its-worktree/build; cat .sdlc/work/639-put-back-removes-inside-its-worktree/intent.md; cat .sdlc/work/639-put-back-removes-inside-its-worktree/spec.md 2>/dev/null | head -80; cat .sdlc/work/639-put-back-removes-inside-its-worktree/checks.md; cat .sdlc/work/639-put-back-removes-inside-its-worktree/build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a61f080cda53e292c73f967b56a2721664f9c6c5
    Changed: b1091799ec67706a76612c63f3153581a239c1caa2320e2f69f597a68ddd9b5b
    Build: 362e5f2009b490fe
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 624.1s, ended 2026-12-27T15:33:52Z
    e2373f56 Retire 2026-12-27-28
    84e8a352 Retire 2026-12-27-27
    51ef2052 Close 634-put-back-keeps-a-stopped-rounds-edits
     plugins/factory/scripts/train.py | 53 ++++++++++++++++++++++++++++++++++------
     tests/test_train.py              | 41 +++++++++++++++++++++++++++++++
     2 files changed, 87 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff HEAD~0 --stat; git status --short | head; git diff $(git merge-base HEAD main) -- plugins tests | head -220
Exit: 0
Output:
    +
    +
    +def test_a_left_path_turned_directory_gives_a_why_not_a_traceback(tmp_path) -> None:
    +    """639: a left path the put-back's target lacks that is a directory in the worktree is never
    +    removed: `_clear()` returns why naming it and `_give_back()` says it couldn't give them all
    +    back, rather than raising out of `unlink`."""
    +    root = _repo(tmp_path)
    +    kept = _git(root, "rev-parse", "HEAD")
    +    (root / "d").mkdir()
    +    (root / "d" / "f").write_text("f\n", encoding="utf-8")
    +    why = factory.train._clear(root, kept, ["d"])
    +    assert why and "d" in why.split(":")[-1], why
    +    said = factory.train._give_back(root, f"{kept}^{{tree}}", ["d"], [], "refused")
    +    assert "couldn't give them all back" in said, said
    +    assert (root / "d" / "f").is_file()
    +
    +
     @needs_uv
     def test_amend_record_leaves_what_it_is_told_to(tmp_path, capsys) -> None:
         """634 R9: a dirty path `leave` names is neither refused nor staged, and alone makes no amend;

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "put_back or symlinked_parent or turned_directory or gives_the_edits_back" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 480 deselected in 61.30s (0:01:01)

