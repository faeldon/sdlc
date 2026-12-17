# 414-evidence-splits-blank-lines-and-redacts-replies — entries

## [2026-12-17-10] [idea] Redact autopilot's own replies and the seed path's spec draft with the host's evidence patterns

Left undone by 414-evidence-splits-blank-lines-and-redacts-replies, carried forward when it landed: Autopilot's own replies (`waves/`, `intents/` under `.sdlc/reports/autopilot/`) and the seed path's spec draft are filed through `_placeholders()` alone, not `_host_redacted()`; they owe no evidence record, so 414 left them as they were.
See .sdlc/work/414-evidence-splits-blank-lines-and-redacts-replies/notes.md in its commit.
Raised 2026-12-17.

## [2026-12-17-11] [idea] Show git's stderr when a test's `_git` helper fails

Left undone by 414-evidence-splits-blank-lines-and-redacts-replies, carried forward when it landed: 414's gate went red twice on a scratch repo's `git add -A` exiting 128, each time in a different test unrelated to the change (`test_factory_seed.py`, then `test_retro.py`), and each passing alone. The tests' `_git` helpers raise `CalledProcessError` without git's stderr, so the gate's tail never says why; showing stderr on failure would let the next one be diagnosed.
See .sdlc/work/414-evidence-splits-blank-lines-and-redacts-replies/notes.md in its commit.
Raised 2026-12-17.
