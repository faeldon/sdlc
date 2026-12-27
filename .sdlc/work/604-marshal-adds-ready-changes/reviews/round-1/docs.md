VERDICT: CHANGES

- CHANGE: [context] plugins/factory/skills/land/resume.md:~55: It says to report each proposal from the exit JSON's `next`. `train.py`'s `done()` already uses `next` for the step name (`out.update(next=step, …)`). The proposals are in `next_landing` (`out["next_landing"]`, train.py ~869), so a reader following the doc reads the wrong key. Edit: change "`next` (each change proposed for the next landing, with why)" to "`next_landing` (each change proposed for the next landing, with why)". Keep `joined`, which is correct.

## Notes
- NIT: docs/REFERENCE.md:~3311: the `Sdlc-Landed` sentence runs on and carries a stray short line ("Its last field"). Re-wrapping it would read better. {docs S low}
- Done well: the README, REFERENCE, PROCESS, metrics docstring and `status` docstrings all describe the same `joined=mid-train`, `ADD:` and `next` records. They say why `by=` stays one of three values. They also name the cases where nothing is added: an autopilot train, a pre-604 train, a change left out at the begin, and an open instruction naming it.
- I read the diff, `intent.md` and the docs you named. I grepped `train.py` to check the exit-JSON keys.
- I did not verify the README's "where `[land] auto` is on" condition against the code. Checking `_join_refusal`'s callers in `train.py` would settle it.
