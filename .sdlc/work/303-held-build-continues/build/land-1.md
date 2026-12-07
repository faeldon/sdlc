I resolved the one conflict, in `tests/test_modules.py`, and the 103 tests in that file pass. I didn't run the full suite; the gate runs it at the train's tip.

**`tests/test_modules.py`**
- Both sides added names at the end of the `RECORD_NAMES` set. I kept both, in change-number order.
- **From `HEAD`:** 307's comment and `AUTOPILOT_NOTES`, `AUTOPILOT_NOTE_RE`.
- **From 303:** its comment and `APPROVES_RE`, `RELEASED_RE`, `held_approves`.
- No code overlapped, so there was nothing to rewrite and nothing from either side was dropped. 303's other edits to this file (the extra `HELD_TEXTS` cases and `test_held_step_names_an_approved_run`) are outside the conflict, and I didn't touch them.

**Noticed, left alone:** the other side of this conflict is 307 (`9f147511`, already closed on the base), which isn't one of the two changes the prompt lists. I didn't read its spec, and kept its two names exactly as `HEAD` had them. 309's commit doesn't change `tests/test_modules.py`.

## Evidence

$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_modules.py
$ uv run --group dev pytest -q tests/test_modules.py
$ git log --oneline -8 HEAD && git diff e1aa9e4b~1 HEAD --stat -- tests/test_modules.py scripts/factory_records.py plugins/factory/scripts/factory.py scripts/sdlc.py
$ git show 381efc88f32c429191180b1c89f9840f2b52a3c0 --stat && git show 381efc88f32c429191180b1c89f9840f2b52a3c0 -- tests/test_modules.py && git show 381efc88f32c429191180b1c89f9840f2b52a3c0:.sdlc/work/309-gate-slot-queue/spec.md
