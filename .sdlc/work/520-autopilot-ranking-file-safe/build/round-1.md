The autopilot preview now makes sure the ranking file is ignored before anyone writes it. It also shows the run's bounds ahead of the ranking, whatever the ranking's length. The full gate passes: 7745 passed, 108 skipped.

The prompt calls this Tier 2, but `intent.md` says `tier: 1`, so I built to its Approach. I wrote a `plan.md` anyway because the change touches more than a couple of files. Nothing is committed.

## Slices

1. **The ignored folder.** `preview()` calls the existing `factory._reports(main)` when a ranking is needed or `--seeds` names any. That leaves `.sdlc/reports/.gitignore` and nothing else. A refused goal, or a preview that needs no ranking and names no seeds, still writes nothing.
2. **Bounds first, ranking capped.** `shown` now gives the goal, bounds, budgets, guards, then the ranking.
   - The new `ranking_block()` shows the first 20 seeds, then `- … <k> more in .sdlc/reports/autopilot-ranking.md`.
   - The hash, `ranking.lines` and what `--begin` fixes are still the whole ranking. The question's wording code is untouched.

I updated `AGENTS.md`, the factory README, the autopilot `SKILL.md` and the module's docstrings to match. The README's *What it takes* paragraph was refilled, so its diff looks larger than its change.

## Tests, and each one's broken run

- **Ignored before it is written:** with the `_reports()` call disabled, `test_the_ranking_file_is_ignored_before_it_is_written` failed on `?? .sdlc/reports/autopilot-ranking.md`. Both cases of `test_a_preview_for_a_ranking_writes_only_the_ignore_file` failed too.
- **Writes only when there is a ranking to hold:** with the call made unconditional, `test_autopilot_preview_writes_nothing` failed on "nothing written anywhere".
- **Bounds before the ranking:** with the block put back above `Bounds:`, `test_the_preview_shows_the_ranking` and `test_a_long_ranking_never_hides_the_bounds` both failed.
- **The cap:** with the slice removed, `test_a_long_ranking_never_hides_the_bounds` failed, showing seed 21 where the "10 more" line belongs. This test also checks that the hash, the lines and `--begin` keep all 30 seeds.

All of these breaks were put back before the final runs. `plan.md` didn't change during the build, and there is no `notes.md`.

## Decisions

- DECISION: [default: spec] How many seeds does the ranking block show before the "… more" line? Going ahead with 20 unless told otherwise.
  - OPTION: 20 — the whole of `shown` is at most 37 lines, so it fits the dialog's 40; a longer ranking's tail is read in the file
  - OPTION: 10 — a shorter dialog, matching the first-candidates list; an ordinary run of a dozen seeds would be cut
  - WHY: the intent left the number open, asking for one that shows a typical run whole while the bounds always fit

## Evidence

```
$ uv run --group dev pytest -q tests/test_autopilot.py
$ ! git grep -n -i "any factory step leaves" -- README.md AGENTS.md docs plugins skills scripts
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 520
```
