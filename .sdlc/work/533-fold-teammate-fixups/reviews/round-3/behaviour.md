VERDICT: PASS

## Notes

**End-to-end path.** I ran `sdlc.py close` itself from a scratch script, against a bare repo standing in for the remote and the tests' fake `gh`. A change was proposed, then a teammate pushed to its branch.

- **Fold, two fixups:**
  - `--check` read `stale` with `asks: True`. It named both fixups oldest first, said none was gated or reviewed here, and wrote nothing I compared (refs, object count, record, `FETCH_HEAD`).
  - A run without the key exited 1 and left the remote alone.
  - A run with the key left one change commit and its `Close` on the remote, with a clean local tree. The next `--check` asked nothing.
- **Kept change from round 2 (work folder replaced):** it is made.
  - I pushed a `.SDLC` symlink, a plain file at `.sdlc` and a symlink at `.Sdlc/Work`.
  - `--check`, `--approved any` and a plain run each refused all three, saying the path "is in or replaces .sdlc/work/".
  - The remote and local branch didn't move, and the ignored `.sdlc/reports/notes.md` was still there.
  - `.sdlc/workshop.md`, a neighbour of the work folder, still folded after a yes.
  - The pytest case uses the question's own key. My run used `any`, since no key is offered for a refused branch.
- **Settled points the rework could touch:** a forged author name added no trailer, a failed fetch read as "couldn't fetch", and `.SDLC/work/…` was refused.

My scratch run stopped before the merge and finish; the two named test files cover that (209 passed, 1 skipped).

**Suite.** `build/round-3.gate.md` shows PASS for `./check.sh --round`, so it covers the tests the round check picked, not necessarily the whole suite.

**checks.md**

- **"The docs say a teammate's commits are folded in":** I expect it to pass. I read the diff and didn't run the check. The "aren't taken up" line is gone from `docs/REFERENCE.md`. Its *Landing through a pull request* section and `skills/close/pull-request.md` both use "fold" as a whole word and name `Co-authored-by`.

**Not run.** The spec's two person-only items are still open: the real GitHub scratch repo, and the paid `run-cases` for the close skill.

## Evidence

```
$ uv run --group dev python <tmp>/tmp.R5r7tZXMaH/e2e.py "$PWD" <tmp>/tmp.R5r7tZXMaH/run2
$ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -n 1
```
