DECISION: READY

**Why:** All 23 requirements are built. 19 are proved by tests the builder broke on purpose and watched fail, and 4 by `checks.md` sections that pass through `accept`. The code, behaviour and docs reviewers all returned PASS with no Critical or High findings. The gate is green, and the spec doesn't look wrong. The reviewers left only two docs nits and one note on `scripts/retro.py:3547`.

**Open items**
- None are CHANGE items. The three nits are minor wording points, and the `scripts/retro.py:3547` note is a behaviour that can stay as built. Neither reviewer raised an item that a later run would stop on.

**Decisions to confirm**
- CONFIRM: D1: the build runs the suite record on `SDLC_CPUS` workers when it is set, and on `-n auto` otherwise. The spec's Design says the build follows `tests/impact_map.py`, which does the same, and a plain shell still gets every core. This is a resource default with no published interface, so the person's yes at the landing is enough.

**What the person should see at the landing**
- SHOWN: The build departs from the spec's literal `-n auto` for D1, through `SDLC_CPUS`. — it follows the impact map the spec names as its precedent.
- SHOWN: Nothing tests the `could not start` failure kind, because it happens only when `sh` can't start. — the other four kinds are covered by tests.
- SHOWN: The behaviour reviewer ran `retro` from the worktree. It read the base branch's config, so it ran the full suite once, about 7 minutes. — the worktree's own `times` command went through `retro._times()` only in the pinned tests.
- SHOWN: A later same-day `retro` run that fails overwrites an earlier `ok` reading, so the report then shows the failure sentence and no table. — REFERENCE.md doesn't say so yet.

**A check only the person runs**
- PERSON: after it lands, from the main checkout, run `uv run --group dev python tests/suite_tally.py build` while no gate is running, then `.sdlc/suite-cost.py processes | head`. — the live `test processes` rows have not been seen.
- PERSON: run `sdlc.py retro`, then `retro --report` the same day, and check that `tests.times.state` is `ok` and that `## Tests` shows a table. — this confirms the kept reading end to end.

**For the person at ship**
- Look first at `scripts/indicators.py` (the per-kind hotspots and co-change), the `_keep_tests` and `TESTS_READING` code in `scripts/retro.py`, and `tests/suite_tally.py`.
- No published interface needs the person's approval beyond the retro report's new `## Tests` section. `{{tests}}` is optional in a host's override, and `TEMPLATE_READS` is unchanged.

- IMPACT: minor — a host's retro report gains a `## Tests` section and per-kind hotspot lists, and a host can keep a test report for the retro to read. Nothing a host already has is renamed or dropped.

**Undone items:** `notes.md` doesn't exist, so there are none to dispose of.

**How to recover**
- RECOVER: templates/retro.md: fix forward: restore the previous template text and drop `{{tests}}` from the renderer. A host's override that omits `{{tests}}` keeps working, because it isn't a template read. Reports already committed keep their `## Tests` section.
