VERDICT: PASS

The rework widened `SECRET_NAME` back to a name that holds a secret's word, with any suffix, and excludes only the plural `tokens`. The README's "a `NAME=value` whose name says secret" is still true, and I found no other doc that the rework made false.

- NIT: plugins/factory/README.md:329: the redaction sentence runs on as one very long line (142 characters), past the wrapping used elsewhere. {docs S low}

## Notes
- Done well: the README states the redaction in one clause and says the record is vouched for in the ledger. AGENTS.md carries only a pointer to the README for it.
- Read: `plugins/factory/README.md` lines 320–334, the `SECRET_NAME` definition and its use in `factory.py`, and the diff stat. I grepped the prompt's docs for "redact" and found nothing else.
- Not checked: I did not read the AGENTS.md diff hunks (27 changed lines), `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. I judged only the redaction claim, so a stale line from the wider cleanup in those files could be missed.
