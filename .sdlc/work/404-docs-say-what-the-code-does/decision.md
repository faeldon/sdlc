DECISION: READY

**Why:** Each of the intent's six items is built, and the three reviewers (code, docs, behaviour) all returned PASS with no CHANGE lines. The gate record says PASS, and the behaviour reviewer ran `tests/test_guard.py` (114 tests, passing). Only wording changed: the guard's deny reason gains the mention case and its decisions are untouched. The reviewers found nothing to suggest the spec was wrong.

**Open items:** None. The only findings are two minor nits, both about rewrapping one line in `spec-writer.md`. The code and docs reviewers each raised one. There is no `notes.md` here, so I have nothing to disposition.

**Decisions to confirm:** None. This change has no `decisions.md`, so there are no open defaults or blocking lines.

**For the person at ship:**
- Look first at `scripts/guard.py` (the `deny` reason and the module docstring) and its pin in `tests/test_guard.py`. Then look at `templates/checks.md`, which is an irreversible path. Its note must stay identical to the copy in `plugins/factory/agents/builder.md`, and the reviewers confirmed the two match.
- The builder.md edit was not in the intent's file list. `plan.md` explains it: a suite test pins that file to the template's text.
- The README `[light]` fix moves `mode` and the commented `gate_jobs` above the header. Both are now in the table they belong to.
- No published interface is touched beyond the guard's refusal text. The intent's *Contracts* section names that and keeps the guard's decisions unchanged.

- IMPACT: patch — hosts get corrected docs and a clearer guard refusal message; no behaviour, key or command changed.

- RECOVER: templates/checks.md: `git revert` of the change's commit restores the old note. Nothing outside the repo is written, so the revert is complete. Also revert `plugins/factory/agents/builder.md`, which carries the same text, or the suite's pinning test fails.
