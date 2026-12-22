Both kept changes are made and tested: after `checkout`, the second machine now offers to fold in a teammate's commit instead of printing a push that deletes it. `spec.md`, `decisions.md` and the decision are untouched, and the work is uncommitted.

**533 isn't in this worktree.** It is on `main`, so I couldn't test the folding here. I tested it in a scratch copy of `main` with this change's code applied, made without git. That copy took `main`'s wording for the `closing.py` docstring, the one place the two conflict.

## Kept changes

- **Code (`_read_proposal()` in `scripts/closing.py`):** close now recognises the change's pull request even after someone has pushed to it.
  - **With a link:** it goes by the link recorded at checkout.
  - **Without a link** (GitHub was unreadable at checkout): it takes the pull request open from the branch, which is the one `propose()` would update anyway.
  - This also applies to a first machine that stopped before recording its pull request.
- **Docs (`docs/REFERENCE.md`, *Its limits*):** added the bullet on a teammate's commits on top of the `Close`, in the words the review gave.

## Tests

Two tests are new in `tests/test_checkout.py`, each run with and without the link:

- **`test_a_pull_request_a_teammate_pushed_to_is_still_the_change_s`** runs here. Both rows were red before the fix.
- **`test_a_teammate_s_commit_is_folded_from_here_too`** checks that close asks the fold question, prints no `--force-with-lease`, and folds the commit on a yes. It needs 533, so it is skipped here and runs once this change sits on 533.

**Broken runs (R13), in the scratch copy:** turning off the link half made both linked rows red. Turning off the open-pull-request half made both unlinked rows red.

**Results:**
- **Scratch copy:** all 77 checkout tests passed, with none skipped.
- **This worktree:** 280 passed and 2 skipped across the three affected test files. The full gate also finished green (8237 passed, 111 skipped). It moved to the background partway, so I don't cite it below.

`plan.md` has one updated test line. There is no `notes.md`.

## What else the fix changes

- **A branch refreshed on another machine** is still refused as rewritten.
- FINDING: the case accepted in D3 no longer happens. I tried a change dropped on the second machine, then refreshed and merged from the first: close now refuses and says it landed, where it could have recorded a drop. No test in the suite covers this.
- FINDING: if another machine refreshed the pull request and it then merged, close on the second machine refuses safely, but its message says release and the metrics "won't count the change". That may be untrue, because the machine that refreshed it can still finish it normally. I left the wording alone.

You asked for no git commands. I ran one stray `git grep` by mistake. It only read files.

No answer in the ledger needed new code this round, so there is no `BUILT` line, and I have no new decisions to raise.

## Evidence

```
$ uv run --group dev pytest -q tests/test_checkout.py tests/test_modules.py tests/test_proposal_lifecycle.py
$ cd /tmp/stack535 && uv run --group dev pytest -q --tb=short tests/test_checkout.py
```
