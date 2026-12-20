DECISION: ESCALATE

**Why:** Every requirement (R1–R20) is built and tested by the reviewers' account. The round gate is green, and every rewritten test has a mutation recorded in `notes.md`. One finding, D3, is still open in `decisions.md`. It is a real bug in `factory.py`, outside this change's scope, and I won't let it land unseen.

**Open items**
- test reviewer: `seed_preview()` omits `sensitive`, so a seed's preview and its question disagree (D3). It is carried to `notes.md`.
- code reviewer, nit: `statusLine()`'s comment in `board.html`. No action.
- test reviewer, nit: R15's register guard misses `Path.read_bytes` and `os.open`. No action.

**Decisions to confirm**
- SETTLED: D1: R16 requires the new list to equal `analyze()["open"]`, and only the same `frontmatter.load` parse as `load_change()` holds for every folder. The unparsable-YAML case in the equality test pins it, and the code and test reviewers both accepted it in round 1.
- SETTLED: D2: The board half of the test became a sibling `needs_node` test, so the `status` and factory halves still run without node. It is a test-structure choice, and the test reviewer accepted it in round 1.
- SETTLED: D4: It is the code reviewer's agreement with D1, answered by the same R16 equality requirement and the pinned unparsable-YAML test case.

**Other reasons to escalate**
- ESCALATED: look: `plugins/factory/scripts/factory.py: seed_preview()` — it calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names, and no test catches it. It is outside this change's scope and already sits in `notes.md`. The person decides whether to accept it as built, file it, or send it back.
  - RISK: low: a seed's preview and its question disagree on whether a docs-only round runs. It misleads the reader, and nothing breaks.

**What the person should see at the landing**
- SHOWN: Tests went from 7527 to 7536, and the gate time from 539s to 453s. Both are builder-reported readings on a shared machine, not figures this change moved.
- SHOWN: the Release rule in AGENTS.md ("never reads the register") is now true in the code, because `unreleased()` takes open changes from the change folders alone. 429 R12 is narrowed to "never held across retro-commit's writes", which the spec's Contracts touched approves.
- SHOWN: Eight test files were rewritten and two kept as they were (`tests/test_indicators.py` and `tests/test_config_resolution.py`). The `## Drifted tests` section of `notes.md` gives the reasons.
- SHOWN: R21 and nit 2026-12-20-32 were dropped at the person's revise (R1 in the ledger); 501 takes it.

**A check only the person runs**
- PERSON: Read the new CONTRIBUTING.md section "A test that can fail". The reviewer didn't confirm the check's six lead sentences sit there. The person reads it at ship.

**For the person at ship**
- Look first at `scripts/sdlc.py`'s `_open_change_names()` and `unreleased()`, then `tests/test_nits.py`'s R15 and R16 tests, then the new `check.sh` tests.
- Published contracts: AGENTS.md's "release never reads the register" rule is kept and unedited. The retro-commit memo rule (429 R12) is narrowed, as the person approved in the spec's *Contracts touched*.

- IMPACT: none — only tests, a CONTRIBUTING section and an internal helper changed. Nothing anyone holding the previous release receives has changed.

- UNDONE: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names (210's question and preview agree). A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it. → seed: A seed's preview names the docs-only round its question names
- UNDONE: `tests/train_driver.py`: `drive_train`'s `reask=` parameter is never passed, and its default reask branch, reachable only with no `mend`, writes a reply without `_recorded()`. → nit: tests/train_driver.py: drive_train's reask branch is never exercised and writes unrecorded {tests S low}
- UNDONE: `tests/test_train.py`'s `TRAIN_STEPS <= DRIVER_STEPS` compares two lists kept by hand: a step added to both with no branch in the driver passes. → nit: tests/test_train.py, tests/train_driver.py: pin the driver's steps to branches, not a hand list {tests S low}
- UNDONE: `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`). → seed: Test that the docs reviewer's session prompt gets docs_prompt's text
- UNDONE: `tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form` checks only the seed branch of `cli_start`. → nit: tests/test_factory_seed.py: test_start_routes_a_seed_to_its_form checks only the seed branch {tests S low}
- UNDONE: `tests/test_factory_depth.py`: the "unlisted" half of `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` asserts a question that can't name a docs round with no sensitive list. → nit: tests/test_factory_depth.py: the unlisted half of the docs-round omission test can't fail {tests S low}
- UNDONE: `tests/test_indicators.py`: `repeat_runs`, `rework_chains`, `bullet_leads` and `prompt_keys` have no unit test of their own. → nit: tests/test_indicators.py: unit tests for repeat_runs, rework_chains, bullet_leads, prompt_keys {tests M low}
- UNDONE: The ~38 board page-text tests the audit named as a softer pattern, left out by the intent. → seed: Rewrite the board's page-text tests that pass when the behaviour breaks
