VERDICT: PASS

The screenshots don't show the changed panel. The fixture's `st.instructions` is empty, so the Focus priorities panel is hidden at both widths. This is a PASS with a note. My review of the styling comes from the code.

## Notes
- I read `index-1280x800.png` and `index-390x844.png`. Both show the board as it stood, with no regression. The header, Machine strip and cards are intact, and nothing overflows or scrolls sideways at 390px.
- The `.focus-panel` rules in `scripts/board.html` use existing tokens: `--ready-bg`, `--accent`, `--line`, `--ink`, `--muted` and `--panel`. All of them have dark-theme values, so the panel should be readable in both themes. No colour or size is hard-coded.
- `[hidden] { display: none !important }` (line 490) overrides `.focus-panel { display: flex }`. That is why the empty panel leaves no stray blue bar in the screenshots.
- Each row's `summary` uses `white-space: nowrap` with an ellipsis, so a long name can't overflow at 390px. The opened body keeps its line breaks with `pre-line`. I couldn't check either in a screenshot.
- Suggestion: add instructions to the screenshot fixture so a later round can check the panel at both widths. That includes a long name at 390px and the dark theme.
- The panel's nodes are all built through `h()` with text content, never an HTML string. That follows the board's rule.
- I didn't judge `orienting.md`'s plain-text update layout (R1–R4). It isn't visible in a screenshot, and the person directed it.
