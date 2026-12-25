- KEPT: docs: C1: docs/CONTRIBUTING.md:92: the line still says `factory.py check` always gets a gate's share. The diff makes it try `round_remote` first on an agent's share, so the line is now only partly true.
- KEPT: docs: C2: docs/CONTRIBUTING.md:140-141: the edited sentence is a long line, well past the 100-column wrap. The `./check.sh --round --remote` aside is awkward, and the clause "which it runs first since 571" is garbled.
- DROPPED: docs: C3: docs/REFERENCE.md:762: overlong edited line — the change is formatting only, with no wrong content. The text is accurate and consistent with the REFERENCE.md edit near line 631. Reflowing is taste, not a defect.

## Notes
I ran nothing. I read the diff and the surrounding lines of both docs. C3 is a close call. If a test or lint rule enforces the wrap width in docs, C3 should be kept. I saw none; `line-length = 100` in `pyproject.toml` is ruff's setting for Python.
