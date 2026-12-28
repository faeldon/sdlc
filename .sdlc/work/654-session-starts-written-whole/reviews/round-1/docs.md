VERDICT: PASS

None of the docs I was given is made false by this diff, and the diff adds nothing a reader would need that isn't already in a docstring.

- The change is internal to `record_session_start()`. It now takes the records lock around the read, ledger append and write, and it replaces the file whole.
- The file name, its format and the ledger's role are unchanged. No command, flag, key or default moved.
- `docs/REFERENCE.md:1814` only says which `session-start.jsonl` row is read for a builder's model. That still holds.
- `plugins/factory/README.md:1484` describes the file's contents. That still holds, and I read it only to check it, because it isn't in the docs I was given.
- `docs/CONTRIBUTING.md:514` mentions the session-start hook, which is the update check and unrelated to this file.
- The new locking rule and the atomic-replace rule are in `record_session_start()`'s docstring. They aren't a convention or key a reader needs elsewhere.

## Notes
- NIT: `plugins/factory/scripts/factory.py` `_records_locked` docstring: "Not reentrant" is accurate and worth keeping, since a nested take waits out the wait and raises. {docs S low}
- Done well: the `record_session_start()` docstring states the new invariant (serialised appends, a vouched version always visible to a reader) and cites 654.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, grepped them and `plugins/factory/README.md` for `session-start`, and read `intent.md` and the diff of `factory.py`. I did not read the test diffs line by line.
