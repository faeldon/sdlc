# Decisions

- [x] D1 (builder round 1, default): Set the history floor `HISTORY_MIN_WALL` at 2.0 seconds? Going ahead with 2.0 unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: 2.0 s — well above a command that never starts (milliseconds, or under a second for `uv` to start up), and under the shortest real step (a quick `check`, several seconds)
  - OPTION: 1.0 s — keeps more short real steps, but a slow failed start can still get past it
  - OPTION: 5.0 s — safest against failed starts, but may drop real quick checks from the history
  - WHY: the history rows store only cores, not wall time, so I had nothing measured to set it from; 2 s sits between the two cases the intent describes
