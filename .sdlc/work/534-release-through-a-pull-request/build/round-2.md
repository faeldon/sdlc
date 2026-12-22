All four kept changes and all five nits are done, and the work is still uncommitted. The named tests pass (1,204 passed, 1 skipped), and so do lint, formatting and the acceptance check. I didn't run the whole gate this round.

## Kept changes

- **C1 (R9, `--unit`):** added `test_another_unit_is_asked_again`. It proposes `writer`, then checks that `--unit reader` asks again, is refused without the new key with nothing pushed, and retitles the same pull request once the key is given. Making the code ignore a given `--unit` turned it red.
- **C2 (only tag what the base holds):** added `test_no_tag_names_a_commit_the_base_doesn_t_hold`, with three cases:
  - the merged commit was fetched here, then the remote's `main` was put back;
  - `main` was put back before any fetch;
  - the commit is on `main` only as a merge's second parent.

  Each is refused with no tag, the local base unmoved and the record kept. With both guards switched off, all three cases went red.
- **C3 (`AGENTS.md`):** edited as worded. `closing.py`'s docstring stated the same rule, so I brought it into line.
- **C4 (`docs/REFERENCE.md`):** added the exception. `skills/publish/SKILL.md` made the same unqualified claim, so I fixed that too.

## Nits

The first four had a test that failed before the fix.

- **Refused run labelled `(--check)`:** a real run that is refused now lists no steps, as a local release does.
- **`■ Release due`:** `status` leaves out the units a waiting release carries, and still names the others. `test_a_release_in_flight_is_not_said_due_too` covers it with and without units.
- **Base branch in the key:** changing `git.base` while a release waits now asks again. `test_another_base_branch_is_asked_again` covers it.
- **Files only on the disk:** two refusals now protect them, and the file stays as it was.
  - An uncommitted changelog or version file is refused up front, in `--check` too.
  - A file that was untracked before the release and that `after_bump` stages stops the run before anything is committed or pushed.
  - This applies only through a pull request; a local release is unchanged.
- **The finish's file check:** `test_a_merge_that_holds_other_files_is_refused` slips an extra file into the merged commit. Disabling the comparison turned it red.

I put every broken line back, and the checksums matched afterwards.

`plan.md` records the two new rules: files only on the disk, and the base branch in the key. `docs/REFERENCE.md` covers the new file refusals and the `status` change, and release's `pull-request.md` covers the refusals. `notes.md` is unchanged.

- PERSON: in a scratch GitHub repo with a protected base and `land = "pr"`, propose a release, merge it with *Rebase and merge*, release again, and check that the tag names the commit the base shows and `sdlc-release` is gone; then repeat with a squash, which should be refused with the tag command, the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_suite_shape.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 534
$ git grep -n "commits after it" -- docs skills AGENTS.md README.md scripts
```
