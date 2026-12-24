# Decisions

- [x] D1 (builder round 1, finding): `retro-commit` now holds the main lock while it writes its report, which runs the host's `retro.indicators` commands. Another session's filing or close waits that long. R15 asks for this, but a host with slow indicators would notice it. → decided: seen at landing
- [x] D2 (docs round 1, finding): The spec says the factory reaches the register through close, and its constraint says no caller but the file backend touches `inbox.md`'s bytes. `plugins/factory/scripts/train.py` `drop_entries()` (used near line 2313) edits the file itself, and R12's test covers only `scripts/`. So 2026-12-24-18's second backend would need factory edits too, despite R13. I did not check which checkout the train edits in every path. → decided: seen at landing
