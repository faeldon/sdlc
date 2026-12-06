VERDICT: PASS

## Notes

**Read:** both screenshots (1280×800 and 390×844) and the register parts of `scripts/board.html`. That covers the header button, the seed card, the seed row, the register view in the drawer, and the open and close handling. I did not read the Python and test changes.

**Task:** From the board you can see how many seeds are open from the header button ("4 open seeds"). The button opens "The register" in the drawer, which shows what `status` recommends next, each theme's seeds and the command that takes a theme's ideas as one change. A seed being drafted by the factory shows as its own dashed card in Designing. The card says where the draft is, for example "the spec-writer is running · 2s so far".

**States:**
- Register unreadable: the button reads "register: can't read", and the drawer shows the problem text as a flag.
- No open seeds: the drawer says "no open seeds".
- Nothing to recommend: it says "Nothing ready to start next."
- Seed card states: each of the four draft states has its own plain wording, and any problems fold open under the card.
- Loading: I couldn't see a loading state. The button stays hidden until `st.register` arrives, which is acceptable.

**Reach:**
- The header button is a real `<button>` with `aria-haspopup="dialog"`.
- Focus moves to the close control when the drawer opens, and returns to the button when it closes.
- The recommended seed row is marked in text ("next: ") and with `aria-current`.
- At 390px the button wraps cleanly under the header and the task still works. The phone screenshot is cropped at the Needs you column, so the Designing seed card isn't shown there. Its layout is the same as the other cards.

**Smaller findings:**
- The seed card is a non-interactive div, so a person can't open it for more detail. The comment explains why (its folder is private), and the card's state line says what to do next, so this is acceptable.
- The word "seed" and the "T2" badge appear without explanation. The register view's headings partly cover this, and this is a tool for people who know the process.

**Done well:** the "next:" marker doesn't rely on colour alone. The drawer's open/close focus handling is correct. The poll-driven repaint only updates the button text when it changes, so focus isn't disturbed.
