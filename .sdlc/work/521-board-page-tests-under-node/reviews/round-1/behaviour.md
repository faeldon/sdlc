VERDICT: PASS

- FINDING: Several behaviour checks that were `portable` are now `needs_node` tests without that mark, so CI's Windows job no longer runs them (the render key, focus after a rebuild, the empty column, the subtitle, the deploy drawer among them). `.github/workflows/check.yml` is unchanged, as the intent asks, but Windows coverage of these behaviours is narrower than before.

The deploy drawer bug the builder found is real: with `$("d-needs")` changed to `$("d-yours")` in a scratch copy, the strict `xfail` test passes (XPASS). It is already in the ledger as D1 and D2, so I haven't raised it again.

## Notes

- **checks.md:** the change folder has none, so there are no acceptance checks to assess.
- **End-to-end path:** this is a Tier 1 change to tests only, so the path is the new and rewritten tests run under node. They gave 25 passed and 1 xfailed, and the slowest took about 0.3 s. `git diff --stat -- scripts .github` printed nothing, so no product or CI file changed.
- **Mutations:** I broke the page in a scratch copy in 15 ways of my own, across the rewritten tests. Each turned at least one of its selected tests red. The script's 16th entry is the `d-needs` fix, which shows as "failed" because the strict `xfail` passed.
- **Not every outcome row was repeated:** the builder's full mutation list in `notes.md` was not rerun one by one.
- **Remaining source-text reads:** the grep of `tests/test_board.py` still shows a few, around lines 2613, 2839 and 6825. From their line content and the diff, I take them to be contract checks outside the 15; I did not read each one.
- **The suite:** the gate record `build/round-1.gate.md` is PASS with `Scope: round`. I did not run the gate or the whole suite.
- **A refused start:** my first command of the session exited 75 because the machine's slots stayed short. It only read files, and I read them again successfully.

## Evidence

```
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" -rxs --durations=8 tests/test_board.py -k "attention_band_leads or tab_cycles_the_open or render_key_holds or rebuild_puts_focus or live_regions_change or empty_column_says or markdown_file_is_rendered or hidden_raw_toggle or border_shows_only or count_opens_the_seeds or machine_lines_are_built or wont_reload or subtitle_names_no or running_deploy_card or deploy_drawer_is_built or closing_a_deploys or needs_you_and_stalled or keeps_tab_inside or aria_live_sits or only_a_markdown or skips_a_hidden or band_shows_only or seeds_view_and_seed_cards"
$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/mutate.py
$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/xpass.py
$ git diff --stat -- scripts .github; git grep -nE '_page_parts\(\)|script = |\.search\(.*script|in script|_CARDS_DOM|_DRAWER_RUN' -- tests/test_board.py
```
