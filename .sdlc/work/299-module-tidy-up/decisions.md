# Decisions

- [x] D1 (builder round 1, default): Cut the heat indicator's per-file top from 15 to 12 so all eight files stay under the retrospective's 20k evidence limit? Going ahead with 12 unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: TOP 12, all eight files — every factory module is in the heat indicator; each file shows 3 fewer functions, and the rows no longer match the last retrospective's top 15 one for one
  - OPTION: TOP 15, only `evidence.py` and `parking.py` added — the Approach's literal list and the same depth as before; `run_state.py` and `autopilot.py` stay out, against the Outcome
  - OPTION: raise `EVIDENCE_LIMIT` — keeps 15 everywhere; it changes a limit every host's `retro.evidence` uses, for one indicator in this repo
  - WHY: the Outcome asks for every factory module, and the limit is a host-facing constant this change shouldn't move
