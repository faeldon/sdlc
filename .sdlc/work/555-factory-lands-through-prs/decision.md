DECISION: READY

**Why:** All seven round-1 reviewers returned PASS with no open CHANGE. The gate passed on its second attempt, and every requirement R1–R21 has a named test or `checks.md` check. The Verification walkthrough in a scratch GitHub repo (auto-merge on, then off) is a person's step. It checks live GitHub behaviour, which the offline fake `gh` can't show. It doesn't stand in for a test the repo could run, because `tests/test_land_pr.py` already covers each requirement offline. Only the two defaults and the security nits (F3, F4) are carried forward.

**Open items:** none. These are nits, not unresolved CHANGEs:
- code: a `main_of(root)` helper (F1).
- code: `tests/test_land_pr.py` has no test that fails when the `proposing` or R17 guards are broken (F2, the same point as D2/D3).
- test: `tests/test_autopilot.py` doesn't test a named unmet prerequisite.
- security: `closed_on_base()` trusts a commit subject alone (F3).
- security: a resumed `stale` proposal falls through to `close --approved` (F4).
- docs: two small doc nits, `docs/CONTRIBUTING.md:460` and `docs/FEATURES.md:59`.

**Decisions to confirm:**
- SETTLED: D1: R10 names `RUN_STEPS["wait"]` outright, and R4's "unchanged" has to give way for that one pin. `test_a_person_step_is_never_an_acceptance_check` still rejects every other person's step, and the test reviewer confirmed the widened set in `tests/test_land.py` is a legitimate edit.
- SETTLED: D4: it is the code reviewer's restatement of D1, and the same reason settles it. R10 requires `wait` in `RUN_STEPS`, and the pin's purpose still holds.

D2 and D3 are `finding` lines, the same note filed twice. They ask nothing of the build, so I give them no line.

**What the person should see at the landing:**
- SHOWN: D2/D3 (the same finding, filed twice) — the `proposing` mark and R17's `land` check are only backups. Breaking either alone leaves its test green, so those tests don't prove the guards carry anything (F2).
- SHOWN: security F4 — a resumed proposal that reads `stale` goes on to `close --approved` without asking why it is stale. This is recorded as a robustness nit, not fixed.
- SHOWN: security F3 — `closed_on_base()` trusts a `Close` commit's subject alone.
- SHOWN: `tests/test_land.py` changed beyond R1's removed assertion. Its step set now includes `wait`.

**A check only the person runs:**
- PERSON: Run the spec's Verification walkthrough in a scratch GitHub repo. Set `land = "pr"` with `sdlc.py pr-check` all `met`, build two small factory changes and run `/sdlc-factory:land`. The healthy result is one question, then the first pull request opens alone and the second opens only after the first merges. Do it once with auto-merge on and once with it off. With it off, the loop should stop at `wait` naming the pull request, and a second `/sdlc-factory:land` after a merge by hand should finish it. After both merge, `git log --first-parent` on the base should show each change's commits and its `Close`.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`: `_pr_propose`, `_pr_waiting`, `_close_guards` and `closed_on_base()`.
- Then look at `train.py` (the `wait` loop, `_train_stop` and `_train_eject`) and `autopilot.py`'s `land_batch()`.
- The change touches `MEMBER_LIFECYCLE` in `run_records.py`, which gains `proposed`.
- It touches no published interface the person hasn't approved. It uses only close's and `pr-check`'s existing commands.

- IMPACT: minor — someone holding the previous release can now land a factory batch through pull requests with `land = "pr"`. The factory used to refuse that mode.

**Undone items:** `notes.md` doesn't exist, so there are no unticked items to dispose of.
