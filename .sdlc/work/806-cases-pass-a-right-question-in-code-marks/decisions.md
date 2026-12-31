# Decisions

- [x] D1 (builder round 1, default): Allow a code mark around the outcome id in `intent-product` (`` serving `O1` (Unaided setup) ``)? Going ahead with it unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: allow it — the same gap as the listed parts, and a marked `O1` reads as naturally as a marked change name; one more optional backtick
  - OPTION: leave the outcome id plain-only — keeps to the intent's literal list (path, change name, seed or finding id, stage, branch); a reply marking `O1` would still fail the case
  - WHY: the Outcome asks that each grader pass a right question however it is marked, and the outcome id is the one marked-up part this question has besides the change name
  - REASON: spec
