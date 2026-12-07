# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Built

- `parking.py` also holds `_until`, `_pause` and `_waits`: only moved code calls them (R3).
- `tests/test_autopilot.py::test_every_signal_has_a_kind` sets a stand-in on `ready`, so it now
  sets it on `factory.parking`, as R6 asks of `_pause`'s.
- The README's park bullet keeps what a host sets and prints, and the supervisor's and autopilot's
  wait. The retry, the deadline, what ends a park and a busy landing gate are left to the module's
  docstring.

## Left undone

- [x] Core's prose still names `factory.py` as the home of the park's code: `factory_records.py`'s → seed: 2026-12-07-23
  `read_park()` and `capped_park()` docstrings ("a copy of `factory.py`'s"), and the comment above
  `sdlc.py`'s `_park_deadline_at()`. The pins compare against `parking.py`'s code now. The spec
  forbids editing `factory_records.py`'s copies, so the wording is left for a change of its own.
- [x] `tests/test_windows.py`'s `SCRIPTS` lists `parking.py`, `evidence.py`, `factory.py` and → seed: 2026-12-07-24
  `landing.py`, but not `run_state.py` or `autopilot.py`, so the Windows rules don't cover those
  two. Adding them is outside R13.

- [x] pre-existing: [context] AGENTS.md:317: it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup. `shots` also runs the host's `[ui] serve` and `[ui] shoot` (`_serve()`, `shots()`). This was true before this diff. The diff's new `plugins/factory/README.md` paragraph lists both correctly. → seed: 2026-12-07-25
