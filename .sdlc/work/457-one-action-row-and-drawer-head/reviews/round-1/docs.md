VERDICT: PASS

The diff leaves no doc false. `docs/REFERENCE.md` and `docs/FEATURES.md` already carry the edits this change needs.

- **Card and drawer text:** the old `needs you:`, `next:`, problems-fold and "escalated: answered" wording is gone from the board sections.
- **New behaviour:** the action row, its states and badge, `yours` on `/state.json`, the drawer head, the Yours section and the GitHub issue button are all described.
- **Other docs:** `README.md`, `AGENTS.md` and `docs/CONTRIBUTING.md` have no board-card claims that the diff changes.

## Notes
- NIT: docs/REFERENCE.md:987: this line is about `/sdlc:status`'s `■ Needs you` section, which keeps its `needs you:` line. The clause "which on the board leads the attention band" sits next to it and could be read as describing the board's cards. A clearer split would settle it. {docs S low}
- Done well: the one action row is described once, with each state and the badge rule. FEATURES.md points to it rather than repeating it.
- Read: AGENTS.md, README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `intent.md`, the docs diff and the status and diff stat. I grepped the docs for leftover old-card wording. I did not read `spec.md` or `plan.md`, and I did not read the `board.py` or `board.html` diffs, so I did not check REFERENCE's described states against the code.
