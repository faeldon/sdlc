VERDICT: PASS

The change is data-only. In `scripts/board.py`, `register()` now picks `next` as the first item whose command doesn't start with `held by `. No markup, class, colour or size changed, and I found no styling to judge.

## Notes
- I read both screenshots, `index-1280x800.png` and `index-390x844.png`. Neither shows the Next up box. The Seeds drawer or tab that holds it was closed in both, so I couldn't check the change's visual effect. This is a PASS with a note, as the brief says for that case.
- The page around the box holds up at both widths. At 1280 the cards sit in a grid with no overflow. At 390 the pills wrap, the cards stack and nothing scrolls sideways.
- Text contrast on the red, amber and green status labels is readable in the light theme. I didn't see the dark theme.
- I didn't open `tests/test_board.py`, and I didn't read `intent.md`, `spec.md` or the gate record. This review rests on `scripts/board.py` and the screenshots.
- The change does one thing well. It leaves the row's own `held by …` command unchanged, so the drawer still lists the held rows and says what holds each. Only the Next up pick skips them.
