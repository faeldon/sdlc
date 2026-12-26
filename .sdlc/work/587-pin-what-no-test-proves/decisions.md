# Decisions

- [x] D1 (builder round 1, default): Remove `_Run.once()`'s `sending` skip and keep its `done` skip? Going ahead with that unless told otherwise. → settled by the approver: The intent's Outcome says that if no test can make a skip matter, the skip goes and the reason is recorded here. The builder showed the `done` skip can fail a test (the lagging-listing test goes red without it), so it stays. The `sending` skip can't fail one, so it was removed. The security reviewer traced every removed `landed()` reader to a check that already runs before `once()`, and the code and test reviewers accept the removal.
  - OPTION: remove `sending`, keep `done` — the lagging-listing test fails without `done`; nothing in the suite ever reaches `sending`, because it reads the view each caller already checked; the cost is a touch on a sensitive file
  - OPTION: keep both — no change to `register_github.py`, but a branch stays that no test can make matter
  - OPTION: remove both — not safe: a lagging listing then resends every write that landed before the stop
  - WHY: the intent says a skip that can't be made to fail goes; `done` can, `sending` can't
  - REASON: spec
- [x] D2 (builder round 1, finding): while GitHub's listing lags, a rerun resends the stopped write itself (an issue opened or a comment posted whose answer was lost), and this was so before this change too: nothing on record says `done` and the listing can't show it. Writes before the stop are never resent. "Nothing filed twice" holds for those, and for the stopped write only once the listing has caught up. → decided: seen at landing
- [x] D3 (behaviour round 1, finding): D2 in `decisions.md` is a real behaviour gap, though it was there before this change. While GitHub's listing lags, a rerun resends the write that was stopped (an issue opened or a comment posted whose answer was lost). Writes before the stop are not resent. → decided: seen at landing
