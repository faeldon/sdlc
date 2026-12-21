VERDICT: CHANGES

- CHANGE: scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix it, then land again" above `→ now: patching · <step>`, so the person is told to fix and land while the factory is patching. While `entry["patching"]` is set, make the row and its hover say the patch round is running and to wait for it (e.g. "Landing stopped at <step> · patch round <k> is fixing it, wait"), leave `column()` and `needs_of()` alone, and pin it with a test that has both a land stop and a running round

## Notes

**What I read.**
- Both screenshots, `index-1280x800.png` and `index-390x844.png`.
- `intent.md`, `spec.md`, `decisions.md`, `build/land-1.md` and my build round's review.
- The patch and deploy code in `board.html`; `yours()`, `_patching()` and `next_action()` in `board.py`; `needs_of()`, `column()`, `deploy_line()` and `deploys_of()` in `sdlc.py`; `read_land_stop()` in `run_records.py`; and `cmd_patch()` in `patch_round.py`.
- I didn't open the landing gate record or the whole diff, and I ran nothing.

**What I couldn't see.** Neither screenshot has a patch round or a waiting deploy, so I judged both from the code. The finding above comes from reading it too:
- `cmd_patch()` writes only the ask record, and I found nothing that clears a `stop` or `eject` in `runs/land-step.md` when a round opens.
- `needs_of()` therefore still names the stopped landing, and `yours()` puts that first.
- `next_action()` already ranks the patch round ahead of the landing (R16), so the drawer's copy box under "Landing stopped" reads "the factory is patching it…". The two disagree.

My build-round PASS missed this.

**Smaller findings, none blocking.**
- `board.html:874`: a stopped patch round gives its reason only in a `title`, which touch and keyboard users can't reach. The B rows do the same.
- `board.html:875`: a running round's "end" cell is an empty pill. Leaving the cell out would read better, but R13 allows "nothing yet".

**Done well.** A deploy handed to the person now says "waiting on you" in the badge, drawer and `status` line, not "stopped". The person's command can be copied and is never run.
