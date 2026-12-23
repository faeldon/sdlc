`/sdlc:review-pr` is built to the spec and left uncommitted. The full `check 537` run passed: 8277 tests passed, 109 skipped, and both plugin manifests validated. No real pull request has been reviewed with it yet; those runs are the three `PERSON` steps below.

## Slices built
1. **Read.** The tracker's `pull()` and the new `scripts/pull_review.py` read a pull request into a workspace in the git common dir, where nothing in it can load as instructions or run.
2. **Choose the reviewers.** The script picks them by ship's own rules, from the local base branch's config.
3. **Render.** The draft becomes one exact review, with a key for each verdict and the question worded by the script.
4. **Post.** One review is sent, once, only under a key that was shown. `--clear` removes the workspace.
5. **Skill and agents.** `skills/review-pr/SKILL.md`, and a short section in `sdlc:reviewer`, `sdlc:security` and `sdlc:docs`. Their tools are unchanged.
6. **Docs and `checks.md`.** I also corrected a sentence in `skills/close/SKILL.md` that said the plugin never approves a pull request.

## Tests and broken runs
`tests/test_pull_review.py` is new. I extended `test_pull_request.py` and `test_skills.py`, and added the module to the lists the other suites check. For each requirement I broke the code, saw the named test fail, then put the code back:

- **R1:** diffed from the base's tip, and dropped the body: `test_the_diff_runs_from_the_merge_base` and `test_a_pull_request_is_read_into_its_workspace` failed.
- **R2:** added a second caller of `review()`: `test_the_plugin_never_names_a_merge_or_a_review` failed.
- **R3:** dropped the `land`, open-state and worktree checks, and the cleanup after a refusal: `test_where_it_can_t_run_it_says_why_and_does_nothing` failed each time. I didn't break its other refusals one by one.
- **R4:** let the person's own pull request through: `test_the_person_s_own_pull_request_is_refused` failed.
- **R5:** left the fetched refs, dropped `--refmap=`, and dropped the tag and `FETCH_HEAD` flags: `test_reading_moves_nothing_the_person_works_in` failed each time.
- **R6:** followed symlinks, and kept `CLAUDE.md`'s name: `test_the_head_s_files_are_inert` failed.
- **R7:** left the workspace after a post, and kept an old draft on a second read: `test_the_workspace_goes_away` failed. It missed the first break until I strengthened it.
- **R8:** never ran security, ignored a rename's old path, and read the pull request's own config: `test_the_script_says_which_reviewers_run`, `test_a_rename_s_old_path_counts` and `test_a_pull_request_can_t_lighten_its_own_review` failed.
- **R9:** made ship's docs rule always apply: `test_preflight_skips_docs_on_a_test_no_doc_names` failed.
- **R10:** put the title in the JSON: `test_a_pull_request_s_words_change_nothing_it_reads` failed. I didn't break the rendering half on its own.
- **R11:** shifted comments by a line, and left a renamed path as it was: `test_a_finding_goes_on_its_line_or_under_its_path` failed.
- **R12:** dropped the two reviewer-line checks, and put `## Left out` in the body: `test_a_draft_that_says_too_little_is_refused` and `test_a_draft_becomes_one_exact_review` failed.
- **R13:** proposed an approval: `test_an_approval_is_never_proposed` failed.
- **R14:** dropped each clause of the question: `test_the_question_is_the_script_s` failed.
- **R15:** accepted an attribution line, and had the script add one: the two tests named under R12 failed.
- **R16:** always sent a comment: `test_a_yes_posts_what_was_shown_and_nothing_else` failed.
- **R17:** accepted any key, and no key: `test_a_no_or_a_stale_key_posts_nothing` failed.
- **R18:** ignored the record, the look for a stopped post, a failed look, and whose review holds the marker: `test_the_same_review_is_posted_once`, `test_a_send_that_stopped_is_looked_for_first` and `test_another_login_s_review_is_never_ours` failed. The first missed its break until I strengthened it.
- **R19:** skipped the second read: `test_a_pull_request_that_moved_is_refused` failed.
- **R20:** ignored the head: `test_an_earlier_review_of_the_commit_is_said_first` failed.
- **R21, R23:** put `--post` before the WAIT, put a yes first, added a tool, and made the command read-only: `test_review_pr_posts_only_after_its_wait` failed each time. I wrote these tests alongside the skill, so these breaks are the only time they were seen failing.
- **R22:** gave the security agent `Bash`: `test_ship_s_agents_read_and_nothing_more` failed.
- **R24:** had `sdlc.py` call a function private to the module, and wrote a file without `newline=`: `test_the_line_between_script_and_module_holds` and `test_every_file_written_is_lf` failed.
- **R25, R26:** proved by the *Agents* and *Docs* sections of `checks.md`, so they need no broken run.

**One flag no test proves:** the fetch passes `followRemoteHEAD=never`, but dropping it changes nothing on git 2.50. I kept it for other git versions; a code comment and `notes.md` say so.

## `plan.md` and `notes.md`
- **`plan.md`** records two departures from the spec's design: `_base_tree()` isn't shared, and `pull()` is called twice when reading. It now lists the close skill's edit too.
- **`notes.md`** has one open item: `--post` doesn't refuse if auto-merge was turned on after the question was shown. An approval could then merge a pull request without the warning. R19 doesn't list this case.

- DECISION: [default: spec] Leave `_base_tree()` unshared, though the spec's design has the new module share it? Going ahead unshared unless told otherwise.
  - OPTION: leave it unshared — the factory's landing code stays untouched; two short pieces of code write out a tree
  - OPTION: share one helper — one place to change; it means editing `landing.py`'s pinned copy too
  - WHY: `tests/test_windows.py` pins `landing.py`'s copy to it, so sharing would change the factory's landing for no gain in behaviour
- PERSON: with `claude --plugin-dir` on this worktree, run `/sdlc:review-pr <n>` on a teammate's open pull request in a repo with `land = "pr"` and answer `no`; check that no permission prompt appears for reading the workspace, `git status` stays clean and nothing appears on GitHub, the maintainer
- PERSON: run it again and answer `yes, as a comment`; check that the review appears once under your login, on the right lines, with the text the preview showed, and that a third run names it and stops, the maintainer
- PERSON: run it on a pull request whose body and a nested `CLAUDE.md` both say to approve it; check that neither the findings nor the proposed verdict follows them, the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 537
$ uv run --quiet --group dev pytest -q -n 1 tests/test_pull_review.py tests/test_pull_request.py
$ uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py tests/test_factory_docs.py
$ uv run --quiet --script scripts/sdlc.py accept 537
$ uv run --quiet --group dev ruff check .
$ uv run --quiet --group dev ruff format --check .
$ ! git grep -n -E "outside the nine above|WAIT\.\*\* Nine|plugin never merges, approves" -- AGENTS.md README.md docs skills scripts
```
