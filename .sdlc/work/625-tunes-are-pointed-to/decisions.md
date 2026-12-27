# Decisions

- [x] D1 (builder round 1, blocking): The factory half needs 616's `factory.py tune` and its skill, which aren't on this branch's base. Wait for 616 to land and resume this change on top of it, or ship the core half now and file the factory half as a seed? Recommend waiting for 616. → decided: ship the core half now; file the factory half as a seed in `entries.md`
  - OPTION: wait for 616, then resume on it — one change meets the whole Outcome, as the intent planned; 625 is held until 616 lands
  - OPTION: ship the core half now; file the factory half as a seed in `entries.md` — the retrospective's pointer lands sooner; the two tunes still don't point at each other until a second change
  - WHY: the intent's constraint says to land 616 first, and 616 is already at `stage: test`, so the wait should be short
  - REASON: scope
