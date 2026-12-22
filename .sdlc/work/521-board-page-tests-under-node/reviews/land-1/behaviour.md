VERDICT: PASS

The rewritten board page tests still pass on the rebased change, and I found nothing for the builder to fix.

## Notes

- **checks.md:** the change folder has none, so there are no acceptance checks to assess. There is no `spec.md` either; this is a Tier 1 change, so I used the intent's Approach.
- **End-to-end path:** the change only touches tests, so I ran the new and rewritten tests in `tests/test_board.py` under node. The result was 25 passed and 1 xfailed, and the slowest test took 0.30 s.
- **Scope:** the diff shows no change under `scripts/`, `.github/` or `plugins/`, which matches the intent's "`scripts/board.html`'s behaviour doesn't change".
- **The one xfail:** `paintDeploy()` still writes to `#d-needs` at `scripts/board.html:1940`, while the markup's id is `d-yours`. It is already recorded in `decisions.md` (D1 and D2) and `findings.md` (F1), so I haven't raised it again.
- **Mutations:** I did not rerun any in this landing round.
- **The suite:** `build/land-1.gate.md` records `./check.sh` as PASS. I did not run the gate or the whole suite.

## Evidence

```
$ cd <path-to-clone> && uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-1}" -rxs --durations=8 tests/test_board.py -k "attention_band_leads or tab_cycles_the_open or render_key_holds or rebuild_puts_focus or live_regions_change or empty_column_says or markdown_file_is_rendered or hidden_raw_toggle or border_shows_only or count_opens_the_seeds or machine_lines_are_built or wont_reload or subtitle_names_no or running_deploy_card or deploy_drawer_is_built or closing_a_deploys or needs_you_and_stalled or keeps_tab_inside or aria_live_sits or only_a_markdown or skips_a_hidden or band_shows_only or seeds_view_and_seed_cards"
$ cd <path-to-clone> && git diff --stat dba2148438a1f85c847b6583ebb9fe1f4759fd7b...HEAD -- scripts .github plugins; git grep -nE 'd-needs|d-yours' -- scripts/board.html
```
