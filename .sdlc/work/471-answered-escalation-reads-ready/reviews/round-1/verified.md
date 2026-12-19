- KEPT: docs: C1: docs/REFERENCE.md:1028: the `read the escalation` rule is stale. The diff adds `answered_refs` to `needs_of()`, so the rule no longer shows when every `D<n>` the approver's `- ESCALATED: D<n>:` reasons name is ticked `→ decided:`. The doc still lists only two exceptions.
- KEPT: docs: C2: docs/REFERENCE.md:2444: the Findings bullet says `decisions` files each `- FINDING:` line once. `no_finding()` and `raised_findings()` now drop a finding whose text is `none` (any case or punctuation) or empty, so the bullet needs a note.
- KEPT: docs: C3: plugins/factory/README.md:861: the factory's own description of findings has the same stale claim about filing each finding once. It is a low-priority pointer but accurate, and a one-line note fixes it.

## Notes
- I ran no tests and no gate. I read the diff, the three cited doc lines, and the new tests that pin the behaviour.
- The `untouched` tag doesn't apply to any of the three changes. The docs are stale because of this diff, so the problem isn't pre-existing.
- My first `git diff` call was refused after the machine's slots stayed short for 302 s. I reran the commands and they worked.
