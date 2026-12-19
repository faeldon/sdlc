# 468-park-under-outside-memory-pressure — entries

Retire 2026-12-19-23: taken in by 468-park-under-outside-memory-pressure

## [2026-12-19-33] [idea] Skip autopilot's snapshot after a parked agent step

Left undone by 468-park-under-outside-memory-pressure, carried forward when it landed: After an `agent` that parked, autopilot's `build`/`fix`/`rework` steps still run their `snapshot` (`AUTOPILOT_STEPS`), which writes `build/round-<N>.files` for a round nothing built yet. It is harmless, since the next real build snapshots over it, but it is a write a parked step needn't make; `autopilot.py` is left unchanged here, as the spec says (R17).
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.
Raised 2026-12-19.

## [2026-12-19-34] [nit] Check for a gate park before `_gate_step()` removes `runs/parked.md`

Left undone by 468-park-under-outside-memory-pressure, filed as a nit when it landed: A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`), so it would also remove an agent park. They can't both be live, since an agent park stands only in front of a step that starts a session, but the gate could check `PARKED: gate` first.
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 468-park-under-outside-memory-pressure

## [2026-12-19-35] [idea] Keep an agent park's ATTEMPTS when reviewers start together

Left undone by 468-park-under-outside-memory-pressure, carried forward when it landed: Reviewers start together: one that reads no outside pressure removes the agent park a sibling just wrote (`drop_agent_park()`). The next `verdicts` names `review` with that role missing, and its `agent` reads memory again, so nothing is lost, but the park's `ATTEMPTS` restarts at 1.
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.
Raised 2026-12-19.
