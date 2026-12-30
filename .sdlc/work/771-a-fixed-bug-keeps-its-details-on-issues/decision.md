DECISION: READY

**Why:** All five reviewers passed in round 1, with nothing Critical or High open. The builder broke each new guard and saw its test fail. `./check.sh`'s gate ran to `claude plugin validate --strict`, which passed. The two open notes are gaps in test coverage, not gaps in the requirements. The one check left for a person is live-GitHub only, so it doesn't stand in for a test the repo could run.

**Open items:** None. The reviewers raised only nits, and they are weighed below.

**Decisions to confirm:** None. `decisions.md` doesn't exist, so there are no blocking decisions or defaults.

**What the person should see at the landing**
- SHOWN: Close records a bug's details quietly from git history when GitHub can't be read but history holds the entry (F2). No `fixes_unknown` line appears in that case, which is reasonable but not visible in the report.
- SHOWN: A fixed-bug entry that exists but lacks a field such as `Paths` leaves that detail `unknown` without being counted in `unknown_details` (F1). The lower-bound sentence can therefore under-report for that bug.

**A check only the person runs**
- PERSON: After landing, run `sdlc.py retro` against live GitHub in this repo and check that `bugs.unknown_details.count` is 0. This is the Outcome's "covers all 23"; the maintainer runs it.

**For the person at ship:** Start with `scripts/closing.py: fix_trailers()` and `fix_fields()`. Then look at `scripts/register_github.py: entries_of()`, `scripts/retro.py: fixed_bugs()` and its three call sites, and the `Sdlc-Fixes:` paragraph in `docs/REFERENCE.md`. The change touches no published interface beyond the trailer format. The format is unchanged, and the intent's Contracts section allows extending it.

- IMPACT: patch — the retrospective's bug figures and the `Close` commit's `Sdlc-Fixes:` line become more accurate on a GitHub register. Nothing anyone receives changes in format, and no key or setting is added.

**Each undone item's disposition**
- UNDONE: `retro()` fills the fixes on the full history it passes to `rework_splits()` (the rework links' `by_version`). No test shows that fill alone: a version row appears only once its newest change is `ESCAPE_HORIZON_DAYS` old, which the fixture doesn't build. The window's links and the escape rate over all history are both tested, and a broken run of each fails. → nit: tests/test_bugs.py, scripts/retro.py: prove the `rework_splits()` fill with a fixture that reaches the version horizon {robustness S low}
- UNDONE: A train lands each change through the same `ship` and `close`, and so through the same `fix_trailers()` call, as a direct landing does. The tests cover local, direct and pull-request landings and a rerun after the bug's retirement, but no train on issues. → nit: tests/test_register_github.py, scripts/closing.py: add a train-landing case to the issues-register fix-trailer test {robustness S low}
