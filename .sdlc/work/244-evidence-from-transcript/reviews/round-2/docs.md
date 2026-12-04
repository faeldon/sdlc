VERDICT: PASS

The docs match the diff. The kept security change is now in the code and the README describes it.

- `factory.py` has `_redacted()`, `redacted_calls()` and `REDACTED`, which replace credential shapes with `<redacted>` before the record is written.
- `plugins/factory/README.md:295` says each credential shape is written as `<redacted>`, as the code does.
- `AGENTS.md`, `docs/REFERENCE.md` and the README's file tree agree with the new evidence record.

## Notes
- NIT: docs/REFERENCE.md:~890: the phrase "the factory's one exit rule" is terse for a host-facing doc. {docs S low}
- NIT: plugins/factory/README.md:295: the "Shown, not said" paragraph has a line well over the wrap width, after the redaction clause was added. {docs S low}
- Done well:
  - The README, `AGENTS.md` and the file tree all describe the same record and the same `evidence_problems()` judge.
  - The fallback to the old `is_read()` rules is documented.
- Read: the `git status` and diff of `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, and a grep of `factory.py` and the docs for the redaction code. I did not read the tests or the rest of `factory.py`, so I did not check `_redacted()`'s patterns against the README's list of shapes.
