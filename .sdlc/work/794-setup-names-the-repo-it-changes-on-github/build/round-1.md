Built it, test first. Nothing is committed and the full gate passed: `factory.py check 794` was green on the final code, and a rerun found that code already passed and ran nothing.

Setup's question, the yes options' preview, Step 5's command and Step 6's report now all name the repo as `owner/name`. `allow-auto-merge` writes only to the repo it is given, and refuses when `gh` would read another.

## Slices built

1. **The tracker gives the repo's name (R1, R6).** `scripts/trackers/github.py`: the settings query that `proposal(None)` already sends also asks for `nameWithOwner`, so there is no extra call. The result gains `repo`, which is None on both failure paths. `allow_auto_merge(repo, timeout)` now sends its PATCH to `repos/<repo>` instead of `repos/{owner}/{repo}`.
   - `tests/fake_gh.py` gives a neutral `acme/reopen-drafts`, and only when the query asks for it. That way, taking the field out of the query fails the test too.
   - The fake also answers a PATCH to any named `repos/…` path.
2. **The offer names the repo (R2, R3).** `_pr_defaults()` in `scripts/land_change.py`: `auto_merge` is now `{allowed, role, repo, offer, preview, do}`.
   - `offer` and the new `AUTO_MERGE_PREVIEW` text are filled in with the name, and are null together.
   - When the name can't be read, there is no offer and no preview, and `do` names `AUTO_MERGE_WHERE` and says the name couldn't be read.
3. **`allow-auto-merge --repo` is required (R4–R6).** `cmd_allow_auto_merge(root, repo)` in `scripts/sdlc.py`, in the spec's order:
   1. the tracker check;
   2. the shape check against the new `GITHUB_REPO_RE`, before any call to GitHub;
   3. the settings read;
   4. the name match, ignoring case and placed before the already-on check, so a mismatch is never reported as `changed: false`;
   5. the role check, the write to the named repo, and the read-back.
4. **Prose (R7–R9, R11).**
   - `skills/setup/drafts.md`: Step 2's line becomes `turned on in <repo> with your yes`. Step 4 puts `auto_merge.preview` into the preview word for word. Step 5 runs `allow-auto-merge --repo <repo>` and gains the sentence about running with no commit. Step 6 names `<repo>` and covers the no-commit case.
   - Docs: `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (adds `repo` to `proposal(None)`'s shape and changes the method's signature) and `docs/FEATURES.md`.
   - `skills/setup/SKILL.md` was not touched (R10).

## Tests added, and each requirement's broken run

Each break was made with Edit, run by name, seen failing on its assertion, then put back and seen green.

- **R1:** I set `named = None` in `_allows()`, and `test_proposal_of_none_says_what_the_repo_allows` failed with `{'repo': None} != {'repo': 'acme/reopen-drafts'}`. Taking `nameWithOwner` out of `ALLOWS_QUERY` failed it the same way. The test also asserts there is only one `gh` call, and `repo` None on both failure paths.
- **R2:** I set `AUTO_MERGE_OFFER` back to "the repo's", and `test_pr_check_for_setup_says_what_a_pr_answer_brings[False-ADMIN-True]` failed on the offer string. Removing `{repo}` from `AUTO_MERGE_PREVIEW` failed the same test on `'acme/reopen-drafts' in preview`.
- **R3:** I dropped `and repo` from the offer's condition, and the new `test_no_clause_is_offered_without_the_repo_s_name` failed: the offer read "in None's settings".
- **R4:** I disabled the shape check (`if False and …`), and the new `test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[*]` failed on `'owner/name' in why`. The cases are `a/b/c`, `../x`, `x`, empty, `x/..` and `x/y z`, each asserting no call to GitHub. The new `test_allow_auto_merge_needs_the_repo_named` covers argparse refusing a missing `--repo`.
- **R5:** I disabled the name match, and the new `test_allow_auto_merge_refuses_another_repo_than_the_one_named[False]` and `[True]` failed with `0 == 1`. The test also checks that the match ignores case.
- **R6:** I put the PATCH path back to `repos/{owner}/{repo}`, and `test_allow_auto_merge_turns_the_setting_on_with_one_call` failed on the exact PATCH. Every case of `test_allow_auto_merge_refuses` now runs with `--repo`.
- **R7, R8, R9, R11:** proved by `checks.md` sections, so no broken run: *The clause uses the script's words*, *Auto-merge without a commit*, *Step 6 names the repo* and *The docs name the repo*. Each greps the whole file with whitespace as a class, and absences are counted with `grep -cz… | grep -qx 0`.
- **R10:** no new test. `SKILL.md` is untouched, and `test_setup_s_skill_stays_under_its_budget` and `test_only_setup_turns_auto_merge_on` pass unchanged in `tests/test_skills.py`.

`plan.md` is still the unfilled scaffold; I worked from the spec. `notes.md` has nothing left in it.

- PERSON: In a real clone with GitHub access, run `sdlc.py pr-check --setup` and see that `pr_defaults.auto_merge.repo` is the repo you expect, with `offer` and `preview` naming it when the setting is off and you are an admin. Optionally, run `/sdlc:setup` through a `pr` answer in a scratch repo you own that has two GitHub remotes. That changes a real GitHub setting. The maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or first_setup_is_offered or proposal_of_none or without_the_repo"`: 24 failed and 1 passed before the code, then 24 passed after it.
- Each break above was run by test id or a narrow `-k`, and each failed on its assertion; the reruns after restoring were green. The last of them was the run above: 24 passed.
- `uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_fake_gh.py tests/test_pull_request.py tests/test_windows.py`: 2083 passed, 1 skipped.
- `uv run --group dev ruff check scripts tests`: clean after splitting one long `arg(...)` line. `ruff format --check scripts tests`: 263 files already formatted.
- `uv run --quiet --script scripts/sdlc.py accept 794`: all four checks passed. A first run warned about two line-by-line phrase greps; I rewrote them with `-z`, and the rerun gave no warnings.
- First `factory.py check 794`: red on the remote gate's `test_no_test_takes_a_fixture_it_never_uses`, because a new test took an unused `tmp_path`. I removed it; that test and the new one then gave 2 passed.
- Second `factory.py check 794`: green, ending "✔ Validation passed". A third run said "this code already passed an earlier check … nothing ran". The run also warned that the gate mirror's Actions budget runs out around today, 2026-12-31, before the month resets on 2027-01-01.
- `git grep` for `role, offer`, `offer, do`, `allow_auto_merge(timeout`, `signed_in, why` and `allow-auto-merge` across `README.md`, `docs`, `plugins`, `skills` and `scripts`: every place that restates the shape or signature is updated. `docs/PROCESS.md` only lists the command and needs no change, and `evals/` doesn't mention the clause.
- `git status --short`: only working-tree edits, and `HEAD` is still `82fb5255`.
