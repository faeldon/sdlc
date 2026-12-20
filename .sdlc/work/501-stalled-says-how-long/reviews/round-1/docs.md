VERDICT: PASS

The docs match the diff. I found no false lines and no missing ones.

- **`docs/REFERENCE.md`, Stalled section (~line 1016):** the `status` line now reads `stalled at <step> for 25 minutes: …`, with how long it has sat (in hours past the hour, days past the day). This matches the `print_status` change.
- **`docs/REFERENCE.md`, board row states (~line 1104):** `Stalled at arbitrate for 25 minutes` matches `yours()` in `scripts/board.py`.
- **Deploy drawer wording:** no doc quotes `sdlc.py deployed cleared it`, so the `board.html` edit leaves nothing stale. I grepped README, AGENTS.md, CONTRIBUTING and REFERENCE.
- **Other docs:** AGENTS.md, README.md and CONTRIBUTING.md don't mention the old `since HH:MM UTC` stall wording.

## Notes
- NIT: `docs/REFERENCE.md:1017-1019`: the sentence "how long it has sat (in hours past the hour, days past the day) and the command…" reads a little awkwardly. Rewording would help {docs S low}.
- NIT: `docs/REFERENCE.md:1017-1019`: the new text is wrapped unevenly. The paragraph could be reflowed {docs S low}.
- Done well: the same `idle_for()` function feeds both `status` and the board, and the REFERENCE.md examples were updated in both places it quotes the stall wording.
- Read: the diff, `intent.md`, and AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md (grep plus the Stalled section). I ran no gate.
