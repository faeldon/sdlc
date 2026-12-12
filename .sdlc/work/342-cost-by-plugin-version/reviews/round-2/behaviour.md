VERDICT: PASS

The rework made both changes kept last round. `retro` runs end to end, the split gives the figures the Approach describes, and nothing needs raising again.

- **Wording:** the `_plugin_version()`, `_cost()` and `_cost_text()` docstrings now say "at close". The report reads "By plugin version at close:" with a "Plugin at close" column. `docs/REFERENCE.md` drops the "only partly ran on" promise and says close doesn't write a line that reads as `mixed`. The test's header strings match.
- **The intent's window** (the scratch clone's `main` at the commit before `Retrospective 2026-12-11`):
  - `per_change` is Tier 1 n 22 with median $4.6421, and Tier 2 n 24 with median $9.7002. These are the intent's figures.
  - Tier 1 splits into 1.13.0 (n 21, median $4.708) and 1.14.1 (n 1, $2.4109).
  - Tier 2 splits into 1.13.0 (n 21, $10.9275), 1.14.0 (n 2, $8.3205) and 1.14.1 (n 1, $7.3672).
- **The current window:** there is one group, Tier 2 on 1.14.1 (n 4, median $11.0129). The report shows its table after the per-tier one.
- **Unchanged figures:** in both windows, every `cost` key other than `per_version` equals the base script's output. Each tier's group totals add up to `per_change`'s.

## Notes
- **Checks:** the change folder has no `checks.md`, so there were no acceptance checks to assess. It is Tier 1 with no spec, so I ran the closest path to the intent's Approach.
- **Scratch setup:** I ran `retro` in scratch clones with the working diff applied. I removed `[retro]` from their config, so no host command ran, and set the archive target to `none`, so no tracker call ran.
- **A first attempt that didn't count:** my first run for the intent's window used a detached checkout. `retro` reads the base branch, so it repeated the current window. I moved the clone's `main` back and reran the same two commands. The evidence below is from those last runs.
- **`mixed`, `unrecorded` and the no-version line:** neither window had such a change, so these rest on the two named tests, which pass.
- **Gate:** `build/round-2.gate.md` records `GATE: PASS`, with `Scope: round`.
- **Decisions:** D1 and D2 in `decisions.md` are still open defaults, and the rework follows what both assume.

## Evidence

$ S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/now-new.json

$ S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/now-old.json

$ S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/cmp.py $S now

$ S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --report > $S/report.md

$ S=<tmp>/tmp.8LZbFHu8xG; grep -n -A24 '^## Cost' $S/report.md

$ S=<tmp>/tmp.8LZbFHu8xG; git -C $S/past checkout -q -f -B main 6fb91754^ && python3 -I $S/tools/nohost.py $S/past && git -C $S/past log -1 --format='%h %s %D' main

$ S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/past-new.json

$ S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/past-old.json

$ S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/cmp.py $S past

$ cd <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version && uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
