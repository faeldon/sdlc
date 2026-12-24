VERDICT: PASS

The release command does what the spec says, run end to end against a scratch bare remote and the tests' fake GitHub.

- **Yes to the deletion:** after a closed pull request with `land` back at `local`, `release --check` reported `leftover` with the spec's `deletes` wording and listed `delete branch (--check)`. A run with that key tagged `v0.5.0`, removed `sdlc-release` from the remote and kept no ref or record. The next proposal's question had no "in place of" clause, and the run proposed successfully.
- **No yes:** the release was made and the branch stayed. `branch_left` gave the reason and the removal command, and the ref was kept. The next proposal's question said "in place of `e0339e9`, which an earlier release left there", and the run proposed successfully.

The 30 selected tests in `tests/test_release_pull_request.py` passed. The selection covers the other leftover cases (someone else's push, `git.push` off, a remote that refuses deletions, no pull request number) and the `after_bump` cleanup.

## Notes

- **Check *The docs name the deletion*:** I did not run it. I expect it to exit 0 and leave the tree unchanged. The diff shows each of its six phrases in `AGENTS.md`, `docs/REFERENCE.md` or the `scripts/closing.py` docstring once whitespace is squeezed.
- **Suite:** the record in `build/round-1.gate.md` shows attempt 2 passing, with round scope. I did not rerun the suite.
- **End-to-end driver:** `test_e2e.py` is a throwaway file in my scratch directory. It reuses the test fixtures and calls `scripts/sdlc.py release` as a subprocess. An earlier attempt failed at setup because the fixtures weren't imported. The cited command appends the import line before running, and running it again only repeats that line.
- **Real GitHub:** the spec's manual step, on a scratch GitHub repository, is for a person. I did not run it.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or record_missed or no_pull_request_keeps or next_proposal or failed_proposal or stray_file'
$ cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && S=<tmp>/tmp.lmiTpzCZbt && printf '\nfake, remote = t.fake, t.remote\n' >> "$S/test_e2e.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_e2e.py"
$ git diff HEAD -- AGENTS.md docs/REFERENCE.md scripts/closing.py
```
