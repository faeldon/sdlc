# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1ef6830a-2dd8-42ed-b48f-734434ae51a1
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train/.sdlc/work/596-marshal-plans-the-train && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/land-1.md; cat build/*.gate.md | tail -30
Exit: 0
Stages: 0 0
Output:
        ✔ Validation passed
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f8f37803f2309c7c6fd3363260794f5bb2459a6a
    Untracked: 4
    Changed: ba6ca723444e9495dbcc5669acaf3c817f303c6b12645421ac424cc19d3c6019
    Build: f1e51d26177e7879
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 560.3s, ended 2026-12-26T14:09:30Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git diff --stat ac13948a0fac4814b25c4ba099f43a3f9c96beb7...HEAD
Exit: 0
Output:
     plugins/factory/scripts/patch_round.py             |    9 +-
     plugins/factory/scripts/train.py                   |  689 +-
     plugins/factory/skills/land/SKILL.md               |   17 +-
     plugins/factory/skills/land/resume.md              |   22 +-
     scripts/retro.py                                   |    5 +-
     scripts/run_records.py                             |   57 +
     tests/prompts/marshal-fault.txt                    |   23 +
     tests/prompts/marshal-plan.txt                     |   16 +
     tests/test_land.py                                 |   63 +-
     tests/test_metrics.py                              |   29 +
     tests/test_modules.py                              |    2 +
     tests/test_patch_lifecycle.py                      |   15 +
     tests/test_patch_round.py                          |   42 +
     tests/test_prompts.py                              |   48 +
     tests/test_retro.py                                |   26 +-
     tests/test_skills.py                               |    2 +
     tests/test_train.py                                |  971 ++-
     tests/test_train_lifecycle.py                      |   11 +
     tests/train_driver.py                              |   27 +-
     89 files changed, 13949 insertions(+), 81 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train && cat plugins/factory/agents/marshal.md | head -70; grep -n "marshal" plugins/factory/README.md | head -30; grep -n "marshal" plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md; grep -n -A12 "def _round_diffs" plugins/factory/scripts/train.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/resume.md:42:**The marshal.** With two or more changes live, the train calls the marshal (step `marshal`,
    plugins/factory/skills/land/resume.md:43:`agent <NNN> --task marshal`, a fresh session on opus) to plan the order before anything stacks,
    plugins/factory/skills/land/resume.md:46:checks its ruling, records it in `runs/marshal-<k>.checked.md` beside the reply, and acts on it:
    plugins/factory/skills/land/resume.md:48:`cause` `marshal`, which the loop makes itself, the change's reason naming `/sdlc-factory:build
    plugins/factory/skills/land/resume.md:49:<NNN>`, then `/sdlc-factory:land <NNN>`; a `STOP` is a train `stop`, its reason the marshal's
    plugins/factory/skills/land/resume.md:52:the file, as a forged gate record does. Report each call from the exit JSON's `marshal`: its why,
    plugins/factory/skills/land/resume.md:61:- `eject`, any `cause` but `gate` or `marshal`: the person chose to leave the change out and go on:
    486:def _round_diffs(
    487-    tree: Path, folder: Path, rounds: dict[int, dict], back: str, tmp: Path
    488-) -> tuple[list[tuple[int, Path]], str | None]:
    489-    """Each done patch round of `rounds` (a train's), oldest first, as `(round, file)`:
    490-    its diff from its ask's `BASE-TREE` to its done record's `DONE-TREE`, outside the change
    491-    folders, written into `tmp`; one that changed nothing left out. Each round's own diff, by
    492-    581's D1, in place of R15's diff from the first train round's `BASE-TREE` to the stacked tip:
    493-    so a change below it, or a move of the base, isn't carried with it. All checked to apply
    494-    three-way on `back` in an index of their own, so a put back that can't carry them resets
    495-    nothing. Or why not, naming the rounds."""
    496-    work = factory.work_rel(tree)
    497-    out: list[tuple[int, Path]] = []
    498-    for k in sorted(set(factory.done_patches(tree, folder)) & set(rounds)):

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train && SDLC_CPUS=2 timeout 800 uv run --quiet --group dev pytest -q -n 2 tests/test_train.py -k "marshal or ruling or put_back or order_ruling or plan_ or loop or second_resolution or who_broke or train_of_one or step_memos" 2>&1 | tail -15; SDLC_CPUS=2 uv run --quiet --group dev pytest -q tests/test_patch_round.py -k marshal 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................                                   [100%]
    38 passed in 84.11s (0:01:24)
    .                                                                        [100%]
    1 passed, 45 deselected in 8.96s

### Call 5

Command:
    grep -n "^## Step" plugins/factory/skills/land/SKILL.md; sed -n 399,403p plugins/factory/README.md
Exit: 0
Output:
    50:## Step 0 — The batch (mechanical, no confirmation needed)
    117:## Step 1 — Show it
    172:## Step 2 — WAIT for explicit approval
    218:## Step 3 — The train, unattended
    358:## Step 4 — Report and stop
    reviewer runs on sonnet at either depth and tier, but the security reviewer, which runs on opus
    like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
    sonnet, its runs recorded under its own role, apart from the builder's; the marshal runs on opus,
    since a train acts on its rulings with no question, and it is called rarely. The supervisor runs on
    whatever model your session does.

