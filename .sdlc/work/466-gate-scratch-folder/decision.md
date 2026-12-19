DECISION: READY

**Why:** Every Outcome bullet has code and a test. `check.sh` refuses a bad `SDLC_SCRATCH` with exit 2 before ruff and exports `TMPDIR` for a good one. Unset or empty changes nothing. `CONTRIBUTING.md` documents all three platforms. All five round-1 reviewers returned PASS with no open CHANGE items, and the round-1 gate is green. `host_env()` and `child_env()` already pass the environment through, so neither script needed an edit.

**Open items:** none. The remaining notes are minor nits from round 1:
- `-w` is true for root on a read-only folder (code).
- The `-w` branch is untested (test).
- A world-writable shared folder passes `-w`, though pytest's 0700 and uid checks cover it (security).
- AGENTS.md has no pointer to `SDLC_SCRATCH` (docs).

**Decisions to confirm:**
- SETTLED: D1: The intent's Approach says "refuse (exit 2…)", the code exits 2 after the argument check and before ruff, and a test pins exit 2.
- SETTLED: D2: The tests copy the real `check.sh` into `tmp_path` with stub `uv` and `claude` on `PATH`. This is the only way to show the refusal comes before ruff, as the Outcome asks. The code and test reviewers read it and found it sound.

**For the person at ship:**
- Look first at the scratch block in `check.sh`, around lines 20–30. It sits after the argument check and before ruff. `[ -w ]` is the only writability test.
- Then read the new section in `docs/CONTRIBUTING.md`, *A scratch folder for the suite*.
- Then read `_scratch_run` and the three scratch tests in `tests/test_round_gate.py`.
- The change touches no published interface. `check.sh` is a sensitive path, but the change only adds an optional variable to this repo's own gate. Unset, the gate behaves as before.
- Behaviour reviewer's one gap: its `git diff --stat HEAD~1` showed 48 files, which it took to be the diff base and did not investigate. The change's own files are `check.sh`, `docs/CONTRIBUTING.md` and `tests/test_round_gate.py`.

- IMPACT: none — this repo's own gate gains an optional variable and a docs section. Nothing a release holder receives changes.

**Undone items:** none. `notes.md` doesn't exist, so there is no unticked `- [ ]` line.
