# Decisions

- [x] D1 (builder round 1, default): Leave `--without-spike` out of the build skill's `argument-hint`, named only in `seed.md` and the docs? Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: leave it out — the skill stays under its byte budget; someone reading the hint won't see the flag
  - OPTION: name it and cut ~60 bytes elsewhere in `SKILL.md` — the flag is visible; this means editing unrelated skill prose in this change
  - WHY: the spec doesn't ask for the hint, and a cut elsewhere is outside this change's scope
