VERDICT: PASS

The kept security change is done. `session_edits()` now writes `runs/<name>.<session>.before` over whatever was there, and records it on a `COPY:` line. `edit_problems()` cites a copy only when its sha256 equals the section's `WAS:` digest. Otherwise it says "restore it to the text whose sha256 is WAS <digest>", or "remove it (it wasn't there)" for a missing file. A pre-placed or stale copy is never offered. `tests/test_factory_edits.py:168-180` covers this: a pre-placed `decisions.md.before` and a `decisions.md.s-1.before` are not cited, and the problem text falls back to `WAS`.

The README's `runs/edited.md` entry now documents `COPY:` and the "offered only while it still holds WAS" rule, so it matches the code.

## Notes
- NIT: plugins/factory/README.md:477: the `runs/edited.md` entry says "decisions.md or spec.md", but the record can also name `runs/edited.md` itself, because `WATCHED` includes it. A reader who sees that section won't be surprised. {docs S low}
- Done well: the digest check ties the restore advice to the vouched record rather than to a name the agent can write, and the docstrings, README and tests all say the same thing.
- I read `plugins/factory/README.md` (the `runs/` table), `session_edits()` and `edit_problems()` in `factory.py`, and the `.before` assertions in `tests/test_factory_edits.py`. I did not read AGENTS.md's changed lines or the other named docs in full, and I did not run the tests.
