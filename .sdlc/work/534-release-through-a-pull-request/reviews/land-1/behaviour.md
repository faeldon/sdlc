VERDICT: PASS

The end-to-end release path does what the spec says on the rebased commit. I found nothing to change.

The selected tests in `tests/test_release_pull_request.py` passed, 26 in the first run and 13 in the second. They use a bare remote and a fake `gh`, and cover:

- proposing a release, waiting on it, and remaking it when the base moves;
- asking again when the plan changes;
- tagging after a merge, and refusing a squash or merge commit, then finishing once tagged by hand;
- late changes, a closed pull request, and several release units;
- `status`, `--check` writing nothing, publish, and the refusals before any write;
- the leased push, and a local release behaving as before.

`release --help` shows the `--approved` flag the skill passes.

## Notes

- **`checks.md`, *The docs say release lands this way*:** I expect it to pass. I read the docs and did not run the check or anything copied from it.
  - In `docs/REFERENCE.md`, the old "still pushes the base branch" sentence is replaced by a statement that no run of this path pushes it.
  - *Releases* names `sdlc-release` under *Through a pull request*.
  - *Landing through a pull request* has "A release goes the same way".
  - *Only the named steps push* in `AGENTS.md` names all five functions.
  - `docs/CONTRIBUTING.md` has the `RELEASE_LIFECYCLE` row.
  - `build/land-accept.md` records a pass on this build. Its first attempt was refused only as not read-only.
- **Gate:** the newest gate record in `build/` is `round-2.gate.md`, a passing round-scope run from before the rebase. I saw no gate record for this landing round, and I did not run the gate or the whole suite. `build/land-1.md` records the builder's targeted tests after the conflict merge (1261 passed, 1 skipped).
- **Not run:** a release against real GitHub. The spec leaves that to a person, including how GitHub words a squash's subject.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "first_run_proposes or merged_release_is_tagged or open_pull_request_waits or moved_base_with_the_same_plan or another_plan_is_asked_again or another_shape_is_refused or squash_the_person_tagged or change_that_landed_late or status_shows_the_release or closed_pull_request or check_writes_nothing or commit_pushed_over_the_release or one_pull_request_carries or publish_pushes_a_tag"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "can_t_be_proposed or leased_push or proposed_release_finishes_after or local_release_is_as_it_was or finishing_run_runs_no_host_command"
$ uv run --quiet --script scripts/sdlc.py release --help
```
