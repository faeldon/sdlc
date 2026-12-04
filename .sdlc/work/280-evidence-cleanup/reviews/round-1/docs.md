VERDICT: PASS

No doc is false after this diff, and nothing the diff adds needs a new doc line.

- `AGENTS.md` (Ship/factory paragraph) and `plugins/factory/README.md` (the "Shown, not said" bullet) were both updated. They now say a reply with no trustworthy record is a stop naming the record. They no longer mention `read_evidence()`, `is_read()` or the old rules.
- Both name `runs/unrecorded` and `unrecorded()`, which are the new mechanism.
- A search of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README found no other mention of the fallback. The `unrecorded` hits in REFERENCE.md are metrics wording and are unrelated.
- The narrower redaction is the code's own doing and no doc states the old wide rule. The factory README's redaction line ("a `NAME=value` whose name says secret") is still true.

## Notes
- NIT: plugins/factory/README.md:329: the redaction sentence runs on as one very long line, past the wrapping used elsewhere. {docs S low}
- Done well: the two edited docs say the same thing and point at the same names.
- Read: `AGENTS.md`, the factory README, the diff of both, the code diff for the redaction, and the intent. I did not read `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full; I only grepped them for the removed names. I ran no command beyond `git` and `grep`.
