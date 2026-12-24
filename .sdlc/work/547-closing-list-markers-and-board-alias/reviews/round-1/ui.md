VERDICT: PASS

No screenshot shows the change. Its only visible effect is the "GitHub issue #N" button (`.d-issue`) in a change's detail panel, which now also appears for a remote reached through an SSH alias. Neither screenshot opens a panel, and nothing in them shows the fixture taking its numbers from GitHub. I therefore haven't checked the button visually, and the pass rests on reading the code.

## Notes

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`. Neither shows the content overflowing, overlapping or scrolling sideways. The header pills wrap cleanly at 390px.
- **Styling:** `scripts/board.py:505` changes only where the link's base URL comes from. My search of `board.py` and `board.html` shows `c.issue` still feeding the same `.d-issue` button (`board.html:1102`), styled by existing rules. No change to the page's styling is among the changed paths.
- **Done well:** the board now asks the tracker for the link's base instead of keeping its own pattern. When there is no base, the card's `issue` is empty and the page leaves the button out rather than showing a broken link.
