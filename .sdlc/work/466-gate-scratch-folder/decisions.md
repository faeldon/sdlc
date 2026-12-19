# Decisions

- [x] D1 (builder round 1, default): Refuse a bad `SDLC_SCRATCH` with exit 2, as the argument refusal does? Going ahead with exit 2 unless told otherwise. → settled by the approver: The intent's Approach says "refuse (exit 2…)", the code exits 2 after the argument check and before ruff, and a test pins exit 2.
  - OPTION: exit 2 — matches `check.sh`'s other refusal before any step runs; any non-zero exit reads as red to a gate either way
  - OPTION: exit 1 — a test failure's exit; the two kinds of refusal can no longer be told apart
  - WHY: the intent's Approach says exit 2, and it matches the usage refusal
  - REASON: spec
- [x] D2 (builder round 1, default): Test with the real `check.sh` copied into a temp folder and fake `uv`/`claude` on `PATH`, rather than a separate copy of only the scratch block? Going ahead with that. → settled by the approver: The tests copy the real `check.sh` into `tmp_path` with stub `uv` and `claude` on `PATH`. This is the only way to show the refusal comes before ruff, as the Outcome asks. The code and test reviewers read it and found it sound.
  - OPTION: the real `check.sh` with fake commands — it tests the script as shipped, including that the refusal comes before ruff; costs about one fake script per command
  - OPTION: a copy of only the scratch block — simpler, but it can drift from the real script and can't show the block runs before ruff
  - WHY: the Outcome's "exits non-zero before ruff runs" can only be shown on the real script
  - REASON: spec
