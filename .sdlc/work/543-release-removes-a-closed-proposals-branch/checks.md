# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the deletion

R14: each doc says that the local release after a closed pull request deletes its branch, and only
rewording it back would lose that.

```sh
set -e
said() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2"; }
said AGENTS.md '(`_leave_proposal()`), when `git.push` names release and the question named the deletion'
said docs/REFERENCE.md 'That local release also deletes the `sdlc-release`'
said docs/REFERENCE.md 'reports it as `leftover`'
said docs/REFERENCE.md '`branch_left` says why'
said docs/REFERENCE.md 'but for the ref when a local release leaves'
said scripts/closing.py 'The branch a closed pull request left is deleted only by the local release after it'
```
