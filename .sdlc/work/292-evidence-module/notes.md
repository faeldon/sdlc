# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: tests/test_windows.py:24: `SCRIPTS` omits `plugins/factory/scripts/run_state.py` and `autopilot.py`, so the Windows rules never check either module → bug: 2026-12-07-18
- [x] pre-existing: tests/test_windows.py:24: `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor `autopilot.py`, so its subprocess-encoding, `shell=True`, LF-write and one-platform-import checks never read them. → dropped: the same fault as the item above, which is filed as the bug
