VERDICT: PASS

A release proposal killed between making its commit and writing its record now goes through on the rerun. It replaces release's own leftover commit and refuses nothing.

## Notes

- **No spec or named command:** this is Tier 1, and the Approach names no end-to-end command. I ran the closest path: `cmd_release` against the tests' bare remote and fake `gh`, over the branch a closed release left behind.
- **Real kills:** my scratch test SIGKILLed a forked release process, so no `finally` block ran. It did this before and after the record write, and before and after the ref update. Each was rerun on the same plan and again after another change had landed.
  - All 8 cases exited 0 with state `proposed` and no refusals.
  - Each ended with one open pull request, and the remote branch, the record and the ref on the same commit, not the leftover.
  - The checkout was clean after every kill.
  - On the same plan, a stop after the record was written made no second commit.
- **Commit release never pushed:** the named test that pushes a commit over the leftover after each stop passed. That commit is still refused with its command.
- **Ref that git refuses to move:** the named test passed. The run stops before the push, and the rerun sends the commit already made.
- **`checks.md` and `decisions.md`:** neither exists, so there is no check to judge.
- **Question wording, not a CHANGE:** a stop after the record but before the push, followed by a changed plan, asks without "in place of `abc1234`", though it does replace the leftover. My `save-after`, `ref-before` and `ref-after` cases with a newly landed change printed that shorter question. The builder has filed this in `notes.md`. With the new write order, a stop at the ref update now falls into this case too.
- **Suite:** I rely on the gate record `build/round-1.gate.md`, whose attempt 2 passed with `Scope: round`. I didn't rerun the suite.
- **First command:** my first shell command exited 75 because the machine's slots stayed short. Later commands ran.

## Evidence

`$S` is my scratch directory outside the repo, and `$W` is the worktree.

```
$ git diff
$ uv run --group dev pytest tests/test_release_pull_request.py -q -n 1 -k "leftover or ref_that or ref_keeps"
$ PYTHONPATH=$W/tests:$S uv run --group dev pytest $S/test_e2e.py -p conftest -c $W/pyproject.toml --rootdir $S -p no:cacheprovider -q -s
```
