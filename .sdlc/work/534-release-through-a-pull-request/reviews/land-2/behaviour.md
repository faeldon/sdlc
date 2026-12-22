VERDICT: PASS

The release-through-a-pull-request path still works on the rebased commit, and I found nothing to change. I ran 39 selected tests in `tests/test_release_pull_request.py`, all of which passed against a bare remote and a fake `gh`. They cover:

- proposing, waiting and remaking on a moved base;
- asking again when the plan changes;
- tagging after a merge, and refusing a squash or merge commit, then finishing once tagged by hand;
- late changes, closed pull requests and release units;
- `status`, `--check` writing nothing, publish and the refusals;
- the leased push, and local releases behaving as before.

## Notes

- **`checks.md`, *The docs say release lands this way*:** I expect it to pass. I read the docs and did not run the check or anything copied from it.
  - The old "still pushes the base branch" sentence is gone from `docs/REFERENCE.md`.
  - `sdlc-release` is inside *Releases*, and no subheading cuts that section short.
  - *Landing through a pull request* has "A release goes the same way".
  - *Only the named steps push* in `AGENTS.md` names all five functions.
  - `docs/CONTRIBUTING.md` has the `RELEASE_LIFECYCLE` row.
  - `build/land-accept.md` records a pass on this build, `197cfd625a101da3`.
- **Gate:** `build/land-2.gate.md` records a full `./check.sh` pass on this same build. I did not run the gate or the whole suite.
- **Closing keywords in the release pull request body:** the resolver noted in `build/land-2.md` that `_tell_release()` doesn't pass the notes through `defused()`. I don't count it against this change. The release commit message carries the same notes, in a local release too, so defusing only the pull request body would not stop GitHub closing an issue a title names that way.
- **Not run:** a release against real GitHub, which the spec leaves to a person.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "first_run_proposes or merged_release_is_tagged or open_pull_request_waits or moved_base_with_the_same_plan or another_plan_is_asked_again or another_shape_is_refused or squash_the_person_tagged or change_that_landed_late or status_shows_the_release or closed_pull_request or check_writes_nothing or commit_pushed_over_the_release or one_pull_request_carries or publish_pushes_a_tag or can_t_be_proposed or leased_push or proposed_release_finishes_after or local_release_is_as_it_was or finishing_run_runs_no_host_command"
$ uv run --quiet --script scripts/sdlc.py release --help
```
