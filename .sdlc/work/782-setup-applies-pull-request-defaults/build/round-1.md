# 782: setup's pull-request defaults, round 1 build

All twelve requirements are built, test first, and the full gate passed. The work is uncommitted on the change's branch.

The full gate was `factory.py check 782`. It exited 0, and the end of its output says `✔ Validation passed`. I only kept the last 40 lines, so the pytest counts were cut off. It also printed a warning: the remote gate mirror's GitHub Actions budget runs out today (2026-12-31), the day before the month resets; raising it by $4 would carry it through.

## Slices
1. **R1. `[git] direct = "none"` is accepted and means nobody.**
   - The config takes it with no warning; any other value still warns and reads as unset.
   - `direct_reading()` returns the floor as `"none"`, not offered, with the reason "names nobody", and reads no role.
2. **R2–R4. Readiness and the nudge.**
   - `direct_unchosen(root)` reads the config file alone, as `land_unchosen()` does.
   - `readiness` gains a `direct` item:
     - `missing` while the defaults are unanswered;
     - otherwise `ok`, naming the floor, or `none: nobody lands directly`;
     - absent on a repo tracked locally or landing here.
   - `setup_nudge()` now also shows after an update while `direct` is unanswered.
3. **R5, R6. What auto-merge would wait on, read-only.**
   - The tracker's `required_checks()` is now `merge_requirements()`, which adds the required review count from rulesets and classic protection.
   - `pr-check` gains the advice line `auto-merge waits on` (`met`, `unmet` or `unknown`); it never changes the exit code.
   - Every call either form of `pr-check` makes is a GET or a GraphQL query.
4. **R7, R8. The offer and the one write on GitHub.**
   - `pr-check --setup` adds `pr_defaults`. It reads the account's role once, and offers turning auto-merge on only when the setting is off and the account is an admin; otherwise it says what to turn on and where.
   - New command `sdlc.py allow-auto-merge`:
     - It refuses off the GitHub tracker, when GitHub can't be read, or below admin, and makes no write.
     - With auto-merge already on, it exits 0 with `changed: false`.
     - Otherwise it sends one `PATCH` through the tracker's new `allow_auto_merge()` and reads the setting back.
     - It exits 1 if GitHub refuses, or if the setting still reads off afterwards.
5. **R9. Only setup can run it.**
   - The command is in neither `READ_ONLY` nor `ALLOW_RULES`; setup holds its one rule.
   - A test greps every other skill, the hook, `closing.py`, `land_*.py`, `updates.py` and the factory's scripts for it.
6. **R10–R12. Skill text and docs.**
   - `drafts.md`: the defaults shown beside the landing question, the yes/no question asked once on an update, and the `direct = "admin"` / `"none"` lines.
   - `SKILL.md`: the new rule and a pointer to *The auto-merge clause* in `drafts.md`.
   - `pull-request.md`: the setting changes at once, while the config edit waits on its pull request.
   - Docs: `REFERENCE.md`, `CONTRIBUTING.md`, `FEATURES.md` (new `allow-auto-merge` entry) and `PROCESS.md`.

**Existing tests I changed to match the new behaviour:**
- The fake `gh` learns the settings `PATCH`, and returns a review count when asked for one.
- The ready-repo `pr-check` test now sets a required check and expects two more GETs.
- The advice test expects one more `unmet` line.
- The 603 nudge test no longer lists `github`/`pr` among the cases with no nudge; that case now nudges until `direct` is written.

## Proof each test can fail
I broke the code for each, saw the test fail on its assertion, restored it with Edit and reran it green:
- **R1:** `direct_reading()` returned None for `"none"` → `test_a_direct_that_names_nobody_reads_no_role_and_offers_nothing` failed. Dropping `"none"` from the accepted values → the config test's `"none"` case failed.
- **R2:** ignoring the `direct` key in `direct_unchosen()` → the truth-table rows for `admin` and `none` failed.
- **R3:** the readiness item marked `ok` instead of `missing` → `test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests` failed.
- **R4:** removing `direct_unchosen()` from `setup_nudge()` → `test_an_unchosen_direct_keeps_the_nudge_until_one_is_written` failed.
- **R5:** ignoring reviews → both review-`met` rows failed. Never answering `unmet` → both `unmet` rows failed.
- **R6:** adding `-X PATCH` to one of `merge_requirements()`'s reads → `test_pr_check_makes_no_call_that_writes` failed in both forms.
- **R7:** offering the clause to a maintainer → the MAINTAIN row of `test_pr_check_for_setup_says_what_a_pr_answer_brings` failed.
- **R8:** skipping the admin check → `refuses[maintain]` failed. Faking the read-back as on → `turns_the_setting_on` and `refuses[ignored]` failed.
- **R9:** naming the command in `closing.py` → `test_only_setup_turns_auto_merge_on` failed.
- **R10–R12** are covered by `checks.md` checks: three sections, all passing.

## Left alone and notes
- `plan.md` is still the unfilled scaffold; I wrote no plan.
- Nothing added to `notes.md`.

- DECISION: [default] Keep the auto-merge clause's Step 4–6 detail (the clause added to the question, its preview, the run after the commit, the report) in `drafts.md`'s new *The auto-merge clause* section. `SKILL.md` keeps the rule, `allow-auto-merge` and "who may land directly". Going ahead unless told otherwise.
  - OPTION: side-file section — keeps setup's `SKILL.md` at its 150-line budget (it was at 149), and `drafts.md` is read on every run that drafts; but the spec places this text in `SKILL.md`
  - OPTION: raise the budget to about 160 and put the text in `SKILL.md` — follows R11's placement word for word; a rerun on a repo already set up reads more
  - WHY: `test_setup_s_skill_stays_under_its_budget`, and the defaults only arise on runs that read `drafts.md`
- DECISION: [default] `allow-auto-merge` exits 1, with `on` as GitHub reports it, when the `PATCH` succeeds but the read-back still says off or unknown. Going ahead unless told otherwise.
  - OPTION: exit 1 — setup's report says the setting isn't on and where to turn it on
  - OPTION: exit 0 with `on: false` — a write GitHub accepted counts as done
  - WHY: R8 says `on` is what the re-read says; a setting that didn't take shouldn't read as success
- FINDING: plain `pr-check` now always makes two more GETs (the branch's rules, and the branch itself, plus classic protection's checks and reviews when the branch is protected). `land-check` and `train --begin` run it before each landing. R5 asks for the line on every `pr-check`; the extra cost is a few seconds at most.
- PERSON: run `/sdlc:setup` on a scratch GitHub repo you own as admin, with *Allow auto-merge* off and no ruleset: the question shows the clause, the setting is on after the yes, and the report says auto-merge has nothing to wait on. Then rerun with a ruleset requiring one review and see `auto-merge waits on` read `met` (the maintainer).
- PERSON: on a repo already on `land = "pr"` with `direct` unset, after a version bump: the nudge shows, the yes/no question is asked once, a no writes `direct = "none"`, and the next run asks nothing (the maintainer).
- PERSON: `sdlc.py run-cases` for the `setup` case, a paid run (the maintainer).

No `- SKIP REVIEW:` line: the diff touches `scripts/trackers/` and `scripts/land_change.py`, both sensitive paths, so the whole panel runs.

## Evidence
- Slice tests, each run without xdist (`SDLC_CPUS=1`):
  - `uv run --group dev pytest -q tests/test_config_resolution.py tests/test_land_direct_train.py tests/test_direct_landing.py -n 4`: 138 passed. This one ran with `-n 4`, above my one-core share; every later run used one worker.
  - `tests/test_readiness.py tests/test_setup_lifecycle.py`: 148 passed.
  - `tests/test_pull_request.py tests/test_land_direct_train.py tests/test_direct_landing.py tests/test_land_pr.py`: 710 passed, 1 skipped.
  - `tests/test_skills.py tests/test_evals.py tests/test_output_checks.py tests/test_feature_map.py`: 911 passed and 1 failed. The failure was the feature-map test, before the entry was written.
  - `tests/test_feature_map.py tests/test_skills.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py`: 1167 passed and 1 failed (R9's test, on a docstring mention I then removed). The rerun of the two affected tests: 8 passed.
- `uv run --quiet --script scripts/sdlc.py accept 782`: `passed: true` for all three checks, with no warnings once the phrase greps were rewritten.
- `ruff check scripts tests`: clean. `ruff format` fixed two files; the check then passed.
- `sdlc.py readiness` in this repo: `complete: true`, with `direct` `ok` ("admin: an account of admin or above may land directly").
- `sdlc.py pr-check --setup` in this repo: exit 0, `auto-merge waits on` `met`, `pr_defaults` with `offer: null`, since auto-merge is already allowed and the role is admin.
- The docs search covered `required_checks()`, the advice line names, `land_unchosen`, `viewerPermission`, `pr-check --setup`, `setup-commit` and `auto-merge` / `land it directly` across `README.md`, `docs/`, `AGENTS.md` and `plugins/factory/README.md`. It led to the `PROCESS.md` setup row and the `CONTRIBUTING.md` tracker list; `README.md` and the factory README restate none of these lists.
- `factory.py check 782`: exit 0, ending `✔ Validation passed`, with the remote gate's budget warning.
- `HEAD` is still `6b13a098` (`Close 777-three-repeated-pieces-said-once`).
