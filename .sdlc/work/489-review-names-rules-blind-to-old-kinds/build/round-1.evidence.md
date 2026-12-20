# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6411879f-3811-4176-99a2-346cb6a23626
Task: build

### Call 1

Command:
    ls .sdlc/work/489-review-names-rules-blind-to-old-kinds && cat .sdlc/work/489-review-names-rules-blind-to-old-kinds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - The bullet goes under Pass 1's existing list, not under a new heading.
    - It restates nothing in `guide/review.md`.

    ## Open questions

    None.

    ## Approach

    Add the bullet, as worded in the Outcome, to the end of `## Pass 1 — Correctness` in
    `.sdlc/REVIEW.md`, after "Two versions of the plugin's code in one run", wrapped as the file wraps.
    Run the gate, `tests/test_defaults.py` included, to show the doc still holds only this repo's
    answers.
    ?? .sdlc/work/489-review-names-rules-blind-to-old-kinds/
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 2

Command:
    grep -n "^#\|Two versions of the plugin" .sdlc/REVIEW.md
Exit: 0
Output:
    1:# Review
    9:## Pass 1 — Correctness
    11:### The ways this repo's code fails
    91:- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, a
    97:## Pass 2 — Contract

### Call 3

Command:
    awk '/^## Pass 1/{p=1} /^## Pass 2/{p=0} p' .sdlc/REVIEW.md | tr -s '[:space:]' ' ' | grep -qF '**A new rule blind to a kind already there.** A reading over the decision ledger, a run'"'"'s records or a change'"'"'s stages'; echo "exit $?"
Exit: 0
Output:
    exit 1

### Call 4

Command:
    awk '/^## Pass 1/{p=1} /^## Pass 2/{p=0} p' .sdlc/REVIEW.md | tr -s '[:space:]' ' ' | grep -qF '**A new rule blind to a kind already there.** A reading over the decision ledger, a run'"'"'s records or a change'"'"'s stages'
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --group dev pytest -q tests/test_defaults.py -n "${SDLC_CPUS:-2}"
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 22ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 32.22s

