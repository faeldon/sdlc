VERDICT: PASS

## Notes

Neither screenshot shows the change. No card in the fixture has a reviewer reply listed in `runs/unrun`, so no struck-through UNRUN chip is rendered and I judged that chip from the source (`scripts/board.html:123` and `:465-468`). The gate record for this round is green.

Screenshots read: `index-1280x800.png` and `index-390x844.png`. Both show the existing board holding its layout, with no overflow or clipping in the visible area. I only had these two captures, so the dark theme is judged from its tokens.

Smaller findings, neither required:
- `scripts/board.html:467`: only the `title` tooltip says what the strike-through means, and a phone has no hover. Visible text such as `code unrun` would make the state readable without it.
- `scripts/board.html:123`: a struck-through role name can read as "removed" or "cancelled", while the reply is actually waiting on a mend. A word on the chip would settle that too.

Done well: the UNRUN chip reuses the existing `.chip` shape and the `--muted` token, so it follows both themes with readable contrast. The strike-through is a cue that doesn't rely on colour, and dropping the pass-green keeps an unrun reply from looking like a PASS.
