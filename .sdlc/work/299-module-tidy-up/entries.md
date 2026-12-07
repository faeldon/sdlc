# 299-module-tidy-up — entries

Retire 2026-11-20-13: taken in by 299-module-tidy-up
Retire 2026-11-22-3: taken in by 299-module-tidy-up
Retire 2026-12-07-19: taken in by 299-module-tidy-up

## [2026-12-07-33] [idea] One read-if-file helper for factory_records.py's readers

Left undone by 299-module-tidy-up, carried forward when it landed: `factory_records.py` reads a file-or-empty in five more places (`reading()`, and the readers at lines ~587, ~617, ~672, ~1410), some without `errors="replace"`; one module-level helper could serve them all, but they differ in error handling, so it's left out of this change.
See .sdlc/work/299-module-tidy-up/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-07-34] [idea] Drop control characters from a park's NOTE lines on read

Left undone by 299-module-tidy-up, carried forward when it landed: A park's `- NOTE:` lines keep their control characters in both readers; nothing in core shows them today, but whatever does later should drop them as `read_park()` now does for the resource and holder.
See .sdlc/work/299-module-tidy-up/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-07-35] [bug] landing.py's docstring misses two places the factory runs a host command

Found by the review of 299-module-tidy-up.
pre-existing: [contract] plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too

Severity: low
Paths: plugins/factory/scripts/landing.py

## [2026-12-07-36] [bug] The factory README leaves shots out of where host commands run

Found by the review of 299-module-tidy-up.
pre-existing: [context] plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only.

Severity: low
Paths: plugins/factory/README.md

## [2026-12-07-37] [bug] REFERENCE.md's list of the factory's host commands is incomplete

Found by the review of 299-module-tidy-up.
pre-existing: [context] docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it.

Severity: low
Paths: docs/REFERENCE.md

## [2026-12-07-38] [nit] the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

Raised by the code review of 299-module-tidy-up, round 1: .sdlc/config.toml:60: the `retro.indicators` comment still says function heat reads "the four scripts", and `FILES` now holds eight; say "the scripts `function-heat.py` lists"

Theme: docs
Paths: .sdlc/config.toml
Cost: S
Value: med
Raised by: 299-module-tidy-up (correctness)
