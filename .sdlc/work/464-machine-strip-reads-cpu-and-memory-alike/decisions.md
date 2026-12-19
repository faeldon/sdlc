# Decisions

- [x] D1 (builder round 1, default): Colour the bar's fills `--bar-cpu` #4a6a86 / `--bar-mem` #8a4fa3 (light) and #8fb3d1 / #d0a2e6 (dark)? Going ahead with these unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: muted blue for cpu, purple for memory — distinct from the four slot colours and from the wait and stop colours; a guess until the person sees it
  - OPTION: reuse `--wait` / `--accent` — no new variables; looks like a wait or a link, which it isn't
  - WHY: R8 only asks for a colour per class in each theme, and the meter already uses the slot colours
