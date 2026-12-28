VERDICT: PASS

I found no doc that the diff makes false, and none that needs a new line.

## Notes
- NIT: docs/REFERENCE.md:2042: the edited paragraph now runs past the wrapped width, with the line `this way; ... from 1 to` overlong. Re-wrap it. {docs S low}
- NIT: plugins/factory/agents/builder.md:117 and 128–130, and templates/checks.md:7–9: the new text leaves long lines in the wrapped prose. Re-wrap. {docs S low}
- NIT: plugins/factory/agents/builder.md:340: the sentence about a `none` or `n/a` reason sits in the middle of an already long line. {docs S low}
- Done well: the errexit rule appears in the same words in the template, the builder's copy of it, and REFERENCE.md. REFERENCE.md lists the exemptions that POSIX `sh` itself makes. The `cmd_accept` docstring and the `ERREXIT` comment say it once for the code. The factory README's skip-rule line and the builder's `SKIP REVIEW` guidance agree with each other.
- I read the intent. I read the diffs of REFERENCE.md, the factory README, `builder.md`, `templates/checks.md` and `sdlc.py`. I grepped README.md, AGENTS.md, CONTRIBUTING.md and REFERENCE.md for other mentions of errexit and `SKIP REVIEW`, and found none that went stale. I did not read the tests or `run_records.py` in full. The wording of the `SKIP REVIEW` rule in the docs matches the Outcome in the intent: a reason that starts with `none` or `n/a` is no skip.
