# 558: build round 1 rework

The security hole the reviewers found is closed: a stranger's `retired` or `moved` comment is no longer taken as a real retirement. The full check passes: the check exited 0, the remote round gate passed (run 51792868070), and both plugin validates passed. Nothing was edited after it.

## The kept changes

- **security, C1** (`view()` took `retired`/`moved` marks from anyone):
  - **Fix:** in `scripts/register_github.py`, both places `view()` reads those marks now go through a new `_marked()`. It counts a mark only when the comment's author is `OWNER`, `MEMBER` or `COLLABORATOR`.
  - **A stranger's mark:** it is reported as a `vet` problem ("… is by stranger, who isn't a member"), as a stranger's entry comment already was, and never as where an entry went.
  - **Docstrings:** the module's and `view()`'s now say the same.
  - **REFERENCE.md:** unchanged. It already says only a comment by the owner, a member or a collaborator is read, which is now true of the marks too.
- **code, nit** (the rerun's retire path trusted a mark from any author): the same fix covers it. `_retire()` reads marks only from `view()["retired"]`, which now holds members' marks alone.

## Tests added

- **A new case in `test_a_hostile_comment_changes_no_neighbour`** (`strangers-retired-mark`), as the reviewer asked: a stranger's `retired` mark for the idea, on the nits issue. The register reads as it would without it, and `vet` names it as a problem.
- **A new test, `test_a_strangers_retired_mark_steers_no_retirement`**, for the attack itself, which the parametrized test's shape can't express:
  - A stranger puts a `retired` mark for the bug on the idea's lower-numbered issue #1.
  - A retirement of the bug is stopped after its first write and then rerun.
  - After the rerun, #1 must still be open with `sdlc:idea`, and the bug's own issue #2 must be closed with `sdlc:retired`.
- **Red before the fix:** both failed on their assertions. The rerun closed the idea's issue #1, and no problem was named.
- **Proof the check matters:** with the fix in, I broke `_marked()`'s author check (`if False:`). Both went red on the same assertions. Then I put it back.

## Tests run

- **Register tests:** `tests/test_register_github.py`, plus the board's, factory-seed's and autopilot's register tests: 39 passed.
- **Ruff:** clean.
- **Full check:** passed, run last, as above.

`plan.md` is unchanged. `notes.md` still has its two unticked lines from round 1 (R8's two untested skips, and no `Sdlc-Retired:` trailer on issues). The round 1 decision on `TRAIN_GIT_BOUND` (532) still stands as its default.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour" "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement"
$ uv run --group dev pytest -q -p no:xdist tests/test_register_github.py "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558 > /tmp/558-check-r2.log 2>&1
```
