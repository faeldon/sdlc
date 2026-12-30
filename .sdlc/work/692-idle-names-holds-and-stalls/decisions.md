# Decisions

- [x] D1 (behaviour round 1, finding): the builder's reconstruction leaves out dialog waits (`asked`), so some dialog time may be counted as stall in the 5,648-minute figure. → decided: seen at landing
- [x] D2 (behaviour round 1, finding): the hold total is 3,209 minutes, not the intent's 4,060. Most holds were released before the change's first run, so that time falls in `queued`, not `idle`. The builder reported this. → decided: seen at landing
