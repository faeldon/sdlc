DECISION: ESCALATE

**Why:** The split is built and the gate is green. All five reviewers passed round 1, and none of them left a Critical or High finding open. D2 is escalated only because no builder report after the one that raised it says `- BUILT:` for it. The builder's report mentions the ledger wording only as its own D1 default, and the person's answer has to be built by a patch round before landing. The impact-map rebuild is a maintainer step that doesn't stand in for a test the repo could run, and the change checks the move with a proof script and `checks.md` instead.

**Open items**
- None. Every round-1 verdict is PASS, and the nine findings in `findings.md` are all dispositioned minor.

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome and the -70 Approach bullet both say to use "the ledger's own words" for who raised a replaced default, and the build shows `replaces D2, raised by code round 2; D1, raised by security round 1`. The README paragraph and `test_an_assumed_default_names_each_line_it_replaced` back it. It is a wording choice, not scope, policy or cost.
- ESCALATED: D2: It is unfollowed, since no builder report after the code review's round-1 raise says `- BUILT:` for it, so the person's answer must be built by a patch round before landing. The reviewer's agreement matches the intent and the build as it stands. Only the person can confirm whether to keep the ledger's words or have them reworded per role.

**Every other reason you escalate for**
- None beyond D2.

**What the person should see at the landing**
- SHOWN: `tests/test_land_checks.py` is at 2,584 of the 2,600-line limit — the next section added to it needs a file of its own.
- SHOWN: In an agent session, `test_train_lifecycle.py`'s 11 train tests and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` are refused. They fail the same way on the base commit and pass outside an agent session.
- SHOWN: The builder added a seventh train file, `test_train_resolve.py`. It moved the landing's kept-changes section to `test_land.py` and added 9 guard-test copies, so collected tests go from 1,048 to 1,058.

**A check only the person runs**
- PERSON: Rebuild the impact map once this lands with `uv run --group dev --with coverage python tests/impact_map.py build`, since it knows tests by file — the maintainer.

**For the person at ship**
- Start with `tests/round_gate.py` (`TRIGGERS`, `UNTRIGGERED`) and `tests/in_process.py` (`REAL_PROCESS_TESTS`), where the lists were rewritten for the new files. Then read `landing.py`'s `_assumed_shown()` and `land_parts()` for the -70 nit, and `tests/test_skills.py`'s `GIT_PUSH` for -71.
- No published interface is touched. The intent says Contracts: none.

- IMPACT: none — only tests, a test guard and the landing question's text for a replaced default change, and nothing a holder of the previous release receives.

**Each undone item's disposition**
- UNDONE: The two families' `_git` is the same code, but `tests/factory_helpers.py` already has a `_git` that passes `text=True` where theirs pass `encoding="utf-8"`. Saying it once means changing factory_helpers' to `encoding="utf-8"` (the Windows rule), which changes every factory test file that imports it, so it is left as two copies here. → seed: Say the factory tests' `_git` once in `factory_helpers.py`, with `encoding="utf-8"`
- UNDONE: Run inside an agent's session (`SDLC_FACTORY_AGENT_SESSION` set), all of `tests/test_train_lifecycle.py`'s train tests and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` fail, refused as "never in an agent's session". That was already so at `75dc1e74` (the old `test_train.py` fails the same way). The lifecycle file takes no `as_the_person` mark; why the put-back test fails under the mark wasn't looked into. A gate run outside an agent session doesn't see either. → seed: Make the train lifecycle tests and the put-back test run inside an agent's session
- UNDONE: `test_land_checks.py` is close to the 2,600 limit (2,584 lines). The next section added to it should go in a file of its own. → dropped: a guard for a future edit, already enforced by the `checks.md` size check and shown at the landing
