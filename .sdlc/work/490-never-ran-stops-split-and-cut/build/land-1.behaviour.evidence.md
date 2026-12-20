# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6b9c0289-0af5-481e-bde4-ff5333657a3d
Task: land-review

### Call 1

Command:
    git diff 6a4a07452527275a2701b3056bbae99381c0dd09...HEAD --stat && ls .sdlc/work/490-never-ran-stops-split-and-cut
Exit: 0
Output:
     plugins/factory/scripts/factory.py                 |   44 +
     scripts/factory_records.py                         |   53 +-
     scripts/retro.py                                   |   28 +-
     tests/test_evidence_record.py                      |  205 ++
     tests/test_factory_agent.py                        |  184 ++
     tests/test_modules.py                              |    8 +-
     tests/test_retro.py                                |  113 +
     50 files changed, 4814 insertions(+), 86 deletions(-)
    build
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut/.sdlc/work/490-never-ran-stops-split-and-cut && cat checks.md && sed -n 1,171p spec.md
Exit: 0
Output:
    - **Nothing about a project or a workspace.** The test data uses neutral commands (`tests/test_x.py`), and the record holds `<path-to-clone>`, never a home path (R3).
    - **REVIEW.md, "A reader of what an agent writes, built for one shape".** R6's and R8's tests use the two shapes this session actually produced, a piped pytest with `2>&1` and a three-command `ruff`/`pytest` chain, plus the `;`, `||`, `|` a

    ## Alternatives rejected

    - **Putting the citation on the `runs/mend-causes` line.** `autonomy_counts()` splits each line at its last space, and a command holds spaces and newlines. Changing that line's format would change what an existing record means, which is alw
    - **The script giving the agent its recorded calls to cite from.** The record is written only after the session ends, so the earliest the calls could reach a session is its mend. That would cut reasks, not the stops M33 counts. A fresh mend
    - **A `Stop` hook that judges the evidence inside the session.** It would read the session's transcript outside the change's records (the intent's Constraint), and it would add a second factory hook.
    - **Looser matching for composed commands:** ignoring a leading `cd`, dropping a trailing `| tail`, matching by prefix. Each one lets a command that never ran as cited pass, against the Constraint.
    - **Reading `;`, `||` and `|` citations as their parts.** A later pipe stage reads the earlier stage's output, `||` claims its right side ran only if its left failed, and the builder's prompt already forbids `;`. Only `&&` claims "each of t
    - **Working out the shapes in the retrospective from `cited` and `named` alone.** `named` holds only the calls that share the first word, so `pipe` and `chain` can't be told apart from it. The judge has all of the session's calls at refusal
    - **Removing the check, the subtraction.** It is what keeps a reply's evidence true (292), and the intent rules it out. What this change removes instead is the gap between what an agent ran and what it cites: on the builder's side by readin
    - **Recording every evidence refusal, not just never-ran.** Not asked for. `runs/mend-causes` already counts the other causes.

    ## Verification

    - `./check.sh`: ruff and the format check are clean, pytest is green with the new tests among those collected, and `claude plugin validate --strict` passes.
    - `uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py -q -n auto`: green. R5–R10 and R1–R4, R7 fail on a revert of their code.
    - `factory.py accept` on `checks.md`: both sections (R11, R14) exit 0.
    - Yours to check: across the next window's factory runs, which are paid sessions, read `autonomy.spurious_stops.never_ran` in the next retrospective. Healthy means `by_shape` filled for each never-run mend after this lands (`unshaped` only

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut && uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 57%]
    ........................................................................ [ 65%]
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    .............                                                            [100%]
    877 passed in 280.26s (0:04:40)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut && f=plugins/factory/agents/reviewer-behaviour.md; tr -s '[:space:]' ' ' < "$f" | grep -cF '`## Evidence` holds only calls this session made, each copied from the call as it was sent'; tr -s '[:space:]' ' ' < "$f" | grep -cF 'never a command composed for the person, such as a `cd <path-to-clone> && …` line, a script you didn'; tr -s '[:space:]' ' ' < "$f" | grep -cF 'or a pipe or a flag added after the run'; tr -s '[:space:]' ' ' < "$f" | grep -cF 'A command for the person to try goes under `## Notes`, with no `$ `'
Exit: 0
Output:
    1
    1
    1
    1

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut && grep -cF '`never_ran`' docs/REFERENCE.md; grep -cF '`by_shape`' docs/REFERENCE.md; grep -cF '`unshaped`' docs/REFERENCE.md; grep -cF 'runs/never-ran.jsonl' docs/RETRO-SCORECARD.md; grep -cF 'runs/never-ran.jsonl' plugins/factory/README.md; grep -cF 'A chain read as its commands (490 R8)' plugins/factory/scripts/evidence.py; grep -cF 'Never-ran shapes (490 R1, R6)' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1

## Run 2

Session: 44ce4fc3-2064-4b9c-83ff-6e4917f72b42
Task: land-mend
Replaced: 56e3d84856800706

### Call 1

Command:
    uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -q -n "${SDLC_CPUS:-2}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 41%]
    ........................................................................ [ 49%]
    ........................................................................ [ 57%]
    ........................................................................ [ 65%]
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    .............                                                            [100%]
    877 passed in 282.75s (0:04:42)

### Call 2

Command:
    git diff --stat 6a4a07452527275a2701b3056bbae99381c0dd09...HEAD | tail -15; ls .sdlc/work/490-never-ran-stops-split-and-cut
Exit: 0
Output:
     plugins/factory/scripts/factory.py                 |   44 +
     scripts/factory_records.py                         |   53 +-
     scripts/retro.py                                   |   28 +-
     tests/test_evidence_record.py                      |  205 ++
     tests/test_factory_agent.py                        |  184 ++
     tests/test_modules.py                              |    8 +-
     tests/test_retro.py                                |  113 +
     50 files changed, 4814 insertions(+), 86 deletions(-)
    build
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

