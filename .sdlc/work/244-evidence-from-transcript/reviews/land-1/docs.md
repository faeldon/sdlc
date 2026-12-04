VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:295: the redaction sentence names the command and output but not the `why` that `Exit: none (<why>)` prints; "each credential shape it holds" already covers the record's text, so this is optional wording. {docs S low}
- Done well: the fix is internal and keeps the documented behaviour. The record never holds a credential, and the README's claim about redaction now holds for the `why` as well as the command and output.
- Read: the land-1 diff, `redacted_calls()` in `factory.py`, and `plugins/factory/README.md` lines 290–298. I grepped AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md for "redact" and found no other mention to check. I ran no commands beyond grep and file reads.
