VERDICT: PASS

I found nothing to change. Neither screenshot shows the new culprit line, so I judged it from `scripts/board.html` and `scripts/sdlc.py`.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Both show the Machine strip with `mem –`, no reading and no pressure. The culprit line never renders, so nothing in them overflows or clips.
- **Kept change, culprit overflow:** fixed. `machineLine` (`board.html:1422`) now puts the culprit in its own `.m-culprit` span after the meter row, outside the `nowrap` headline. The style (`board.html:198`) sets `white-space: normal; overflow-wrap: anywhere`, so it wraps at 390px and 1280px.
- **Kept change, stale culprit:** handled, but not the way I asked.
  - I asked for the culprit to be dropped when the reading is stale. The board mutes and slants it instead (`m-culprit stale`), beside `mem stale · <age> ago`. `status` dates it with the same age line (`sdlc.py:13940`), so an old reading doesn't read as current.
  - Both surfaces still name the process once stale. I accept this because the staleness is visible, but it is softer than what I asked for.
- **Kept change, docs:** both are in `docs/REFERENCE.md`. Lines 975–976 describe the agent-step park under `memory held outside the factory`. Lines 1289–1291 describe the `status` and board culprit line.
- **Colour only:** the culprit text is orange (`var(--wait)`) and has no icon. The words `memory held by …` carry the meaning, so nothing depends on colour alone.
- **Done well:** the culprit line reuses the existing `--wait` and `--muted` tokens and the `.stale` pattern the strip already uses. `board.html` and `status` share the same wording.
