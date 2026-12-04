# Decisions

- [x] D1 (builder round 1, default): Ship 272 independently of 265, in either order. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: either order — autopilot sends `handback` to the same `finish()` as `done`, so a change it holds still stays at `stage: build` and 265 can hand those back with or without this change; downside: a held change reads `handback` instead of `done` until 265 lands
  - OPTION: after 265 — 265 can build on `handback` directly; downside: this fix waits on 265
  - WHY: the intent's open question; nothing in this change depends on 265
