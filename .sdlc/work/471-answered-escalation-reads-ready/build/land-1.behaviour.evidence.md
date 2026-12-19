# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d2bbd6ea-91e1-4cc7-817b-66fd90edc14f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/471-answered-escalation-reads-ready .sdlc/work/471-answered-escalation-reads-ready/build; git diff e9beccdd4bf523d3b3c8542161f17fb2e11eb342...HEAD --stat
Exit: 0
Output:
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  79 +++
     .../runs/machine-waits.jsonl                       |  50 ++
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   3 +
     .../runs/session-start.jsonl                       |  11 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   6 +-
     plugins/factory/README.md                          |   3 +-
     plugins/factory/agents/approver.md                 |   3 +-
     plugins/factory/scripts/factory.py                 |  13 +-
     scripts/factory_records.py                         |  26 +-
     scripts/sdlc.py                                    |  18 +-
     tests/test_board.py                                |  30 +
     tests/test_factory_decisions.py                    |  18 +
     tests/test_sdlc.py                                 |  15 +-
     52 files changed, 2174 insertions(+), 18 deletions(-)

### Call 2

Command:
    cat .sdlc/work/471-answered-escalation-reads-ready/checks.md; git diff e9beccdd4bf523d3b3c8542161f17fb2e11eb342...HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
                 needs.append("gate it green")
             unfiled = any(r["kind"] in ("look", "reconsider") and not r.get("filed") for r in reasons)
    -        if (not reasons and not rec.get("ledger_lines")) or unfiled:
    +        # Reasons naming ledger lines the person has all answered leave nothing to read (471).
    +        refs = rec.get("refs") or []
    +        answered_refs = bool(refs) and all(r.get("ticked") for r in refs)
    +        if (not reasons and not rec.get("ledger_lines") and not answered_refs) or unfiled:
                 needs.append("read the escalation")
         elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
             needs.append("approve its spec")
    @@ -7809,7 +7814,8 @@ def decide_step(rec: dict) -> str | None:

     def answered(rec: dict) -> bool:
         """An escalation the person has answered: an ESCALATE at `test` that needs nothing more, which
    -    `needs_of()` allows only with a ledger line or a reason, every line ticked, every gate reason
    +    `needs_of()` allows only with a ledger line, a reason or a `D<n>` reason's ticked line (471),
    +    every line ticked, every gate reason
         cleared by a current green hand gate, and any `Reconsider` section's line answered."""
         # A ship under way holds back the escalation's needs, which answers none of them.
         unshipped = {**rec, "shipping": None}

### Call 3

Command:
    git diff e9beccdd4bf523d3b3c8542161f17fb2e11eb342...HEAD -- tests | grep '^+def test' ; head -20 .sdlc/work/471-answered-escalation-reads-ready/build/round-3.gate.md; tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -c 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: cba2f71fab57cfa9
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 230.5
    Waited: 5.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    1

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_factory_decisions.py -k "answered_lines_is_ready or none_finding" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 5.29s

