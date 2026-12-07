# Notes

- [x] `factory_records.py` reads a file-or-empty in five more places (`reading()`, and the readers → seed: 2026-12-07-33
  at lines ~587, ~617, ~672, ~1410), some without `errors="replace"`; one module-level helper
  could serve them all, but they differ in error handling, so it's left out of this change.
- [x] A park's `- NOTE:` lines keep their control characters in both readers; nothing in core → seed: 2026-12-07-34
  shows them today, but whatever does later should drop them as `read_park()` now does for the
  resource and holder.

- [x] pre-existing: [contract] plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too → bug: 2026-12-07-35
- [x] pre-existing: [context] plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only. → bug: 2026-12-07-36
- [x] pre-existing: [context] docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it. → bug: 2026-12-07-37
