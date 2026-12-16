# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78cb5da8-f765-40db-bb65-16929310d968
Task: review

### Call 1

Command:
    cd .sdlc/work/405-landing-honours-the-base-ignore && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat main...HEAD 2>/dev/null | tail -10
Exit: 75
Output:
    405-landing-honours-the-base-ignore: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/405-landing-honours-the-base-ignore && ls; cat intent.md; cat checks.md 2>/dev/null
Exit: 1
Output:
    ## Constraints

    - The base branch's rules are read from the base's committed tree, never from the change's
      worktree, so a change can't widen its own exemption.
    - No file is deleted or cleaned: a path left out is only not counted.
    - A tracked file stays a tracked edit, whatever any ignore rule says.

    ## Open questions

    - Should the base's nested `.gitignore` files count, or only the root one? The builder reads what
      git itself would apply on the base's tree and says which in `plan.md`.

    ## Approach

    Read the base branch's ignore rules from its tree (its `.gitignore` files, by `git show
    <base>:<path>`, or `git check-ignore` run against a temporary copy of them) once per step, and
    filter the paths `_dirty()` and `_untracked_outside()` return through them before refusing or
    staging. Keep the refusal's wording for whatever is left. Pin it with a scratch repo where the
    base adds an ignore line after the change branched.

### Call 3

Command:
    git diff main...HEAD --stat | tail; git diff main...HEAD -- plugins | head -250; ls .sdlc/work/405-landing-honours-the-base-ignore/build; cat .sdlc/work/405-landing-honours-the-base-ignore/build/round-1.gate.md | head -15
Exit: 0
Output:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: fac4196ffc130c14
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 475.9
    Waited: 416.9
    Tree: unchanged

    Last 80 lines of its output:

### Call 4

Command:
    git status --short | head; git diff HEAD -- plugins tests | head -300
Exit: 0
Output:
    +++ b/tests/test_modules.py
    @@ -1169,6 +1169,8 @@ GIT_OVERRIDES = {
         ("landing.py", "_base_tree"): [
             "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
         ],
    +    # 405: the base's ignore files, judged in a temporary working tree by the repo's own git dir.
    +    ("landing.py", "_base_ignored"): ["{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}"],
     }
     GIT_ENV_GIVEN = {
         ("sdlc.py", "_git_env"): ["git_env(env)"],
    @@ -1248,6 +1250,9 @@ GIT_PASSED = {
         ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
         ("landing.py", "_git_env"): [("git_env", "env"), ("run", "factory.git_env(env)")],
         ("landing.py", "_base_tree"): [("_git_env", "env")] * 2,
    +    ("landing.py", "_base_ignored"): [
    +        ("_git_run", "{'GIT_DIR': gitdir, 'GIT_WORK_TREE': str(where)}")
    +    ],
     }
     # Each wrapper's overrides argument, by position (a keyword `env=` is read for any callee).
     GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3}

### Call 5

Command:
    grep -n '"--leave"\|--leave' scripts/sdlc.py | head; git status --short scripts; grep -n "_dirty" -r plugins scripts tests | head
Exit: 0
Output:
    5469:            f"⚠  --leave {', '.join(unmatched)}: not a path the checkout has uncommitted, so "
    5489:            f"⚠  {', '.join(held)}: left out with --leave but already staged, so it would be "
    5502:                "--leave too\n"
    5514:            "--add PATH to commit it with the change, or --leave PATH to keep it out, and "
    5588:        "--leave", action="append", default=[], metavar="PATH",
    scripts/sdlc.py:5465:    dirty = _dirty_paths(tree)
    scripts/sdlc.py:5777:def _dirty_paths(tree: Path) -> list[str]:
    scripts/sdlc.py:5867:    dirty = _dirty_paths(tree)
    scripts/sdlc.py:6004:    dirty = _dirty_paths(checkout)
    scripts/sdlc.py:6077:        if _dirty_paths(tree):
    scripts/sdlc.py:6411:            if _dirty_paths(tree):
    scripts/sdlc.py:6440:    if _dirty_paths(tree):
    scripts/sdlc.py:7006:        # `-z`, as `_dirty_paths()` reads them: unquoted, so both compare as the same text.
    scripts/sdlc.py:7011:        paths += _dirty_paths(checkout)
    scripts/sdlc.py:11023:    dirty = set(_dirty_paths(root))

### Call 6

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores -q -n 1 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 2.14s

