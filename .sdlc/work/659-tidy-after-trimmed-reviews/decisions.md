# Decisions

- [x] D1 (builder round 1, finding): Seed 2026-12-28-25's premise doesn't hold. `_record_land()` carries a round's `LEFT-OUT:` lines into every later step of that round, `close` included. The board reads them from that record until close removes the folder, and no card outlives the close. 651's own tests already pin both halves. So part 1 adds an end-to-end test and no code. → decided: seen at landing
