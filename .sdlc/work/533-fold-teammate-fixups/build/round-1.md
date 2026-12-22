The build is finished: all 17 requirements are implemented, the tests I ran on the final code pass, and the work is uncommitted. I didn't run the full suite, so the gate's run will be the first.

## Slices built

1. **Credit lines:** `_credited()` and `_an_agent()`, both pure functions.
2. **Reading and asking:** `_read_fixups()` and `_sort_fixups()` sort what others pushed into fixups or a refusal. `--check` reads it in a temporary object folder. The question, its key, the preview and `fold` name every commit.
3. **The fold:** `_folded()` runs after the rebase, the record holds `folded` until the push, and the lease names the tip that was approved.
4. **Edges:** covers a fixup arriving before the push, a moved base, a change shipped again, a stop at each step, and the finish after a merge.
5. **Lifecycle, override tables, docs and `checks.md`.**

## Tests and broken runs

Each break was made with an edit, seen to fail on its assertion, then put back.

- **R1:** with the fold skipped, `test_a_yes_folds_the_fixups` went red.
- **R2:** I made the record's old yes cover a fold, and separately made `--check` fetch into the repo. `test_check_names_every_fixup_and_writes_nothing` went red each time.
- **R3:** with the tip left out of the key, `test_nothing_is_folded_without_its_own_yes` went red.
- **R4:** with no second read after a refused push, `test_a_fixup_that_arrives_before_the_push_is_kept` went red.
- **R5:** I turned off the merge check and the "rewritten" check.
  - At first only the merge case of `test_a_diverged_branch_is_refused` went red, because the `.sdlc/work/` rule also refuses the others. I made the test check the reason, and the amended and rebased cases then went red.
  - The reset case stayed green: a reset leaves no new commits, so it is still refused as rewritten.
- **R6:** with the path rule off, all six cases of `test_a_fixup_under_the_work_folder_is_refused` went red.
- **R7:** with the "already credited" set emptied, `test_each_author_is_credited_once` went red.
- **R8:** with nobody counted as an agent, `test_no_credit_names_an_agent` and `test_an_agent_s_fixup_is_folded_uncredited` went red.
- **R9:** with the fold skipped, `test_a_moved_base_and_fixups_take_one_run` went red. With the branch not put back, or the files not named, `test_a_fold_that_conflicts_changes_nothing` went red.
- **R10:** with the question not saying it was shipped again, `test_a_change_shipped_again_and_fixups_take_one_run` went red.
- **R11:** with the fold not recorded, `test_a_fold_resumes_from_any_stop` went red.
- **R12:** with the change always measured again, `test_a_folded_change_is_found_once_it_lands` went red.
- **R13:** with the fixups' deletions left out, `test_the_preview_names_what_a_fixup_deletes` went red.
- **R14:** with a fixup no longer making the change `stale`, the state and reader tests in `tests/test_proposal_lifecycle.py` went red on their `fixup` case.
- **R15, R16:** proved by existing tests, unedited and green. I made no broken run for these; the push guard test plants its own faults.
- **R17:** proved by the `checks.md` section, which passes under `accept`.

As the spec allowed, the second half of `test_a_commit_close_didn_t_push_is_never_overwritten` now uses a rewritten branch.

## Worth knowing in review

- **Way back after a stopped fold:** if someone takes the fixups off the remote after a fold was recorded but not pushed, the command in the refusal puts back the folded tip, not the older push. With the older push, the next close would refuse again. `test_fixups_taken_off_after_a_stopped_fold_have_a_way_on` covers it.
- **Rebase refusals name the files:** R9 needed this, and it applies to every change that lands through a pull request.
- **Signing:** a folded commit isn't signed, as the `Close` commit already isn't. `docs/REFERENCE.md` says so.

`plan.md` now lists the small helpers and that extra test. There is no `notes.md`.

- PERSON: on a scratch GitHub repo with `[git] land = "pr"`, propose a change, push a fixup from a second account and close; check that the question names it, the pull request shows two commits and GitHub shows the co-author, the maintainer
- PERSON: run `sdlc.py run-cases` for the close skill, a paid run, since `pull-request.md` changed, the maintainer

## Evidence

```
$ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q
$ uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py -q
$ uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q
$ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -m portable
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 533
$ ! git grep -n -e "aren't taken up" -e "is refused, listed and never" -e "or the change was shipped again" -- docs skills README.md AGENTS.md scripts
```
