Two README lines are now false.

VERDICT: CHANGES
- CHANGE: [context] plugins/factory/README.md:1029: The line says "The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand." The diff files a reply through `_host_redacted()`, so each `[evidence] redact` match is written as `<redacted>` in the reply too. The `forbidden_lines()` check also names a match in a reply that has an evidence record, and `cmd_defuse` rewrites it. Replace the sentence with something like: "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."
- CHANGE: [context] plugins/factory/README.md:959: The comment says "each match written as <redacted> in a record's commands, output and whys". It should now also say "and in the filed reply", so a host knows its replies are redacted too.

## Notes
- NIT: plugins/factory/README.md:~1023: docs: the blank-line split of a call has no mention in the README. `evidence.py`'s docstring covers it, and I found no README line on comment-only lines either, so I'd leave it. {docs S low}
- Done well: the `evidence.py` and `factory.py` docstrings were updated for both behaviours (the blank-line split and `_host_redacted()`), and the new function's docstring cites 414.
- Read: the intent, the full diff, and README.md, AGENTS.md and the redact/blank-line passages in docs/REFERENCE.md, docs/CONTRIBUTING.md and plugins/factory/README.md, found with grep. I did not read `docs/REFERENCE.md` or `docs/CONTRIBUTING.md` end to end. A grep of both for "redact" found only the unrelated blank-line hits shown above (REFERENCE.md:1444 and :1690, CONTRIBUTING.md:198), so I expect no further stale line there.
- I did not read `spec.md` or `plan.md`, because this change is Tier 1 and has neither.
