# Decisions

- [x] D1 (builder round 1, finding): Nit 2026-12-26-31 was already done by 590's patch round (R1), test included, so this change builds nothing for it. → decided: seen at landing
- [x] D2 (builder round 1, finding): `_post_once()`'s `there()` skip is reachable and stays; `test_a_stopped_verdict_posts_once` shows it. The change's title says it goes. → decided: seen at landing
- [x] D3 (builder round 1, finding): `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes, not the one being posted, so a stopped re-triage of an issue that already has a verdict can lose the new verdict. Left in `notes.md`. → decided: seen at landing
- [x] D4 (behaviour round 1, finding): The title says "an unreachable skip goes", but `_post_once()`'s `there()` skip is reachable, so it stays. A test reaches it. The title no longer matches what the change does. → decided: seen at landing
- [x] D5 (behaviour round 1, finding): Nit 2026-12-26-31 (`issue_drop()` trusting only `TRUSTED` authors) was already done by 590's patch round, so this change builds nothing for it. That fits the intent's Outcome only because a test for it already exists. → decided: seen at landing
- [x] D6 (behaviour round 1, finding): `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes on the issue, not the one being posted. A stopped re-triage can lose its new verdict. The builder left this in `notes.md` as an unticked item, and ship will have to give it a disposition. → decided: seen at landing
