# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2adcb3e6-06f9-4658-bdb3-84c88c5171e0
Task: review

### Call 1

Command:
    cd .sdlc/work/518-ready-wait-has-a-cause && ls && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 54999b2a08638a3030475ef4b4052238b34d6ab8
    Changed: 6a3986b3a24b176a8a14f6d8d246797b7e07f36e3391825f91466c39b132ddbe
    Build: 371f4ba9ab274b50
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 282.5
    Waited: 80.4
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause && uv run --group dev pytest -q -n 2 tests/test_metrics.py tests/test_retro.py -k "late or handback or depends or handed" tests/test_archive.py tests/test_factory_loop.py 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 6.62s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause && grep -n 'wait_depends\|wait_handed' scripts/metrics.py | head; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o 'rows, and a handback row, {"mark": "handback"\|rows and its handback row, which close reads'
Exit: 0
Output:
    158:`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait), `wait_depends` (a `depends_on:`
    159:change not yet closed, to its `Close` commit, from 518) and `wait_handed` (since the latest
    165:`wait_pool` and `wait_memory`, and one from before 518 neither `wait_depends` nor `wait_handed`,
    rows, and a handback row, {"mark": "handback"
    rows and its handback row, which close reads

## Run 2

Session: bd4d3052-a166-44b3-9eaa-7dffb14ea712
Task: mend
Replaced: 7b4c35b33eb8f634

### Call 1

Command:
    ls .sdlc/work/518-ready-wait-has-a-cause .sdlc/work/518-ready-wait-has-a-cause/build; cat .sdlc/work/518-ready-wait-has-a-cause/intent.md | head -80
Exit: 0
Output:
    defines for extension. Where a cause needs a record that doesn't exist yet (when the person was
    first told a change was ready, say), it adds that record too. Nothing is removed: `rest` stays,
    holding whatever no record explains.

    ## Affected

    - **Area:** close's `measure` step and the retrospective's figures.
    - **Files & components:** `scripts/metrics.py` (`READY_CAUSES`, `READY_TIMED`, `ready_split()`, the
      module docstring's trailer contract, `lead_trailer()`); `scripts/closing.py` (`_ready_split()`,
      `_lead_marks()`); `scripts/run_records.py`, if a new record is read there; `scripts/retro.py`
      (`READY_SPLIT` and its labels); the factory, if it must start writing a mark (for example
      `plugins/factory/scripts/factory.py` or `holding.py`); `docs/REFERENCE.md`, *Metrics*;
      `tests/test_metrics.py`, `tests/test_retro.py` and the close tests.
    - **Downstream:** every `Close` commit from now on; the retrospective's reading of older ones,
      which must not change; the board, if it shows a ready card's wait.
    - **Contracts:** the `Sdlc-*` trailer format, which is extended and never redefined (AGENTS.md,
      *Metrics*); `run_records.py` as the one reader of a factory run's records, kept pure;
      `closing.py` as a `[review] sensitive` path; measuring never refuses (`Sdlc-Coverage`).

    ## Constraints

### Call 2

Command:
    uv run --group dev pytest -q -n 2 tests/test_metrics.py tests/test_retro.py -k "late or handback or depends or handed" tests/test_archive.py tests/test_factory_loop.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 6.58s

### Call 3

Command:
    grep -n 'wait_depends\|wait_handed' scripts/metrics.py
Exit: 0
Output:
    158:`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait), `wait_depends` (a `depends_on:`
    159:change not yet closed, to its `Close` commit, from 518) and `wait_handed` (since the latest
    165:`wait_pool` and `wait_memory`, and one from before 518 neither `wait_depends` nor `wait_handed`,

### Call 4

Command:
    grep -c 'rows, and a handback row, {"mark": "handback"' plugins/factory/README.md; grep -c 'handback row' plugins/factory/README.md; cat .sdlc/work/518-ready-wait-has-a-cause/checks.md; git status --short | head
Exit: 0
Output:
    ## The handback mark is documented

    `metrics.py`'s trailer contract names both new fields, and the factory README's file list and its
    *What sdlc reads and writes of the factory's* name the handback row; only an edit that drops one
    could fail it.

    ```sh
    grep -qF '`wait_depends`' scripts/metrics.py && grep -qF '`wait_handed`' scripts/metrics.py && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows, and a handback row, {"mark": "handback"' && tr -s '[:space:]' ' ' < plugins/f
    ```
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_archive.py
     M tests/test_factory_loop.py
     M tests/test_metrics.py

### Call 5

Command:
    grep -n -B1 -A1 'handback' plugins/factory/README.md
Exit: 0
Output:
    759-`stage: test`: it names that `build/round-<N>.md`, which no gate or reviewer has read, and its way
    760:out is `/sdlc:ship <NNN>`, which reviews the change afresh. Never `handback` or `done` on it.
    761-
    --
    854-  supervisor writes no answer then, and `/sdlc-factory:decide NNN` records and asks it after
    855:  handback, while an ESCALATE goes back to build instead, with `/sdlc-factory:build NNN`. An
    856-  answer already written stays in the ledger unbuilt, since `agent --task decided` refuses once
    --
    1163-  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
    1164:                                handback row, {"mark": "handback", "at": <stamp>}, each time
    1165-                                stage <NNN> test hands it back, for close's split of ready_wait
    --
    1542-`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,
    1543:`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
    1544-waited out (`park --wait`) or cleared past its deadline (`park --clear`); a Tier 1 change upgraded
    --
    1678-- **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
    1679:  `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
    1680:  (`run_records.handbacks()`, 518), and, for the hand gate, the base branch's
    1681-  `[machine] slots` (never `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and

