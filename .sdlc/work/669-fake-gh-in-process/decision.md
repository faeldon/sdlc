DECISION: READY

**Why:** All 16 requirements are built and tested. Each has a test that the builder broke and watched fail, and `./check.sh --round --remote` passed (`GATE: PASS`). All five reviewers returned PASS with no CHANGE items. The only production edit is one line, `readiness()` in `scripts/trackers/github.py`, which now goes through `_gh`. The security review found no new exposure there. The profiler re-measure is a person's step. The spec's Verification lists it as "not a requirement's check", and the reviewers and the repo's tests already cover each requirement, so it stands in for no test.

**Open items**
- None. Every reviewer's verdict is PASS, and `notes.md` doesn't exist, so no CHANGE is unresolved.

**Decisions to confirm**
- No blocking decisions and no open defaults. D1 to D4 are all `finding` lines, and D1, D3 and D4 say the same thing, so they are not looks.

**Other reasons to escalate:** none.

- SHOWN: The spec says the `real_gh` set collects to 16 items. It collects to 18, because the parametrized cases (four, three and two) add up to more. The tests and the set are right, and only the figure is wrong. It's the subject of D1, D3 and D4. — it tells the person why the `-m real_gh` run shows 18 items.
- SHOWN: The remote gate warned twice that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29. Raising it by about $90 would carry it to the monthly reset. — until the budget is raised, remote gates may fall back to local.
- SHOWN: Two reviewers raised wording nits, and neither is in `notes.md`. `docs/CONTRIBUTING.md:89` ("only one can be timed out") is terse. `tests/test_fake_gh.py:119` calls the original through `stand_in.__wrapped__`, which depends on how the stand-in is wrapped. — both are low-value and don't block the landing.
- SHOWN: `readiness()`'s `gh auth token` call now runs in `self.home`, where it had no `cwd` before. It still reads only the exit, and the token is never logged. The security reviewer judged this safe. — the one production behaviour change in the diff.
- SHOWN: `plan.md` is still the unfilled scaffold. A factory build's plan is the builder's choice, so none is owed.

- PERSON: Re-run the full suite under the 2026-12-29 spawn profiler, on the same machine and the same 18 cores, and compare with that run. The fake-`gh` starts should fall from 16,484 to the named set's own calls plus those of real children. Git starts should stay at 147,448, and the `TRAIN_GIT_BOUND`, `READING_GIT_BOUND` and `STEP_GIT_BOUND` counts shouldn't move. The maintainer runs it.
- PERSON: Optionally run `./check.sh --remote` and compare each file's seconds with the review's (`test_pull_request.py` 171.2 s, `test_register_github.py` 98.4 s). It spends runner minutes, and the mirror's budget is nearly spent (see D2). The maintainer runs it.

**For the person at ship**
- Look first at `tests/fake_gh.py`. The `answer()` body is the old script moved into a function. The seam is `in_process_gh`, `stand_in` and `_loader`. Next, look at the `world` fixture and `_gate_gh` in `tests/test_remote_gate.py`, then the `readiness()` line in `scripts/trackers/github.py`.
- No published interface is touched. `tests/remote_gate.py`, a sensitive path, has no diff (R16). No core module changed, and `scripts/trackers/github.py` is sensitive, which is why every reviewer ran.

- IMPACT: none — only tests, a doc sentence and a marker changed. The one tracker line sends the same `gh auth token` call, so nobody holding the previous release has to change anything.

**Undone items:** none. `notes.md` has no unticked lines.

**How to recover:** the prompt names no irreversible paths.
