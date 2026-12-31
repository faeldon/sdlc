# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e14e8226-a5d7-4cd3-90ed-02f5cfdd902c
Task: review

### Call 1

Command:
    ls .sdlc/work/753-a-change-worktree-is-locked .sdlc/work/753-a-change-worktree-is-locked/build; cat .sdlc/work/753-a-change-worktree-is-locked/intent.md; cat .sdlc/work/753-a-change-worktree-is-locked/spec.md; cat .sdlc/work/753-a-change-worktree-is-locked/checks.md; cat .sdlc/work/753-a-change-worktree-is-locked/build/round-1.gate.md | head -30; git diff --stat c35f45073e02bda68616fdb5207ec6b668f1f811
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 532.3s, ended 2026-12-31T02:10:23Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     docs/REFERENCE.md                  |  7 ++++++-
     plugins/factory/scripts/factory.py | 18 +++++++++++++-----
     plugins/factory/scripts/train.py   | 18 ++++++++++--------
     scripts/closing.py                 | 23 ++++++++++++++++++++++-
     scripts/register_github.py         | 23 +++++++++++++++++++++--
     scripts/sdlc.py                    | 28 +++++++++++++++++++++++++---
     tests/test_git_reads.py            |  9 +++++++++
     tests/test_land_question.py        |  1 +
     tests/test_register_github.py      | 32 ++++++++++++++++++++++++++++++++
     tests/test_sdlc.py                 |  1 +
     tests/test_train_loop.py           | 26 ++++++++++++++++++++++++++
     11 files changed, 166 insertions(+), 20 deletions(-)

### Call 2

Command:
    git diff c35f45073e02 -- scripts/sdlc.py scripts/closing.py
Exit: 0
Output:
    @@ -3693,8 +3713,9 @@ def _checked_out(home: Path, ident: str) -> str | None:
         for tree, branch in _change_trees(home):
             if names_change(branch, ident):
                 return (
    -                f"{branch} is already checked out at {tree.as_posix()}: work there, or run `git "
    -                "worktree prune` if that folder is gone"
    +                f"{branch} is already checked out at {tree.as_posix()}: work there, or, if that "
    +                f"folder is gone, run `git worktree unlock {tree.as_posix()}` then `git worktree "
    +                "prune`"
                 )
         return None

    @@ -3893,6 +3914,7 @@ def _make_checkout(
             if tree is None:
                 left = undo() if undo else None
                 return None, f"git worktree add failed: {why}" + (f". {left}" if left else "")
    +        lock_worktree(home, tree, name)
         # The counter as `new` leaves it, only where the branch's own doesn't cover its number: one
         # pushed before its counter was committed would free the number once it closed.
         if ids_mode(home, cfg) == "local":

### Call 3

Command:
    S=$PWD/scripts/sdlc.py; d=$(mktemp -d) && cd $d && git init -q -b main r && cd r && git config user.email a@b && git config user.name n && echo x>a && printf '.claude/worktrees/\n' >.gitignore && git add -A && git commit -qm i && uv run --quiet --script $S --help 2>&1 | head -30
Exit: 0
Output:
                            with it on this machine
        vet                 vet the change folders against each one's tier and
                            stage
        ship                stamp the change shipped, in place
        next                the id `new` would allocate now; writes nothing
        undone              a change's unticked `- [ ]` items in notes.md, as
                            JSON; writes nothing
        bugs                the open [bug] entries in the inbox, as JSON
        entries             the main checkout's inbox entries exactly as written;
                            writes nothing
        inbox-commit        commit the inbox alone, as File, Retire or Update <id>
        intake              the open issues triage has to read, as JSON; writes
                            nothing
        closes              the issues a change's closes: line names, with titles;
                            writes nothing
        preflight           everything ship looks up about a change, as JSON;
                            writes nothing
        mark-triaged        label, comment on and relate each open issue the repo
                            records, from main
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/753-a-change-worktree-is-locked

### Call 4

Command:
    uv run --group dev pytest -q tests/test_git_reads.py tests/test_register_github.py tests/test_train_loop.py -k "lock or z or cached or damaged or unshown or hash or cr" -n 2 2>&1 | tail -5; grep -n "lock" tests/test_sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    292 passed in 96.86s (0:01:36)
    129:        ("no frontmatter at all\n", "a --- frontmatter block"),
    130:        ("---\nid: 1\nslug: x\n", "a --- frontmatter block"),  # never closed
    667:- [ ] an example of the marker, in a code block
    803:    _git(root, "worktree", "unlock", str(tree))
    935:    would hand every one of them 001; the lock makes them take turns."""
    961:    """With worktrees, the branch made under the lock is what the next claim counts."""
    1574:def test_resolve_refusal_names_what_blocks_the_rebase(tmp_path: Path, capsys, monkeypatch) -> None:
    2126:def test_reworks_is_read_as_written_inline_or_as_a_block(line: str, tmp_path: Path) -> None:
    2280:def test_stamp_shipped_leaves_a_block_list_as_written() -> None:
    2791:    (root / "tool.lock").write_text("pid\n", encoding="utf-8")
    2798:    assert "tool.lock" in err and "--add" in err and "--leave" in err, err
    2802:    assert sdlc.cmd_ship(root, "001", ["tool.lock"], add=["drafts.py"]) == 0
    2803:    assert "tool.lock" not in _staged(root) and "drafts.py" in _staged(root)
    3099:def test_a_blocking_decision_needs_its_id() -> None:
    3100:    """R3: one `decide D<n>` per unticked blocking decision, in ledger order, after the stop."""

### Call 5

Command:
    S=$PWD/scripts/sdlc.py; d=$(mktemp -d) && cd $d && git init -q -b main r && cd r && git config user.email a@b && git config user.name n && echo x>a && printf '.claude/worktrees/\n' >.gitignore && git add -A && git commit -qm i && uv run --quiet --script $S new --help 2>&1 | head -15; uv run --quiet --script $S new demo-change --tier 1 2>&1 | tail -5; git worktree list --porcelain; git worktree remove .claude/worktrees/001-demo-change 2>&1 | tail -2; echo $d
Exit: 0
Output:
    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)
      --seed ID      the register id of the seed it takes: on GitHub issues, its
      created  <tmp>/tmp.Ttt5WyiRVq/r/.sdlc/work/001-demo-change/intent.md  (plugin template)

    ■ 001-demo-change — tier 1, stage: plan
        next: fill in <tmp>/tmp.Ttt5WyiRVq/r/.sdlc/work/001-demo-change/intent.md (Problem → Outcome → Approach)
    worktree <tmp>/tmp.Ttt5WyiRVq/r
    HEAD 152112a6e60aed0f1b06a602db1f1a6039237107
    branch refs/heads/main

    fatal: '.claude/worktrees/001-demo-change' is not a working tree
    <tmp>/tmp.Ttt5WyiRVq
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/753-a-change-worktree-is-locked

### Call 6

Command:
    S=$PWD/scripts/sdlc.py; d=$(mktemp -d) && cd $d && git init -q -b main r && cd r && git config user.email a@b && git config user.name n && echo x>a && printf '.claude/worktrees/\n' >.gitignore && git add -A && git commit -qm i && uv run --quiet --script $S new demo --worktree 2>&1 | tail -3; git worktree list --porcelain | grep -A1 -i lock; git worktree remove .claude/worktrees/001-demo 2>&1|tail -2; cd .claude/worktrees/001-demo && sed -i '' 's/^> .*//' .sdlc/work/001-demo/intent.md; echo; uv run --quiet --script $S close --help 2>&1 | head -12
Exit: 0
Output:
    ■ 001-demo — tier 1, stage: plan
        next: fill in <tmp>/tmp.74DYTsoOYL/r/.claude/worktrees/001-demo/.sdlc/work/001-demo/intent.md (Problem → Outcome → Approach)
    locked sdlc change 001-demo: /sdlc:close or /sdlc:drop removes it

    fatal: cannot remove a locked working tree, lock reason: sdlc change 001-demo: /sdlc:close or /sdlc:drop removes it
    use 'remove -f -f' to override or unlock first

    usage: sdlc.py close [-h] [--check] [--unrecorded] [--approved KEY]
                         [--way {pr,direct}]
                         [id]

    positional arguments:
      id                 the change, e.g. 023 (default: this checkout's)

    options:
      -h, --help         show this help message and exit
      --check            preconditions only, write nothing
      --unrecorded       finish a change its pull request merged in another shape,
                         which nothing counts
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/753-a-change-worktree-is-locked

### Call 7

Command:
    grep -n "worktree_lock\|WORKTREE_LOCK\|lock_reason" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_worktree_lock.py:20:    return closing.worktree_lock(root, tree)
    tests/test_worktree_lock.py:36:    assert reason is not None and reason.startswith(sdlc.WORKTREE_LOCK), reason
    tests/test_worktree_lock.py:84:def test_a_refused_removal_leaves_the_worktree_locked(tmp_path, capsys, monkeypatch) -> None:
    tests/test_worktree_lock.py:165:    assert reason is not None and reason.startswith(sdlc.WORKTREE_LOCK)

### Call 8

Command:
    git status --short | head; uv run --group dev pytest -q tests/test_worktree_lock.py -n 2 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/register_github.py
     M scripts/sdlc.py
     M tests/test_git_reads.py
     M tests/test_land_question.py
     M tests/test_register_github.py
     M tests/test_sdlc.py

    ...........                                                              [100%]
    11 passed in 2.94s

