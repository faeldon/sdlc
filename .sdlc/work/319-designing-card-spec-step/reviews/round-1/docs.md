VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:823: The board paragraph describes only the round's step track (from `runs/step.md`) and the landing's. It could add that a Tier 2 card under Designing now has a one-step `spec` track: elapsed time alone while the spec-writer runs (up to the 3-hour timeout), then `waiting on you:` once the draft is in. The `board.py` docstring already says this, so it isn't required. {docs S low}

**Done well:** the `board.py` module docstring, `_spec_progress()` and `spec_running()` state the new behaviour, the records it reads and when the card reads as before. The comment in `tests/fixtures/board/build.sh` was updated to say why the copied sessions file reads as running.

**Why nothing is a CHANGE:**
- `docs/REFERENCE.md:768-769` still holds, since Designing still covers a running spec-writer and a draft waiting for the yes.
- The median-timing text at `docs/REFERENCE.md:833-835` is about the round's track, so the untimed `spec` step doesn't make it false.
- The board section of `AGENTS.md` and the dashboard row at `README.md:14` are still true.

**Read:** `intent.md`, `plan.md` (this Tier 1 change has no `spec.md`) and the diff of the tracked files. I listed the two new fixture folders but didn't open their files. I read `docs/REFERENCE.md` around lines 750-894, and `AGENTS.md` from the session context. I searched `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for spec, design and running terms rather than reading them whole. I ran `git status`, `git diff`, `ls` and `grep`, and did not run the gate.
