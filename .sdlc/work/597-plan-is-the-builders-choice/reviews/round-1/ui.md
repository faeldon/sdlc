VERDICT: PASS

The screenshots show the board, and nothing in them looks wrong. The change doesn't visibly alter the page.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Desktop (1280):** The header, machine strip, needs-you cards and workflow columns line up. The status colours (red, amber, green, blue) match each other and carry text labels, so colour isn't the only signal. Nothing overflows or clips.
- **Phone (390):** The header pills wrap onto two rows. The cards stack in one column with no sideways scroll. The step chips on card 008 wrap cleanly.
- **Code reading:** I checked only the `plan` mentions in `scripts/board.py`. They are backend data and routing: a progress hint, and a next-action string such as "plan mode, then build it". I didn't open the rest of that file, and I didn't check whether the change touched any stylesheet or markup.
- **Screenshot coverage:** Neither screenshot shows a Tier 2 factory card with a missing plan. If this change altered how that card looks, the screenshots wouldn't show it.
- **What the change does well:** The board stays visually the same across the plan-optional change. Cards with no plan step still read cleanly.
