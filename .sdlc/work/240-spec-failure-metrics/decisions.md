# Decisions

- [x] R1 (person, revise): Remove the code fence around the draft and the Resolved/Left notes from the spec's end; put those notes after a bare --- line.
- [x] D1 (builder round 1, default): A Tier 2 change whose records raise while being read from history goes under `missing_because` as `unreadable`. Going ahead with that unless told otherwise. → settled by the approver: spec R8 ("never a 0 for a change it can't read") and R10 ("say why the rest are missing") together require a reason word for a change whose records raise. `retro.py` (line 1139) counts it under `missing_because` as `unreadable`, so no figure is invented.
  - OPTION: `unreadable` — never a 0, and the cause shows in the coverage line; one more reason word than the spec names
  - OPTION: leave it out silently — matches the spec's text exactly; the coverage line then doesn't add up to the window
  - WHY: R8 says never a 0 for a change it can't read, and R10's coverage line must say why the rest are missing
- [x] D2 (builder round 1, default): Add `spec` to the Quality insight bundle, so the retrospective's insight agent sees the figures. Going ahead unless told otherwise. → settled by the approver: the intent's outcome is a retrospective that can say where specs fail, and the insight answers are how it says so. Round 1's security review found the new `spec` key holds only this repo's own change names and numbers, and the bundle stays local. `hosts_figures()` is untouched.
  - OPTION: add it — the Quality synthesis can talk about where specs fail; one more key in its bundle
  - OPTION: leave it out — exactly the spec's scope; the agent never sees the new figures
  - WHY: the intent's outcome is a retrospective that can say where specs fail, and the insight answers are how it says so
