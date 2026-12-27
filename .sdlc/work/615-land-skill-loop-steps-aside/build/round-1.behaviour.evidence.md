# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 24a3df2e-3612-48c3-a34e-fdf46c44adb9
Task: review

### Call 1

Command:
    cd .sdlc/work/615-land-skill-loop-steps-aside && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -100; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Build: 958344c8c431b0d8
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 272.5s, ended 2026-12-27T01:53:30Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: d2cc8acd348c7555470c6d8aabd2515ce73a161d
    Untracked: 1
    Changed: 79d4ee8ecb1468d1753e213fc828739b4804cfbec188150d594fe55014ee3f90
    Build: b91af68bbaedab8b
    Exit: 0

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/615-land-skill-loop-steps-aside && d=plugins/factory/skills/land; git status --short | head; B=$(git merge-base HEAD main 2>/dev/null || git merge-base HEAD origin/main); echo $B; wc -c $d/SKILL.md $d/steps.md; git show $B:$d/SKILL.md | wc -c; head -12 $d/steps.md; grep -n 'steps.md' $d/SKILL.md; grep -n '33_000' tests/test_skills.py; git diff $B --stat | tail -8
Exit: 0
Output:
       33564 total
       32977
    # Land — what the loop does

    Read when the loop's exit JSON or the train's reading names a step to report, or the person asks
    what one does. A reference to `SKILL.md`'s Step 3: `train --run` takes each of these steps itself,
    and no command here is the session's to run.

    ## The steps

    **What the loop does.** It reads the train, takes the one step the reading names through the
    command the script pins for it, and reads again, writing each step to the change's
    `runs/land-step.md` for the board. It never commits, rebases or pushes but through those
    commands, and only one loop runs at a time (the run lock). The steps:
    263:`marshal`, `eject`, `review`, `accept`, `checks`, `close`). `steps.md` says what each does: read it
    1884:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
     plugins/factory/skills/land/SKILL.md | 88 ++----------------------------------
     tests/test_retro.py                  |  4 +-
     tests/test_skills.py                 | 11 +++--
     3 files changed, 15 insertions(+), 88 deletions(-)

### Call 3

Command:
    d=plugins/factory/skills/land; for b in commit stack resolve gate build patch marshal eject review accept checks close; do printf "$b steps:%s skill:%s\n" $(grep -cF -- "- **\`$b\`**" $d/steps.md) $(grep -cF -- "- **\`$b\`**" $d/SKILL.md); done; tr -s '[:space:]' ' ' < $d/steps.md | grep -c 'What the loop does\.\*\*'; tr -s '[:space:]' ' ' < $d/SKILL.md | grep -cF '`steps.md` says what each does: read it when the loop'; grep -c 'What the loop does' $d/SKILL.md; git diff -- tests | head -60; sed -n 255,268p $d/SKILL.md; head -3 $d/steps.md | grep -c '^---'; grep -nE 'WAIT|sdlc.py ship|git commit' $d/steps.md | head
Exit: 0
Output:
    +        FACTORY / "skills" / "land" / "steps.md",
             FACTORY / "README.md",
             FACTORY / "agents" / "spec-writer.md",
             FACTORY / "prompts" / "spec.md",
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
    ```

    Say `landing <NNN-slug, …> in the background` and end the turn. The person cancels it with
    `train --cancel` (after the step in flight) or by killing the task; a rerun resumes either.

    **The loop takes each step itself** (`commit`, `stack`, `resolve`, `gate`, `build`, `patch`,
    `marshal`, `eject`, `review`, `accept`, `checks`, `close`). `steps.md` says what each does: read it
    when the loop's exit JSON or the train's reading names a step to report, or the person asks what
    one does.

    **When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
    has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.
    0
    25:  its entry id under `Carried forward:`), and ticks each assumed decision confirmed. Then it sets the impact the person gave, else the approver's, runs `sdlc.py ship` (stamped

