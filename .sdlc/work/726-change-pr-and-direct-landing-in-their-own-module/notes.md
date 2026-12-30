# Notes

- [x] The push guard's `GIT_PUSH` (`tests/test_skills.py`) reads a push only where git's first → dropped: the same gap is the pre-existing item below, which carries the fix.
  argument is a bare name: `sdlc._git(c.main, "push", …)` slips past it, since `\w+,` stops at the
  dot. Every push today is written `_git(home, …)`, so nothing escapes now, but a push written the
  other way in any core file would pass the gate. Found while planting a push in `land_change.py`
  for this change; left alone because the change is a pure move.

## Findings

- `REMADE` stays in `closing.py`, though only moved code reads it: it is built from `LANDED_VIA`,
  which the kept `proposed_entry()` reads, and a module-level `sdlc.closing.LANDED_VIA` in
  `land_change.py` would read `sdlc` while the file loads (`test_the_modules_read_nothing_while_loading`
  caught it). The calls decided, as the intent says: 100 names moved, not the seed's 99.
- `_step_register()` moved, though it sits among close's steps: only `_finish_steps()` and
  `_finish_direct()` call it.

- [x] pre-existing: tests/test_skills.py:896: `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`). A push written as `sdlc._git(c.main, "push", …)` or `_git(self.root, "push", …)` would get past the "only the named steps push" guard without a word. No current push is written that way, so nothing gets through today. The fix is to widen the first argument to `[\w.]+,` (or match any argument up to a top-level comma) and add a planted case written with an attribute argument. The builder found and noted this in `notes.md`. It is not this change's code. → nit: 2026-12-30-71
