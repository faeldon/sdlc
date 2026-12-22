VERDICT: PASS

- FINDING: Dropping a proposed change that holds register entries from ship (`entries.md`) is refused until each entry is filed with `/sdlc:idea`. That commits to the local base branch, which then stops the next pull-request close, and a protected base won't take the push. It follows from the existing drop rule and the spec's local-commits limit, but shipped changes often hold entries.

## Notes

**What the end-to-end run showed.** I ran `sdlc.py` from this worktree against a scratch repo, a bare remote and the test suite's fake `gh`:

| Step | Result |
|---|---|
| `pr-check` | Everything `met` |
| `close --check` before proposing | Wrote no refs. It gave the spec's question and the PR text |
| First close of two changes | The remote branch held the change then `Close`, the remote `main` didn't move, and auto-merge was set to `REBASE` |
| `status` | Both under Landing as `waiting on review`, with their URLs |
| Rebase merge, then close | Finished with `asks: false` and pushed nothing |
| Second change after the first merged | Refreshed, and its clashing entry id was renumbered |
| `main` afterwards | Each change's commit is followed by its `Close`, `unreleased` lists both, and the trailer is `Sdlc-LandedVia: way=pr commits=1` |
| Squash merge | Refused; `--unrecorded` asked, then finished and kept the proposed ref |
| Drop with the PR open | Refused while entries were held. After I removed them, it withdrew the PR and recorded `Drop` |
| `retro` | 2 landed through a PR, with approvals and rounds `unmeasured` |

- No `gh pr merge` or `gh pr review` call was made.
- The fake `gh` stands in for GitHub, so GitHub's own behaviour is untested. That includes refusing auto-merge when nothing blocks the PR (R5), which is the trial in the spec's Verification.
- My scenario didn't run the board, a conflicting rebase, a change shipped again, or the factory refusals. The two named test files cover the first three, and the `-k pr_mode` run covers the refusals.
- The whole suite's result is the gate record `build/round-1.gate.md` (PASS, round scope). I didn't rerun it.
- My first scenario attempt used a malformed `Raised by:` line, and close rightly refused it.
- One setup command exited 75 because the machine's slots were short. It ran on the second try.

**checks.md** (read, not run):
- **`the docs describe landing through a pull request`:** I expect it to pass. I read the REFERENCE section and the `closing.py` docstring, and searched the other docs for their pull-request text. Each said its part.
- **`a local close's tests are unedited`:** I expect it to pass. `git status` shows none of the five files changed.

## Evidence

```
$ mkdir /tmp/e2e527.final && cp /tmp/e2e527.91cljl/e2e.py /tmp/e2e527.91cljl/more2.py /tmp/e2e527.91cljl/more.py /tmp/e2e527.final/
$ python3 /tmp/e2e527.final/e2e.py "$PWD" /tmp/e2e527.final
$ python3 /tmp/e2e527.final/more2.py "$PWD" /tmp/e2e527.final
$ cd /tmp/e2e527.final/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py retro > /tmp/e2e527.final/retro.json && grep -A6 '"pull_requests"' /tmp/e2e527.final/retro.json
$ uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py
$ uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k pr_mode
$ git status --short tests
```
