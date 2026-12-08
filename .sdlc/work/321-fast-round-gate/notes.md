# Notes

- [x] `verdicts`' `gate.command` (`run_state._gate_state()`) still names `check` when a round → dropped: weighed low value in review (F4); the gate record's `Command:` line, which is the evidence, is right
      runs `round_check`; the record's `Command:` line is right. Naming the round's command there
      would mean computing the changed paths on every `verdicts`.
- [x] Rule (e) of `.sdlc/round-tests.py` (a test whose text holds `uv_run` or `--script`) adds 20 → seed: 2026-12-08-35
      test files to any script change, several only because a docstring or a skill's literal says
      `--script`. Reading the test's code for a subprocess call would narrow it; the spec words it
      as text, so it stays.
- [x] `run_digest()` (what `start`'s hold approves) covers the base branch's `check` but not
      `round_check`; a changed round check doesn't make an approved run stale. Done in round 1's
      rework.
