# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bd6c75c8-60e1-47e3-af8f-4cd4560dd37f
Task: review

### Call 1

Command:
    cd .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150
Exit: 75
Output:
    415-landing-follow-ups-ignore-retry-and-behind: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less
    1853b971 The train's plain reading asks git less
    c4e3e395 Retire 2026-12-15-14
    cf42efcb Retire 2026-12-17-1

### Call 3

Command:
    git status --short | head; git log --oneline main..HEAD | head
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/

### Call 4

Command:
    git diff -- plugins tests/test_modules.py | head -600
Exit: 0
Output:
    +Its `brought_up` names each far-behind change it brought up to date, and `left_out` each one git
    +couldn't, with why: say each in a line. A change left out is ejected from the start; the rest
    +begin.
    +
     And start the loop with the Bash tool's `run_in_background`:

     ```bash
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index fa723c70..f89a4b32 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -178,6 +178,8 @@ LANDING_NAMES = {
         "checks_sha",
         # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
         "cmd_precheck",
    +    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    +    "_unlanded",
     }

     # 171 R1: the build loop's one reading, and every function only it calls.

### Call 5

Command:
    ls .sdlc/work/415-*/ .sdlc/work/415-*/build 2>&1
Exit: 0
Output:
    .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/:
    build
    checks.md
    intent.md
    notes.md
    plan.md
    runs

    .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 6

Command:
    git diff -- tests/test_land.py | grep -E '^\+def test_' 
Exit: 0
Output:
    +def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    +def test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was(tmp_path, capsys):
    +def test_a_path_the_base_ignores_is_never_unreviewed(tmp_path, capsys) -> None:
    +def test_a_retried_fix_commit_says_the_fix_once(tmp_path, capsys, monkeypatch) -> None:

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "far_behind or base_ignores or retried_fix or brought_up" 2>&1 | tail -15
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 265 deselected in 43.64s

### Call 8

Command:
    grep -n "def _say_fixed" -A40 plugins/factory/scripts/landing.py | head -70
Exit: 0
Output:
    2806-def _fix_untracked_path(folder: Path, n: int) -> Path:
    2807-    """Where `land-fix --ask` lists the untracked paths outside change `folder` as landing round
    2808-    `n` opened, one a line, beside the round's ask file (252)."""
    2809-    return folder / "build" / f"land-{n}.untracked"
    2810-
    2811-
    2812-def _fix_made_path(folder: Path, n: int) -> Path:
    2813-    """Where `land-fix --commit` lists the paths it amended in for landing round `n`, one a line,
    2814-    vouched and amended in with them, so a rerun after the amend knows the fix was made (415)."""
    2815-    return folder / "build" / f"land-{n}.fixed"
    2816-
    2817-
    2818-def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:
    2819-    """The untracked paths in `_status_entries()`'s `entries` for worktree `root` outside change
    2820-    `folder` and `STATE_FILES`, but those the base branch ignores (`_base_ignored()`, 405): the
    2821-    files a fix at landing must tell apart, the builder's own new ones from strays (252), and what
    2822-    `_ship_args()` weighs at the landing (298 R7)."""
    2823-    found = _all_untracked_outside(entries, folder, root)
    2824-    ignored = _base_ignored(root, found)
    2825-    return [p for p in found if p not in ignored]

