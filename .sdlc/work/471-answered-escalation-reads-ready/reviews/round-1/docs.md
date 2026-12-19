VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1028: The `read the escalation` rule says it shows "with no such reason and no decision line at all in its ledger". The diff adds a third exception. It no longer shows when every `D<n>` named by the approver's `- ESCALATED: D<n>:` reasons is ticked with a person's or autopilot's `→ decided:` answer. A settled, superseded or missing line doesn't count. Edit: after "no decision line at all in its ledger", add "and not every `D<n>` its `- ESCALATED: D<n>:` reasons name answered (ticked, `→ decided:`)".
- CHANGE: [context] docs/REFERENCE.md:2444: The Findings bullet says `decisions` files each `- FINDING: <text>` line once. The diff makes a finding whose text is only `none`, in any case and with any punctuation, or empty, no finding. It gets no ledger line and `verdicts` doesn't list it. Edit: after "files each once by its text", add "(a `- FINDING: none.` line, or an empty one, says there is none and files nothing)".
- CHANGE: [context] plugins/factory/README.md:861: This is the same behaviour as the REFERENCE.md:2444 change, in the factory's own description of findings. Edit: after "`decisions` files each once, by its text,", add a note that a finding whose text is only `none` (any case or punctuation) or empty is filed as nothing. It is outside the `Docs:` list, so this is a lower-priority pointer.

## Notes
- NIT: docs/REFERENCE.md:1028: the `refs` field read by `needs_of()` could be named once in REFERENCE.md, but it's internal. {docs S low}
- Done well: the diff's docstrings (`needs_of`, `reading`, `raised_findings`, `no_finding`) state the new rules precisely. The approver agent doc also states the "ticked is answered" rule.
- Read: AGENTS.md, the diff for the factory, `factory_records.py`, `sdlc.py` and the approver agent, the intent, and the REFERENCE.md and factory README passages above. README.md and CONTRIBUTING.md have no matching lines (grep). I did not read the tests, and I ran no gate.
