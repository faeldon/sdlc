VERDICT: PASS

## Notes
- NIT: docs/FEATURES.md:188: the `Sdlc-Lead` entry mentions only the ready-and-waiting split. It's still true, but it could add that a factory change's idle time is split by cause too {docs S low}

**Done well:**
- The kept test change is in. `test_close_splits_a_factory_changes_idle` now has a case opened at `2026-10-01T10:25Z` with the `IDLE_ASKED` dialog. It asserts `idle=10`, `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`.
- Its docstring says why: the split starts at the later of the first run and `opened`, so a dialog from before then isn't counted as idle.
- The rework touches only a test, so no doc passed in round 1 became false.

**What I read and ran:**
- `git status --short`, `git diff --stat` and `git diff tests/test_archive.py`.
- `git diff docs/REFERENCE.md`, the only doc in the diff.
- `reviews/round-1/docs.md` and the head of `build/round-2.gate.md`, which records a PASS. It was a round-scoped `./round-check.sh` run.
- `docs/FEATURES.md`, only the lines matching `Sdlc-Lead`, to confirm the nit still holds.

I didn't reread `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` this round, apart from the `AGENTS.md` text already in my context. Round 1 passed them, and the rework can't have made them false.
