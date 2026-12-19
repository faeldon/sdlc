VERDICT: PASS

The screenshots don't show the new memory-pressure states. The fixture has no pressure reading, so the Machine strip shows only `mem –`. The change's page edits sit in `scripts/board.html`, and I judged them by reading the CSS and JS.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. At both widths the strip, cards and badges lay out cleanly. Nothing overflows, clips or scrolls sideways, and at 390px the three Machine sections stack and the pills wrap.
- The new `.m-mem.critical` rule uses the existing `--stop` token, alongside the existing `--wait` and `--muted` rules. The `m-mem` colours come from tokens, with no hard-coded values. The `--bar-mem` token already has values for both themes.
- Pressure isn't shown by colour alone. The hover title says "the kernel reports (critical) memory pressure", and `critical` is bold (700) where `over` is 600. The `culprit_line` text, "memory held by X, N GB", is also plain text.
- I couldn't check the contrast of the pressure and critical states in either theme, because no screenshot shows them. They reuse `--wait` and `--stop`, which the page already uses for text elsewhere, so I expect them to read fine.
- The change reuses the `parked` step style and its `⏸` word, so the page needed no new styling for parking.
- Not shown by any screenshot, so I judged it from the CSS only: the pressure state at 390px, where the text "memory held by <process>, N GB; the factory's own steps hold N GB" may wrap in the narrow Machine strip.
