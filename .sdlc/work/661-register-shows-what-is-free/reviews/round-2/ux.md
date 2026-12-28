VERDICT: PASS

The change kept from round 1 is made. In `scripts/board.html:1349`, the "Not taken" view now says "nothing free to start: All shows what holds each open seed" when open seeds exist but every one is held. "no open seeds" stays for an empty register. The `anyOpen` check at line 1347 counts both listed and waiting seeds, so the two cases can't be confused.

## Notes
- **Read:** the 1280x800 screenshot, and the filter code in `scripts/board.html` (lines 1327–1360, 2087–2089). I did not open the 390x844 screenshot or the other changed files.
- **Screenshots:** the screenshot shows the board with the drawer closed. I couldn't see the drawer's empty state, so I judged it from the code.
- **Filter pills:** each pill is a real button with `aria-pressed`. After a click, focus returns to the same pill (line 2089).
- **Done well:** the empty-state message names where to go next ("All") instead of stopping at "nothing". The "All" view also lists what holds each seed (line 1360).
