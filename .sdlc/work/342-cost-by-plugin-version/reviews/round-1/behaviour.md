VERDICT: PASS

`retro` now does what the intent asks. I found nothing to change and no decision for the person.

I ran this branch's `sdlc.py retro` and the base commit `6e470b1a`'s on a scratch clone of this repo, on two windows. The clone's `[retro]` host commands were removed and its archive target set to `none`, so no test suite or tracker call ran.

**The window the intent is about** (the clone at the commit before `Retrospective 2026-12-11`):
- **`per_change`:** Tier 1 is n 22 with median $4.6421, and Tier 2 is n 24 with median $9.7002. These are the intent's figures.
- **`per_version`, Tier 1:** 1.13.0 has n 21 with median $4.708, and 1.14.1 has n 1 with median $2.4109.
- **`per_version`, Tier 2:** 1.13.0 has n 21 with median $10.9275, 1.14.0 has n 2 with median $8.3205, and 1.14.1 has n 1 with median $7.3672.
- **Unchanged figures:** no `cost` key other than `per_version` differs from the base script's output.
- **Cross-check:** I regrouped the changes myself from each `Close` commit's `Sdlc-Runtime plugin=` trailer. All five groups match on `n`, median dollars and total dollars. Each tier's group totals add up to `per_change`'s, for both dollars and minutes.

**The current window** (the clone at `6e470b1a`):
- `per_version` has one group: Tier 2 on 1.14.1, n 4.
- The only difference between the two reports is the new "By plugin version" table in `## Cost`, after the per-tier table.

## Notes
- **Checks:** the change folder has no `checks.md`, so there were no acceptance checks to assess. It is Tier 1, so there is no spec; I ran the closest path to the intent's Approach.
- **`mixed`, `unrecorded` and the no-version line:** neither window had a `mixed` or `unrecorded` change, so these rest on the two new tests, which pass.
- **Gate:** `build/round-1.gate.md` records a PASS on its second attempt, with `Scope: round`.
- **`docs/FEATURES.md`:** I didn't check it for a list of retro's JSON keys; the builder reports it has none.
- **A background run:** my first command, which ran all four `retro` calls on the current window, exceeded the 600s foreground limit and the harness moved it to the background. I waited for it to finish (exit 0) before going on. It isn't cited as one command below; its outputs are what the report diff reads.
- **Setting up the second window:** I moved the clone to `6fb91754^` inside a piped command, so that command isn't cited. The `git log -1` below shows where the clone ended up.

## Evidence

$ S=<tmp>/tmp.C0JXi8VLx1; diff $S/report-old.md $S/report.md

$ S=<tmp>/tmp.C0JXi8VLx1; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/new.json && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/old.json

$ S=<tmp>/tmp.C0JXi8VLx1; python3 -I $S/tools/cmp.py $S

$ S=<tmp>/tmp.C0JXi8VLx1; git -C $S/repo log -1 --format='%h %s' && git -C $S/repo diff --stat

$ uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
