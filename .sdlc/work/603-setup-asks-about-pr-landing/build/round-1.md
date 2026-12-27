# Build report: 603, round 1

All 12 requirements are built and the full gate passed (`factory.py check 603`: ruff, the format check, pytest and `claude plugin validate --strict`). The work is uncommitted on HEAD `9ae08689`.

## Slices built

1. **R1, R2: unset `git.land` on GitHub is a question.**
   - New `land_unchosen(root)` in `sdlc.py`. It reads the config file only: no git, no network.
   - `readiness` lists a `land` item on the GitHub tracker only. With no `land` key it is `missing` ("not chosen: …"); once either value is written it is `ok` and names the value.
   - `setup_nudge()` now returns its line on `land_unchosen(root) or drift_pending(...)`. That check comes after the existing record-age check, so a current record still costs one file read.
   - The docstrings of `cmd_readiness`, `drift_pending` and `setup_nudge` say the shared rule now has two parts.
2. **R3: the GitHub tracker reads three facts.**
   - New `land_facts(base, since, timeout)`, with helpers `_requires_pr()` and `_authors()`, plus `LAND_PAGE = 100`.
   - `requires_pr` uses three values: a ruleset's `pull_request` rule, or classic protection's required reviews; GitHub's "not enabled" counts as false; anything unreadable is null.
   - A 404 "Branch not found" or a 409 empty repo gives 0 authors, unprotected, no pull request needed.
   - Every call is `gh repo view` or a `gh api` GET. The fake `gh` in `conftest.py` now answers the five reads.
3. **R4–R6: `pr-check --setup` and the base line.**
   - `closing.land_advice()` applies `requires_pr or (organisation and a team)` with three values. A capped count is a lower bound.
   - `cmd_pr_check(root, setup=False)` with the CLI flag `--setup`. With no config file, it judges the checks against what a first setup would write and lists those keys in `assumed`.
   - `_base_line()`: when the remote has no base branch yet, it now says to push it first.
4. **R7–R11: setup's prose.**
   - Setup gets one new rule, `pr-check --setup *`.
   - `drafts.md` Step 2 asks the landing question with its evidence, and says what happens when `pr` is refused. Step 3 writes `[git] land`, plus `[register] backend = "issues"` for a first setup that answers `pr`.
   - `SKILL.md`: the bare `pr-check` offer is gone from Steps 0 and 6. The file is at 149 lines (budget 150). Its description now names the question.
5. **R12: docs.** REFERENCE.md (*To switch*, its last list item, *After an update*, the `land` line of the config sample), CONTRIBUTING.md (`land_facts`), README.md, AGENTS.md (the *Setup* line), and PROCESS.md (setup's list of commands now includes `pr-check --setup`).

**Spec departures to review:**
- `pr-check --setup` also outputs `recommend_why`, beyond R5's three keys. The spec's Design has `land_advice()` return a reason, and setup needs it to say "no recommendation: <why>".
- `tests/test_modules.py` failed because `cmd_pr_check` names `register_path`. I added it to that test's list of allowed uses (`NAMES_THE_REGISTER`), with the reason "asks only whether a first setup finds the file there … never opens it". The reviewers should judge whether that is acceptable.

## Tests added
- **`tests/test_readiness.py`:** `test_an_unset_land_on_github_is_a_question_for_setup`, `test_a_written_land_is_answered_either_way[local|pr]`, `test_a_local_tracker_gets_no_land_item`.
- **`tests/test_setup_lifecycle.py`:** `test_an_unchosen_land_keeps_the_nudge_until_setup_records`.
- **`tests/test_pull_request.py`:**
  - R3: `test_land_facts_reads_each_fact` (5 cases), `test_land_facts_says_a_full_page_is_capped`, `test_land_facts_on_a_new_repo_is_none_and_unprotected` (2), `test_land_facts_is_unknown_where_github_can_t_say`, `test_land_facts_only_reads` (4).
  - R4: `test_land_advice_truth_table` (all 27 true/false/unknown mixes), `test_a_capped_count_only_makes_it_true` (5).
  - R5, R6: `test_pr_check_for_setup_reads_the_facts_and_recommends`, `test_pr_check_for_a_first_setup_judges_the_config_it_would_write` (2), `test_pr_check_s_base_branch_the_remote_lacks`.
- **`tests/test_skills.py`:** `test_setup_never_allows_pr_check` is renamed `test_setup_alone_runs_pr_check_for_its_question`.
- **`checks.md`:** five sections for R8–R12. All pass through `sdlc.py accept 603`, with no warnings.

## Proving each test can fail
For each requirement I broke the code, saw the test fail on its assertion, and put the code back.
- **R1:** with `if land_unchosen(root)` changed to `if False`, `test_an_unset_land_on_github_is_a_question_for_setup` failed with `'ok' == 'missing'`. With the GitHub check changed to `if True`, `test_a_local_tracker_gets_no_land_item` failed because `'land'` appeared in the items.
- **R2:** with `land_unchosen(root) or` removed from `setup_nudge()`, `test_an_unchosen_land_keeps_the_nudge_until_setup_records` failed with `None == 'set up with 1.1.0…'`.
- **R3:** four separate breaks, each caught by an assertion:
  - classic reviews returning `False` failed `test_land_facts_reads_each_fact` (`requires_pr` differed);
  - removing the `[bot]` filter failed it (`{'authors': 4} != {'authors': 3}`);
  - turning the "not enabled" branch into `if True` failed it (`None != False`);
  - turning the 404 branch into `if False` failed `test_land_facts_on_a_new_repo_is_none_and_unprotected` (`None != False`).
- **R4:** with `if recommend is False` changed to `if not recommend`, the truth table failed 11 rows (`'local' == None`). With the capped case made `False`, `test_a_capped_count_only_makes_it_true` failed 2 rows.
- **R5:**
  - with the register check changed to `if False`, `test_pr_check_for_a_first_setup_judges_the_config_it_would_write[False]` failed on `assumed`;
  - with the window at 30 days, `test_pr_check_for_setup_reads_the_facts_and_recommends` failed on the `since=` assertion.
  - My first break for this test (skipping the setup report) failed on a KeyError, so I don't count it.
- **R6:** written before the code; `test_pr_check_s_base_branch_the_remote_lacks` failed on today's "behind … `git pull --ff-only`" message.
- **R7:** with the rule removed from `SKILL.md`, `test_setup_alone_runs_pr_check_for_its_question` and `test_every_command_a_skill_runs_has_a_rule[sdlc:setup]` both failed.
- **R8–R12:** proved by `checks.md` sections, so no broken run is needed.

## Named runs
- `tests/test_readiness.py` + `tests/test_setup_lifecycle.py`: 121 passed.
- `tests/test_pull_request.py`: 533 passed, 1 skipped. This includes the existing `pr-check` tests, so `ASKED` and the calls without `--setup` are unchanged.
- `tests/test_skills.py` + `tests/test_output_checks.py`: 726 passed.
- `tests/test_feature_map.py`: 15 passed.
- `test_only_the_backend_opens_the_register_s_file`: passed after its allowlist entry.
- The first full `check` failed on that one register test. The second passed, with nothing edited after it.

## plan.md, notes.md
- `plan.md` is still the unfilled scaffold. I didn't use a plan.
- `notes.md` has one unticked line: read more than one page of commits, up to the window or `LAND_TEAM` people (see the finding below).

- FINDING: Read live on this repo, `pr-check --setup` got every fact with no `why` (`requires_pr` false, `protected` false, `organisation` true), so the field names and error messages the fake copies match GitHub. But one author filled the single 100-commit page well inside the 90 days, so `capped` held and it recommended nothing. Under R3/R4 as written, a busy repo with one author never gets a recommendation; a follow-up could read until the window ends or two people are seen.
- PERSON: run `uv run --quiet --script scripts/sdlc.py pr-check --setup` from the main checkout and check its `facts`, `recommend` and `assumed: {}` for this repo with your own `gh` login (spec Verification); the maintainer.
- UNTESTABLE: none

No new decisions. The policy edits the spec flagged (the AGENTS.md nudge exception, and setup now allowed to run `pr-check`, reversing 532 R16) came with the approved spec. I wrote no `SKIP REVIEW` lines: the diff touches `scripts/closing.py` and `scripts/trackers/`, so the whole panel runs.

## Evidence

```
$ uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py
$ uv run --group dev pytest -q -n 1 tests/test_pull_request.py
$ uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_output_checks.py
$ uv run --group dev pytest -q tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_modules.py -k "register_s_file"
$ uv run --quiet --script scripts/sdlc.py accept 603
$ uv run --group dev ruff format scripts tests
$ uv run --group dev ruff check scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 603
```

Lists the docs restate: I checked them with `git grep -n "pr-check"` and `git grep -n -i "attribution"` across README.md, docs/, guide/ and the skills. That led to the PROCESS.md command list, the `land` line in the REFERENCE.md config sample, and the setup description.
