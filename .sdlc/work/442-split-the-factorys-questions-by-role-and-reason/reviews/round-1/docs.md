VERDICT: PASS

- NIT: docs/REFERENCE.md:1800: the new `questions` sentence is long, and `kept_default:` now starts a short wrapped line right after it. Rewrapping it would read better. {docs S low}

## Notes
- Done well:
  - The diff documents the new `- DECISION: [kind: reason]` syntax once at each layer. REFERENCE.md has the retro JSON shape. The factory README has the ledger `- REASON:` line, and states that no stop, hold or signal reads it. The builder and reviewer agent prompts carry the same four-word list.
  - I only spot-checked `reviewer-docs.md` and `builder.md`. The other six reviewer files have the same 6-line stat in the diff.
  - Every doc says a line with no reason counts as `unknown`.
  - I found no stale claims in AGENTS.md, README.md or CONTRIBUTING.md. A grep of docs, README and the factory skills found no other description of `asked` or the report's "Questions answered" line that needs updating.
- Read:
  - `git status`, `git diff --stat`, `intent.md`.
  - The diffs of REFERENCE.md, the factory README, the builder and docs-reviewer agents, `retro.py`, `factory.py` and `factory_records.py` (head only for the last two).
  - Greps of the four docs the prompt named, plus the factory README and skills.
- I did not read the full `factory.py` diff or the tests. I did not run any command that checks what a doc claims.
- I did not read `spec.md` or `plan.md`.
