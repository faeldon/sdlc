VERDICT: PASS

No doc now says something false, and I found nothing the diff adds that a reader needs and can't find.

- PREEXISTING: [context] docs/REFERENCE.md:~574: the refusal text tells the model to ask the person to start the owning skill. That is correct for a real run, but it is the wrong advice for a mention. The new matching makes this case rarer, so it is not this change's to fix.

## Notes
- NIT: docs/REFERENCE.md:564: "Where a step is matched" says `eval "…"` is matched. `guard.py` says only a literal `eval "…"` is, and an `eval` of a built string gets past the guard. Adding "literal" would match it. {docs S low}
- Done well: the new REFERENCE bullet states both what the guard matches and what it deliberately doesn't, including the PowerShell exception. The `guard.py` docstring carries the same contract, so the two agree.
- AGENTS.md's guard paragraph and CONTRIBUTING.md's table row still hold, because they point to the docstring and don't restate the matching rule.
- Read: `intent.md`, the diff (`git status`, `docs/REFERENCE.md`, the first 150 lines of `scripts/guard.py`), AGENTS.md, and the guard mentions in README.md and CONTRIBUTING.md. I did not read `spec.md`, `plan.md`, the tests' diff or the rest of the `guard.py` diff, and I ran nothing else.
