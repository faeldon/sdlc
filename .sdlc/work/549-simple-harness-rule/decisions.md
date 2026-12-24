# Decisions

- [x] D1 (builder round 1, default): Add `proposed: [I1]` to the intent's frontmatter? Going ahead with it unless told otherwise. → settled by the approver: the intent's Outcome requires I1 to be scored done "by this change's `proposed:` line", so the line has to exist. `intent.md` now holds `proposed: [I1]`, and a check in `checks.md` covers it.
  - OPTION: add it — the next retrospective scores I1 done, as the Outcome says; it edits the approved intent by one line
  - OPTION: leave it out — the approved intent stays as it was; I1 is carried as open, and that Outcome isn't met
  - WHY: the Outcome names "this change's `proposed:` line", the design notes give it as `proposed: [I1]`, and `scripts/retro.py` scores a proposal from that line
  - REASON: spec
