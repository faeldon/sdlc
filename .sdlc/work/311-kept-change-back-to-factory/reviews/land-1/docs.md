VERDICT: PASS

## Notes

No doc line is made false by the rebased diff, and I have no new nits. The one earlier nit about the wider `by=person` rewrite (F13) is already recorded as minor, so I haven't raised it again.

**Done well:**
- The factory README now says how a kept change gets back to its builder, when its commit is recorded as yours and when it is shipped by hand.
- The README's list of risk signals includes the new `kept` one.
- The land skill and the docstrings in `landing.py` say the same as the README.

**Checked against the diff:**
- `AGENTS.md`'s statements that a self-approved landing is `by=auto`, and that autopilot's landings are `by=autopilot`, still hold. The rewrite to `by=person` happens only when a train you began takes an already committed change again.
- `docs/REFERENCE.md`'s "Its commit says who passed it" and its general way on from a stopped landing also still hold.
- The conflicts resolved while landing were only in `tests/test_land.py` and `tests/test_train.py`, so no doc was affected.

**Read:**
- **Change folder:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `notes.md`, `findings.md`, `entries.md`, `build/land-1.md`, the three earlier docs reviews and the head of `build/land-1.gate.md` (PASS).
- **Diff:** `git diff ae1d52d6...HEAD` for `plugins/`, `tests/test_skills.py` and `tests/test_autopilot.py`. I did not read the diffs of `tests/test_land.py` or `tests/test_train.py`.
- **Docs:** `AGENTS.md` from the session context. I searched `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for the landing terms and read the relevant passages, not each file end to end.
