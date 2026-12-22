VERDICT: PASS

## Notes

**What the end-to-end run showed.** I ran the rebased `sdlc.py` against scratch repos under `/tmp/e2e527.l2`, with a bare remote and the test suite's fake `gh`.

The pull-request flow behaves as the spec says:

- `pr-check` reported everything `met`.
- `close --check` wrote no refs.
- Two changes were proposed and the remote `main` didn't move. `status` showed both under Landing as waiting on review, with their URLs.
- Both finished after a rebase merge. The second was brought up to date first, and its register id was renumbered. `unreleased` listed both.
- A squash merge was refused, and `--unrecorded` then finished it.
- A drop was refused while register entries were held. Once they were removed, it withdrew the pull request and recorded `Drop`.
- No `gh pr merge` or `gh pr review` call was made.

With a deploy configured:

- The first `--check` named `.env` under `deletes`, and its question named the deploy.
- With auto-merge off, `status` gave the "Rebase and merge" line.
- After shipping again with the earlier head merged, close refused, named the commit, and deployed and removed nothing.
- After keeping the branch and resetting it, close finished and ran the deploy once. The kept branch still held the fix.

**Resolved files.** I read the diffs of `scripts/sdlc.py`, `skills/status/SKILL.md` and `plugins/factory/scripts/train.py`, and found no lost or doubled text in them. The suite result rests on `build/land-2.gate.md` (PASS, `./check.sh`). I ran no tests of my own this round.

**Not covered.** The fake `gh` stands in for GitHub, so GitHub's own behaviour is still untested; that is the person's trial in the spec's Verification. I didn't open the board in a browser.

**checks.md** (read, not run):

- **`the docs describe landing through a pull request`:** I expect it to pass. I found its passages in `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `AGENTS.md`, the close and drop skills and `scripts/closing.py`.
- **`the drawer's two links stand apart`:** I expect it to pass. `scripts/board.html:368` holds the `#d-links` rule in the form the check looks for.
- **`a local close's tests are unedited`:** I expect it to pass. None of its five files is in the change's diff of `tests`.

## Evidence

```
$ mkdir /tmp/e2e527.l2 && cp /tmp/e2e527.r2/e2e.py /tmp/e2e527.r2/more2.py /tmp/e2e527.r2/more3.py /tmp/e2e527.l2/
$ python3 /tmp/e2e527.l2/e2e.py "$PWD" /tmp/e2e527.l2
$ python3 /tmp/e2e527.l2/more2.py "$PWD" /tmp/e2e527.l2
$ python3 /tmp/e2e527.l2/more3.py "$PWD" /tmp/e2e527.l2
$ git diff --stat b460631d55369f5d7f5db03fba38e51119398599...HEAD -- tests scripts/board.html
$ git status --short -- . ':!.sdlc/work'
```
