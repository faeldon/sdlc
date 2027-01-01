# Decisions

- [x] D1 (builder round 1, default): Leave `runs/parked.md` out of what the landing searches in records filed before this change? Going ahead with leaving it out unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: leave it out — the next gate attempt that isn't busy removes a park, so an old one seldom lands; a park written from now on is already cleaned
  - OPTION: search and clean it too — covers an old park still there at landing; adds a seventh record type to the scan
  - WHY: the intent names only the gate, acceptance-check and hand-gate records for older text
  - REASON: spec
