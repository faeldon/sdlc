DECISION: READY

**Why:** All three round 1 reviewers passed the change, and the gate passed on its second attempt; the first failed only on one over-long line in `AGENTS.md`. Each Outcome bullet has code, the new behaviour has tests, and no Critical or High finding is open. The one open default is a small, repo-local setting that you can confirm at the landing.

**Open items**
- None: no reviewer raised a CHANGE. The code reviewer's two nits (F2, F3) and the pre-existing findings are covered below.

**Decisions to confirm**
- CONFIRM: D1: the build keeps each file's top 12 functions instead of 15 in `.sdlc/function-heat.py`, so all eight files fit under the retrospective's 20k evidence limit. The intent's Outcome requires every factory module. The cut affects only this repo's heat indicator and is easy to reverse, so your yes at the landing is enough.

**For the person at ship**
- Look first at the two `read_park()` copies (`scripts/factory_records.py` and `plugins/factory/scripts/parking.py`), the one change in what users see. The behaviour reviewer confirmed that `status` and `status --json` held none of the control characters. The board was checked by reading the code, not by running it.
- Then look at `TOP = 12` in `.sdlc/function-heat.py` (D1).
- F2: this change leaves the `retro.indicators` comment at `.sdlc/config.toml:60` saying "the four scripts" when there are now eight. It is recorded as a nit, not fixed.
- F3 (dismissed as minor): a resource or holder made only of control characters would show as empty.
- No published interface is touched.

- IMPACT: patch — control characters in a hand-edited park record no longer reach `status` or the board; the rest is tests, wording, this repo's indicator and refactors.

**Undone items**
- UNDONE: `factory_records.py` reads a file-or-empty in five more places (`reading()`, and the readers at lines ~587, ~617, ~672, ~1410), some without `errors="replace"`; one module-level helper could serve them all, but they differ in error handling, so it's left out of this change. → seed: One read-if-file helper for factory_records.py's readers
- UNDONE: A park's `- NOTE:` lines keep their control characters in both readers; nothing in core shows them today, but whatever does later should drop them as `read_park()` now does for the resource and holder. → seed: Drop control characters from a park's NOTE lines on read
- UNDONE: pre-existing: [contract] plugins/factory/scripts/landing.py:15: the module docstring still calls `_run_check()` "the only place it runs a host's command", but `open-seed`'s `_run_setup()` and `shots` run host commands too → bug: low: plugins/factory/scripts/landing.py: landing.py's docstring misses two places the factory runs a host command
- UNDONE: pre-existing: [context] plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only. → bug: low: plugins/factory/README.md: The factory README leaves shots out of where host commands run
- UNDONE: pre-existing: [context] docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it. → bug: low: docs/REFERENCE.md: REFERENCE.md's list of the factory's host commands is incomplete
