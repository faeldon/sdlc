VERDICT: PASS

The diff leaves the four docs true. Two of its changes are already in them, and the third needs nothing:

- **Idle loop:** `AGENTS.md` (board paragraph and factory paragraph) and `docs/REFERENCE.md` (the train-run lock paragraph, around line 1030) now say that a train card with no loop holding the lock is under Needs you, as `status` reads it. They also say `train_run_held()` is asked by both the board and `status`. This matches the new `sdlc.train_run_held()`, `_mark_loops()` and the `needs_of()` branch.
- **Upgraded run's spec:** I found no doc that sent a person to `/sdlc:spec` for an upgraded run. `plugins/factory/README.md` (around lines 548–558) still holds, because it never named the card text.
- **Cost file decode:** this is internal (`run_cost` now reads bytes). No doc states the old behaviour.

## Notes
- NIT: docs/REFERENCE.md:1033: the edit leaves a bare `While` alone on its line. It reads fine when rendered, but the paragraph wrap now looks odd. {docs S low}
- Done well: the board and `status` explanation of the idle loop is said once in REFERENCE.md. AGENTS.md carries only the pointer and the function names.
- I read `AGENTS.md` and `docs/REFERENCE.md`, which the diff edits. I checked `plugins/factory/README.md` by grep for the upgraded-run wording. I read `intent.md` and the diff of `board.py`, `sdlc.py`, `factory.py` and the docs. I did not read `README.md` or `docs/CONTRIBUTING.md`. I also did not read the change's `spec.md` or `plan.md`, because the folder holds an `intent.md` and I opened only that. The code diff touches no command or key those two docs would name.
