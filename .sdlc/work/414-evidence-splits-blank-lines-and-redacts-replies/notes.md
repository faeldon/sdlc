# Notes

- [x] Autopilot's own replies (`waves/`, `intents/` under `.sdlc/reports/autopilot/`) and the → seed: 2026-12-17-10
  seed path's spec draft are filed through `_placeholders()` alone, not `_host_redacted()`; they
  owe no evidence record, so 414 left them as they were.
- [x] 414's gate went red twice on a scratch repo's `git add -A` exiting 128, each time in a → seed: 2026-12-17-11
  different test unrelated to the change (`test_factory_seed.py`, then `test_retro.py`), and each
  passing alone. The tests' `_git` helpers raise `CalledProcessError` without git's stderr, so
  the gate's tail never says why; showing stderr on failure would let the next one be diagnosed.
