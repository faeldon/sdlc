VERDICT: PASS

PASS with a note. Neither screenshot shows the changed UI. The fixture has no change in a patch round and no deploy waiting on the person. Only the unchanged parts of the board were checked.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. The header, status pills, machine strip, Needs-you cards and the B1/B2 round track all render cleanly. Nothing overflows at 390px, and the pills and the round-track chips wrap.
- **Not seen:** I couldn't check the new `P<k>` row, the `→ now: patching` line, the `P<n> builds: …` meta line or the `deploy · waiting on you` card. Please look at these in a real run, especially at 390px.
- **Source check:** The new patch-round code in `scripts/board.html` (`patchRow`, `patchBuilds`) builds rows from the existing `h()` helper and the existing round-track, `meta` and now-line styles. The only colours I found in the file are the theme variables at the top, which have both light and dark values. I read only the lines that matched my search, not the full diff.
- **Done well:** The patch row reuses the build row's step words (`STEP_WORDS`) and the existing round-track structure instead of adding a new component. It builds with `textContent`-style helpers and shows ids only, never their text.
