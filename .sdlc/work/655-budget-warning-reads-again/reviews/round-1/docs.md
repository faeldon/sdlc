VERDICT: PASS

The change leaves the docs true, so there are no CHANGE lines. I read the diff against the docs and ran no commands.

## Notes
- NIT: docs/CONTRIBUTING.md:246: "at most once a day and once more while that reading warns" is slightly loose. A day's first read followed by a recheck can be two `gh api` pairs, and the flag is cleared when the cache ages out. That matches the code, and nothing a reader acts on is wrong. {docs S low}
- Well done: the CONTRIBUTING paragraph carries the new rule, its limit (one recheck a day) and the `budget --fresh` fallback. The `remote_gate.py` docstring says the same thing.
- README.md, docs/REFERENCE.md and AGENTS.md never mention `BILLING_FRESH` or `budget --fresh`, so nothing there went stale. I read `intent.md`, the `git diff` and `git status`, and those four docs, by grep.
