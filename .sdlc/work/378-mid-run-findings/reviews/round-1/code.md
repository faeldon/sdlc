I've finished reading the other ledger readers and am writing up the review; two in `landing.py` miss the new `finding` kind.

VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:1142: `land_signals()` adds `open` ("decisions still open or assumed in decisions.md") for any open ledger line, so an unread finding is reported as an open or assumed decision. The question has no such decision to show, and R7 says a finding is neither. Count only `blocking`, `default` and `look` lines for `open`. If an unread finding should still make the landing ask (autopilot holds on one, so I'd keep that), add it with its own wording, such as `a finding no person has read: D<n>`. Add a landing test for it, which fails on today's code.
- CHANGE: [correctness] plugins/factory/scripts/landing.py:720: `escalation_lines()` loops over every ledger line that isn't settled or superseded, and a finding reads as `current`. On an ESCALATE change, the landing therefore lists `D<n>: not cleared` (or `decided: seen`) as if the finding were one of the approver's reasons. Skip `d["kind"] == "finding"` there, correct the docstring ("each blocking or default line"), and add a test with an ESCALATE ledger holding an open finding.

## Notes

- NIT: plugins/factory/agents/reviewer-code.md:138: reviewers are told a `- FINDING:` reaches the person at once, but `raised_findings()` reads only `reviews/round-*/`, so one written in a landing review (`reviews/land-<n>/`) is silently dropped. Read those too, or say so in the agent files. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:2720: `amend_spec()` stops at the first blank line after the last item, so a last requirement whose sub-bullets are separated by a blank line would be split by the new item. {robustness S low}
- **Known gap, already filed:** `notes.md` records that a session which removes a direction told mid-session, restoring its starting text exactly, reads as no edit. That loses the person's words silently. It needs a deliberate or odd agent edit and is outside R3, so I don't require it here, but it is worth filing as a follow-up.
- **Done well:** the person's-write chain keeps the existing guard intact for agent edits, and it has tests for an agent edit both before and after a `tell`. `cmd_agent` records `directed` from the reading taken before the session, so a direction told mid-session isn't marked as sent.
- **Gate:** `build/round-1.gate.md` is PASS (`Scope: round`, `./round-check.sh`, exit 0). Its recorded tail shows no test count.
- **What I ran:** `uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py -k 'tell or finding or amend or told or persons_write'` gave 37 passed. I ran no `checks.md` section. The two CHANGE findings come from reading the code, not from a reproduction.
