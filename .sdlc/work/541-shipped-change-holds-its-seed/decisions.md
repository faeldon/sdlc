# Decisions

- [x] D1 (builder round 1, default): Should a seed that comes after a shipped change's seed read `ready` with a wait on that change, as behind an open change? Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `ready`, with the shipped change in `depends_on` — the same rule for open and shipped, and the new change can be held until the first one closes; the seed is listed before that close
  - OPTION: `waiting` until the `Close` commit — follows the Outcome's words; needs a separate rule for shipped changes, and the seed would go from `ready` back to `waiting` when the first change ships
  - WHY: the Outcome's first line says a shipped change holds seeds "exactly as an open change does"
  - REASON: spec
- [x] D2 (builder round 1, finding): The Outcome says a seed that comes after a shipped change's seed "stays `waiting` … as it would for an open change", but behind an open change such a seed reads `ready`, with that change's number in `depends_on` (since 294). The two halves of that line can't both hold. → decided: seen at landing
- [x] D3 (builder round 1, finding): The Approach says `next_up()`'s `live` set frees a dropped change's seed even if one is passed by mistake. It does so only for `After:` seeds and nits: the seed itself would read `building`. No caller passes a dropped change, so I left it as it is. → decided: seen at landing
