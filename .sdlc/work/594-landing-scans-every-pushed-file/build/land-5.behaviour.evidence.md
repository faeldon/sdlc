# Evidence: reviews/land-5/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 38fb637d-16e0-44ed-b625-862deb09531a
Task: land-review

### Call 1

Command:
    git diff --stat eb4ee44bcb16acefdc6a08fcf61846b97b2ca58e...HEAD && ls .sdlc/work/594-*/ .sdlc/work/594-*/build && cat .sdlc/work/594-*/intent.md && cat .sdlc/work/594-*/checks.md
Exit: 1
Output:
    - The scan reads only the files the landing would push: never the whole repo, and never a change
      worktree's untracked files.
    - The terms never leave the machine: nothing sends `.sdlc/terms.local` to a runner.
    - A file that isn't UTF-8 text is skipped, as `forbidden_lines()` skips one today.

    ## Open questions

    - Does the change-number shape (`work/NNN`) apply to code and docs outside change folders, as
      `tests/test_nothing_local.py` applies it to the whole repo? Recommended: yes, the same shapes
      everywhere, matching the test.

    ## Approach

    In `train.leak_lines()`, after the change folders, list the files the stacked tip changes against
    the base branch (`git diff --name-only -z <base>...<tip>`, the paths outside `work_rel()`), and run
    the same shapes over each through a `forbidden_lines()` variant that takes a list of paths. Report
    each hit as `<path>:<line>`. In `_leak_output()`, word a non-folder hit's way on as a fix in the
    change, with no `defuse`. Add the test above, beside 484's leak tests, with a scratch terms file
    in the test repo's main checkout.
    (eval):1: no matches found: .sdlc/work/594-*/checks.md

### Call 2

Command:
    head -30 .sdlc/work/594-*/build/land-5.gate.md; git diff eb4ee44bcb16acefdc6a08fcf61846b97b2ca58e...HEAD -- plugins/factory/scripts tests
Exit: 0
Output:
    --- a/tests/test_train_lifecycle.py
    +++ b/tests/test_train_lifecycle.py
    @@ -509,7 +509,7 @@ def _leaks(root: Path, run) -> list[str]:
         for name in ("007-below", NAME):
             text = "/".join(("", "Users", "someone", "notes")) + "\n"
             (root / ".sdlc" / "work" / name / "notes.md").write_text(text, encoding="utf-8")
    -    return factory.train.leak_lines(root, _folder(root))
    +    return factory.train.leak_scan(root, _folder(root))[0]


     def _judged(root: Path, run) -> str:
    @@ -574,7 +574,7 @@ MEMBER_READERS = {
                 factory.train.train_gating(root, _folder(root), "gate"),
                 lambda: (root / ".sdlc/work/007-below/runs/land-step.md").is_file()),
             _by_live(True, False)),
    -    "train.leak_lines": (
    +    "train.leak_scan": (
             _leaks, _by_live([f"007-below/{LEAK}", f"{NAME}/{LEAK}"], [f"{NAME}/{LEAK}"])),
         "train._clearance_now": (
             lambda root, run: "no train under way" in factory.train._clearance_now(

### Call 3

Command:
    grep -n "^## Attempt\|^Verdict\|^Scope\|^Command" .sdlc/work/594-*/build/land-5.gate.md; uv run --group dev pytest -q -n 2 tests/test_train.py -k "pushed_file or git_cannot or leak" 2>&1 | tail -8
Exit: 0
Output:
    3:## Attempt 1
    5:Verdict: FAIL
    6:Command: ./check.sh --remote
    98:## Attempt 2
    100:Verdict: PASS
    101:Command: ./check.sh --remote
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 9.63s

