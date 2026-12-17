# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b166103b-b304-47a0-8be7-db4e8527d3f2
Task: review

### Call 1

Command:
    cd .sdlc/work/413-core-reads-from-one-place && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -40; git log --oneline -5; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/413-core-reads-from-one-place && ls . build; cat intent.md
Exit: 0
Output:
      the one a change can't steer (367).

    ## Constraints

    - The lock file's path is unchanged, in git and outside it.
    - No test's assertion is loosened.

    ## Open questions

    None.

    ## Approach

    In `cmd_context()`, default the base from `load_config(main_root(root))`, as 367's commands do.
    In `_lock_path()` and `board.py`'s read, call `sdlc.git_common_dir(home)` and keep the existing
    fallback when it returns None. In `tests/conftest.py`'s fixture, write empty ignore and attributes
    files and point `core.excludesFile` and `core.attributesFile` at them in the config it writes. Add a
    test for each.

    Nits taken in: 2026-12-15-13, 2026-12-13-9.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/413-core-reads-from-one-place && git diff main...HEAD --stat | tail -12; git diff main...HEAD -- scripts | head -150
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    git status --short; git diff -- scripts
Exit: 0
Output:
    +    return common / "sdlc.lock" if common else sdlc.main_root(home) / ".sdlc" / "lock"


     # How deep each thread holds each lock file: only the outermost hold takes the OS lock, so a
    diff --git a/scripts/sdlc.py b/scripts/sdlc.py
    index 8b4f38e1..2d116016 100644
    --- a/scripts/sdlc.py
    +++ b/scripts/sdlc.py
    @@ -12260,8 +12260,9 @@ def cmd_context(root: Path, base: str | None = None) -> int:
         their lines naming a
         path the diff deletes or renames, the way context goes wrong most often and most quietly.
         Whether anything else in them needs to change is judgment, and the skill's. The diff is taken
    -    against `base`, the base branch (`git.base`) unless given."""
    -    base = base or load_config(root)[0]["git"]["base"]
    +    against `base`, the base branch (`git.base`, from the main checkout's config, so a change
    +    can't steer it, 413) unless given."""
    +    base = base or load_config(main_root(root))[0]["git"]["base"]
         out = _context_report(root, base)
         if out is None:
             print(

### Call 5

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 6

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc -q
Exit: 75
Output:
    413-core-reads-from-one-place: the machine's slots stayed short for 301.1s, so the command didn't run

