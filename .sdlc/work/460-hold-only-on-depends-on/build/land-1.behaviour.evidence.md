# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9329a50f-827e-4e7f-98f7-19306871a1e1
Task: land-review

### Call 1

Command:
    cd .sdlc/work/460-hold-only-on-depends-on && ls; cat intent.md | head -60; cat checks.md; cat build/round-*.gate.md | tail -20; git diff --stat a967ec6e1730471521e7a13376ebaa055236a0eb...HEAD
Exit: 0
Output:
     .../460-hold-only-on-depends-on/runs/land-step.md  |   6 +
     .../runs/machine-use.jsonl                         |  53 ++
     .../runs/machine-waits.jsonl                       |  42 ++
     .../work/460-hold-only-on-depends-on/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../460-hold-only-on-depends-on/runs/spec-draft.md | 163 +++++
     .../runs/spec-questions.md                         |  10 +
     .../runs/spec-writer.sessions                      |   1 +
     .../work/460-hold-only-on-depends-on/runs/step.md  |   6 +
     .sdlc/work/460-hold-only-on-depends-on/spec.md     | 163 +++++
     plugins/factory/README.md                          |  19 +-
     plugins/factory/scripts/holding.py                 | 100 +++-
     plugins/factory/skills/build/SKILL.md              |  28 +-
     tests/test_holding.py                              | 195 ++++--
     37 files changed, 1966 insertions(+), 102 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/460-hold-only-on-depends-on && grep -n "^R[0-9]*\|^## " .sdlc/work/460-hold-only-on-depends-on/spec.md | head -40; sh -c "$(sed -n '/^```sh/,/^```/p' .sdlc/work/460-hold-only-on-depends-on/checks.md | sed '1d;$d')" ; echo check=$?
Exit: 0
Output:
    16:## Requirements
    20:R1. `waits_on()` gives a wait `hold: true` only when its `why` holds `depends_on`, or one of its `overlap` paths is `unread`. An `edits` wait whose open change edits a function the texts name gets `hold: false`, and its measure still lis
    22:R2. A shared path git couldn't read still holds. A path the open change deleted is measured with every named span it had on `touched`, and no longer holds. Check: `test_an_unread_path_holds_and_a_deleted_one_is_measured`, the rewrite of
    24:R3. The measure is unchanged. `overlap_of()` returns the same nine fields with the same values, and `wait_text()` still words a touched path `same code: <symbols>`. Check:
    31:R4. Take a change whose only waits are `edits` overlaps, at least one in the same code. Its question offers `yes` first, and `hold.first` is false. Its answers are the plain question's. `hold.typed` ends with `hold.answer` and then `hold
    33:R5. With no overlap in the same code, the question and preview are word for word what they are today. Check: `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed` (302 R9) passes unedited.
    35:R6. Take a change with a `depends_on:` wait on 288 and a same-code `edits` wait on 289:
    42:R7. An approving hold's yes is not spent by a new `edits` wait, same code or not. With every id the hold waits on closed, and only a new overlapping change opened since the yes:
    49:R8. An approving hold's yes is still voided by a new wait whose `hold` is true:
    55:R9. The `runs/held.md` record keeps its shape and how it is read:
    65:R10. The rule is stated where it is read:
    79:## Design
    126:## Contracts touched
    137:## Alternatives rejected
    146:## Verification
    148:Run with no person present:
    check=0

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_holding.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 43.28s

### Call 4

Command:
    sed -n 146,163p .sdlc/work/460-hold-only-on-depends-on/spec.md
Exit: 0
Output:
    ## Verification

    Run with no person present:

        uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py
        ./check.sh

    Healthy output: all pass, ruff and the formatter clean, and `claude plugin validate --strict` passes. In `tests/test_holding.py` these must run and pass:
    - the rewritten R1, R2, R6 and R9 tests;
    - the new `test_a_same_code_overlap_asks_yes_first_and_says_so`;
    - `RELEASE_CASES` with `new edits wait`, `new same-code wait` and `new depends_on wait`.

    The `checks.md` section *The hold rule where it is read* exits 0 when run through `factory.py accept` (or `precheck`, since each line is a `grep -qF`).

    The person's, never a requirement's check:
    - If the factory build skill has eval cases that cover holds, run them with `sdlc.py run-cases`. It is a paid run.
    - Optionally, run `/sdlc-factory:build` on a change whose intent names a function another open change edits. The question should offer `yes` first and say "in the same code as …", and typing `yes, build once <n> land` should still hold it.

