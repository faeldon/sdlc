# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: acb47cf4-f01d-4748-a810-d0e0c9cb9780
Task: land-review

### Call 1

Command:
    cd .sdlc/work/406-no-build-after-the-decision-goes-unreviewed && ls && cat intent.md | head -80; git diff c3089ae35c4d41997075d2e6e5122d1ff1927862...HEAD --stat
Exit: 0
Output:
     .../runs/machine-use.jsonl                         |  79 +++
     .../runs/machine-waits.jsonl                       |  76 +++
     .../runs/mend-causes                               |   1 +
     .../runs/mended                                    |   1 +
     .../runs/reviewer-behaviour.sessions               |   3 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/spec-draft.md                             | 207 +++++++
     .../runs/spec-questions.md                         |  20 +
     .../runs/spec-writer.sessions                      |   1 +
     .../runs/step.md                                   |   6 +
     .../spec.md                                        | 207 +++++++
     plugins/factory/README.md                          |  10 +-
     plugins/factory/scripts/factory.py                 |  22 +
     plugins/factory/scripts/run_state.py               |   8 +
     plugins/factory/skills/build/SKILL.md              |   8 +
     tests/test_factory_decisions.py                    | 111 ++++
     tests/test_factory_loop.py                         |  74 +++
     50 files changed, 2508 insertions(+), 1 deletion(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed && git diff c3089ae35c4d41997075d2e6e5122d1ff1927862...HEAD -- plugins tests; cat .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/checks.md; grep -n "^R[0-9]" .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/spec.md | head -30
Exit: 0
Output:
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The build skill says what an answer after the decision does

    The paragraph is prose in a skill (406 R9): only an edit that takes it out could fail this.

    ```sh
    span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' '; }
    span | grep -qF 'An answer after the decision.' && span | grep -qF '`decided` refuses once `decision.md` is in' && span | grep -qF '`/sdlc-factory:decide <NNN>` records and asks that line after handback' && span | grep -qF 'an ESCALATE goes
    ```

    ## The factory README says what an answer after the decision does

    Both sentences are prose in the README (406 R10): only an edit that takes them out could fail this.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A default you answer after the approver'"'"'s decision never resumes the builder' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A builder report written after
    ```

### Call 3

Command:
    head -15 .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/build/round-2.gate.md; uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_the_decision or 369 or restart_archives" 2>&1 | tail -5
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: e216a69daf4173cf
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 427.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 34.96s

### Call 4

Command:
    awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | wc -l
Exit: 0
Output:
          46

