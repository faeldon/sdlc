# Decisions

- [x] R1 (person, revise): yes, send it back. The plugin ships two built-in questions instead of three (R12). (1) Stops and waiting time by stage: per stage over the window, the changes measured, the person's stops, and the minutes of response and away, from `stage`. (2) Bugs that got past review: per severity over the window, the bugs fixed, how many trace to an introducing change, how many of those had a recorded review, and how many of those reviews left a finding unfixed (disposition `minor`, `wrong`, `intentional` or `recorded`), from `fixed_bug`, `review` and `finding`; what it says must not claim the finding was the bug. Drop findings by class: on a factory change `class` holds the reviewer and round, which the report's "Findings by who raised them" mostly shows already, and on hand-built changes classes rarely repeat. Drop first gate pass by tier: `gate_attempt.id` is the order records were listed in, never the order gates ran, so it can't say which attempt was first, and only 5 of this repo's 90 hand-built changes have a gate record.
- [x] D1 (builder round 1, default): Allow `WITH RECURSIVE` in the question guard? The guard as the spec words it refuses recursive queries, so R5's never-ending recursive test could never reach its time limit. Going ahead with allowing it, for questions only; `records` is unchanged, as R4 says. → decided: the assumed default, confirmed when landing
  - OPTION: allow it for questions — the time limit bounds it, and it can build a series of weeks; the guard differs from `records`' in one more way
  - OPTION: keep refusing it — one guard rule for both; R5's test needs another never-ending query, and no question can recurse
  - WHY: R5 names a recursive query, and the time limit exists to bound one
  - REASON: spec
- [x] D2 (builder round 1, default): Refuse the experience table's header too under R11? The next retrospective reads it back as well (`_last_experience()`). Going ahead with refusing all five headers. → decided: the assumed default, confirmed when landing
  - OPTION: all five — covers every header read back; one more than the spec lists
  - OPTION: the spec's four — exactly as written; a question shaped as the experience table could pass itself off as the person's rating
  - WHY: the spec's review classes ask for every header read back
  - REASON: spec
- [x] D3 (builder round 1, default): Prove R16 with an added test? The spec's named test passes with a stale template hash. Going ahead with `test_this_repos_setup_record_holds_each_template_s_hash` in `tests/test_defaults.py`. → decided: the assumed default, confirmed when landing
  - OPTION: add the test — any template edit without a re-record fails the suite; one more test
  - OPTION: the spec's test alone — nothing added; R16 stays unproved
  - WHY: a test that can't fail proves nothing
  - REASON: spec
- [x] D4 (builder round 1, finding): `sdlc.py retro` raises a `TypeError` in a repo with no base branch (in `_workarounds()`), before any question is read, and it did before this change. So R2's no-base case is tested on `_saved_questions()` and `_questions()` directly. It's in `notes.md`. → decided: seen at landing
