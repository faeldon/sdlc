VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:795: the new sentence "any other its red `needs you:` line, its way on the `next:` line" is awkward to read. Something like "any other stop shows its red `needs you:` line and its way on in `next:`" reads better. {docs S low}
- Done well: the REFERENCE.md edit covers both changes. The board card now shows a one-line mend state that isn't red, and problems fold under the card. The stale "each reason a plain line with the tool's own words under it" for a stopped landing was rewritten to point at the fold. I checked the `mending the <role>: asking it again for round <n>'s reply` wording and the fold wording against `board.html`, and both match.
- Nothing else needs a doc change. `board.py`'s docstring and CONTRIBUTING, README and AGENTS don't mention the old flag lines. The remaining REFERENCE lines about `mending` (lines 699 and 717) describe `status`, which this change doesn't touch.
- I read the diff, `intent.md`, and AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I ran grep for `mending`, `landing stopped` and `flag` across those docs and in `board.py`. There were no stale lines to check.
