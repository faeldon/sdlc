VERDICT: PASS

## Notes

- **`survey-skill-says-its-rules`**: I expect it to pass. I ran its block in a scratch `sh -e` and it exited 0, so every pinned phrase is in `skills/survey/SKILL.md`.
- **`pruning-pass-retired`**: I expect it to pass. I ran its block the same way and it exited 0. No "pruning pass" text is left in `skills`, `docs`, `scripts`, `AGENTS.md`, `README.md` or `.sdlc/config.toml`. The README has the `/sdlc:survey` row, and `AGENTS.md` names `survey`.
- **Gate**: the round gate (`round-1.gate.md`) and the landing gate (`land-1.gate.md`) both read PASS. I did not rerun the suite.
- **Not run**: the model-driven part of the skill (the Explore readers and checkers, and the question). It needs a paid session, and the spec leaves the first real run to the person.
- **Working tree**: the only modified files in the worktree are the factory's own `runs/` and `build/` records.

## Evidence

- I ran `scripts/sdlc.py survey` from the worktree with no arguments. It exited 0 and printed JSON.
  - The report block shows the last committed retrospective, `.sdlc/retros/2026-12-24.md`, with an age of 6 days.
  - The `tests` list ranks test files from that report's rows. Each entry has the file, the last change that touched it, the code it covers, how many later changes touched that code, and the paths it loads. `tests/test_defaults.py`, `tests/test_train_lifecycle.py` and `tests/test_run_records.py` came first.
  - It ran no host command and never ran the suite.
- I ran `scripts/sdlc.py survey-report`. It exited 0 and printed `{"report": ".sdlc/reports/survey-2026-12-30-1.md"}`, a fresh path under `.sdlc/reports/`. It wrote no file, and the working tree shows no new report file.

Both commands do what the Outcome describes: a read-only reading list joined from git and the report's rows with the report's age, and a fresh report path.
