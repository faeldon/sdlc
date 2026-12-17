VERDICT: PASS

I found no required changes. The words are clear, and they match the board and `/sdlc:status`.

## Notes
- **What I read:** `intent.md`, both screenshots (I looked at the 1280 one), and the changed regions of `factory.py`, `sdlc.py` and `board.html`. I did not read the 390 screenshot, the README, the docs or the tests.
- **What the screenshots can't show:** the board's machine strip and the `status` Machine line aren't in the screenshot, because that board state has no live holds. I judged the strip from `board.html`. Its line, `slots by measured fit N, by fixed weight M`, matches `sdlc.py`'s Machine line word for word. Both now name slots, not steps.
- **The fallback line:** `<change>: no CPU reading now, so this step waits on its fixed weight: <slots text>` goes to stderr. That is the same channel as the first "waiting for slots" line, which the intent asks for. It names the change, says why the count changed, and gives the new slot count. The branch sets `cores` to None, so it runs once and the line prints once.
- **Smaller points:**
  - The board's per-card wait (`place · kind · duration · cause`) has no mention of the fallback. That is fine, because the intent only asks for the announcement on the wait's own channel.
  - The machine strip's text is a long single line. I couldn't check how it wraps at 390px, but it is plain text, so it shouldn't block the task.
- **What the change does well:** it changes only the printed words. No record or JSON field is renamed, and the board and `status` agree on the same phrase.
