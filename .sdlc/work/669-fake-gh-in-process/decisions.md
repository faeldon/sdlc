# Decisions

- [x] D1 (builder round 1, finding): The spec's Verification says the `real_gh` set "collects to 16 items". It collects to 18: `test_a_failed_reading_is_said_and_kept` has four cases, the signal test three, and the merged pull request adoption test two. The tests and the set are right; only that figure is off. → decided: seen at landing
- [x] D2 (builder round 1, finding): The remote gate warned twice that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets; raising it by about $90 would carry it there. → decided: seen at landing
- [x] D3 (behaviour round 1, finding): The build record says the `real_gh` set collects to 18 items, not the 16 the spec's Verification gives. Parametrized cases account for the difference, and the tests and the set are right. → decided: seen at landing
- [x] D4 (test round 1, finding): the spec says the `real_gh` set collects to 16 items. It collects to 18 (builder's `--collect-only -m real_gh` run). The spec's figure is wrong, not the tests. → decided: seen at landing
