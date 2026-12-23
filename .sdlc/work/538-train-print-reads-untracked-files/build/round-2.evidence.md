# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 44475064-5800-4f5b-9f1e-a00d56101cd8
Task: rework

### Call 1

Command:
    cat .sdlc/work/538-train-print-reads-untracked-files/reviews/round-1/verified.md; python3 - <<'E'
    p='tests/test_train.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''    (tree / "dangling").symlink_to(tmp_path / "nowhere")
    ''','''    (tree / "dangling").symlink_to(tmp_path / "nowhere")
        (tree / "nested").mkdir()
        _git(tree / "nested", "init", "-q")
        (tree / "nested" / "inside.txt").write_text("its own\\n", encoding="utf-8")
        assert ("??", "nested/") in factory.landing._status_entries(tree), "listed as a directory"
    ''')
    r('''    change's `runs/` doesn't, nor does what a link points at, only where it points."""
    ''','''    change's `runs/` doesn't, nor does what a link points at, only where it points. A nested
        repo, which git lists as a directory, still leaves a print."""
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_train.py -k worktree_print 2>&1 | tail -5
Exit: 0
Output:
    - KEPT: test: C1: tests/test_train.py:3445: no test puts an untracked directory, such as a nested repo, in the worktree, so nothing covers the `b"" if at.is_dir()` branch of `_worktree_print()`

    ## Notes
    - I read `intent.md`, the gate record (round 1, PASS) and the diff of `train.py` and `tests/test_train.py`. The change folder has no `checks.md`, so no check there proves the branch.
    - The intent's Approach requires that a directory entry is hashed by its path and never followed. The code does this, but none of the new tests creates such an entry. Without the branch, `read_bytes()` on a directory would raise an `OSError
    - I ran no tests. The claim that git lists a nested repo as one `?? dir/` entry, even with `--untracked-files=all`, rests on git's documented behaviour. The suggested test would confirm it: it should fail with the `is_dir()` branch removed.
    ...                                                                      [100%]
    3 passed, 339 deselected in 1.41s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py -k worktree_print 2>&1 | grep "^E  *\|^FAILED\|passed"
Exit: 0
Output:
    E       assert None
    FAILED tests/test_train.py::test_the_worktree_print_reads_untracked_files_and_never_runs
    1 failed, 2 passed, 339 deselected in 1.07s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k "worktree_print or uncommitted_folder or nothing_changed"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 337 deselected in 3.45s

### Call 4

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 5

Command:
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/train.py | 25 ++++++++++----
     tests/test_train.py              | 70 ++++++++++++++++++++++++++++++++++++++++
     2 files changed, 89 insertions(+), 6 deletions(-)

