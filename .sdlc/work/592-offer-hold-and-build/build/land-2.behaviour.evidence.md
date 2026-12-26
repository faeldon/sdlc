# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 779157d7-329d-48dd-bbb8-8d9464aa4390
Task: land-review

### Call 1

Command:
    ls .sdlc/work/592-offer-hold-and-build .sdlc/work/592-offer-hold-and-build/build 2>/dev/null; cat .sdlc/work/592-offer-hold-and-build/intent.md; git diff --stat 96132dc071780415861fe9fdf0bd1d7b7684e2bd...HEAD
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../592-offer-hold-and-build/runs/builder.sessions |   1 +
     .../work/592-offer-hold-and-build/runs/costs.jsonl |   5 +
     .../592-offer-hold-and-build/runs/land-step.md     |   7 +
     .../592-offer-hold-and-build/runs/land-times.jsonl |   4 +
     .../runs/machine-use.jsonl                         |  47 +
     .../runs/machine-waits.jsonl                       |   2 +
     .sdlc/work/592-offer-hold-and-build/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .sdlc/work/592-offer-hold-and-build/runs/step.md   |   6 +
     plugins/factory/README.md                          |  14 +-
     plugins/factory/scripts/holding.py                 |  53 +-
     plugins/factory/skills/build/SKILL.md              |  16 +-
     plugins/factory/skills/build/hold.md               |   3 +-
     tests/test_holding.py                              |  92 +-
     34 files changed, 1763 insertions(+), 67 deletions(-)

### Call 2

Command:
    cat .sdlc/work/592-offer-hold-and-build/build/land-2.gate.md | head -30; ls .sdlc/work/592-offer-hold-and-build/checks.md; git diff 96132dc071780415861fe9fdf0bd1d7b7684e2bd...HEAD -- plugins/factory/scripts/holding.py
Exit: 0
Output:
    @@ -208,7 +225,8 @@ def held_lines(waits: list[dict], hold: dict) -> list[str]:
         """The hold's `⚠ ` lines for the short question (499 R4), from what `held_question()` reads:
         each wait that holds, by `wait_text()`, and that `hold.answer` starts the run (or drafts the
         spec, for `hold.approves` `spec`) once they all close; then each overlap, in the same code as
    -    the open change's symbols (`same_code()`) or not in the same code, absorbed by the train."""
    +    the open change's symbols (`same_code()`) or not in the same code, absorbed by the train, and,
    +    with overlaps alone, that `hold.answer` holds instead, with the recommendation (592)."""
         spec_on_release = hold["approves"] == "spec"
         holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
         lines = [f"Waits on {w['change']} ({wait_text(w)}), not yet closed." for w in holding]
    @@ -229,6 +247,11 @@ def held_lines(waits: list[dict], hold: dict) -> list[str]:
             lines.append(
                 f"Overlaps {w['change']} ({wait_text(w)}), {where}: the landing train absorbs it."
             )
    +    if not holding:
    +        lines.append(
    +            f"Or `{hold['answer']}` sets depends_on: and starts this run once they all close, "
    +            f"with no second question. {_recommended(waits)}"
    +        )
         return lines

### Call 3

Command:
    uv run --group dev pytest tests/test_holding.py -q -n 2 2>&1 | tail -5; python3 - <<'E'
    import importlib.util,sys
    E
    grep -n "recommended" plugins/factory/skills/build/SKILL.md | head
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 15.81s
    248:reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
    257:printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no

