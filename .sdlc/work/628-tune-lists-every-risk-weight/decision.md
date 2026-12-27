DECISION: READY

**Why:** All four outcomes in the intent are built. `autopilot.risk_defaults()` is now the one source of the risk keys and their defaults, and both `autopilot_config()` and `tuning._settings()` read it. The behaviour check ran `tune` and got 28 `autopilot.risk_weights.*` keys, each listed once and each with `guards_review: true`. Retired keys stay unlisted. The round gate passed, `tests/test_factory_tune.py` passed in the test and behaviour reviews, and all five reviewers gave PASS with only low nits.

**Open items**
- None. The four nits (F1–F4 in `findings.md`) are already marked `minor`: two test-redundancy nits, one test hard-coding `RISK_OTHER` for `deploy`, and one README comment wording.

**Decisions to confirm**
- D1 is a `finding` line about the gate mirror's Actions budget. It asks nothing of the build, so it is not a decision to confirm. The landing shows it, and the person's yes records it as seen.

- SHOWN: D1 — the remote gate mirror's Actions budget runs out today (2026-12-27), so later round gates run on this machine until it is raised or the month resets on 2027-01-01.
- SHOWN: security review's low note, outside this diff — `_weights()` in `autopilot.py` accepts any int or float, including `0`, negatives, `nan` and `inf`. Only the base branch's `factory.toml` can set it, and `tune` marks every risk key `guards_review`. Rejecting non-positive or non-finite weights would be cheap hardening later.

**For the person at ship**
- Look first at `autopilot.risk_defaults()` in `plugins/factory/scripts/autopilot.py` and at the autopilot branch of `tuning._settings()`, then at `test_tune_lists_every_risk_weight_autopilot_reads`.
- The change touches no published interface. It only widens the list `tune` prints. Tune's WAIT and what its yes writes are unchanged.

- IMPACT: patch — `tune`'s report shows more rows (every risk weight autopilot already read). No setting, command or default changed.

`notes.md` has no unticked `- [ ]` items, so there is no `- UNDONE:` line to give. The Grep found `- [ ]` only in `decisions.md`, where D1 is the finding above.
