# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The memo exemption names both scripts

`EXEMPT["_GIT_MEMO"]` is a reason in prose that no code reads, so only rewording it back to
`factory.py`'s memo alone could fail this.

```sh
grep -qF "factory.py's: a step starts with none" tests/in_process.py && grep -qF "sdlc.py's: none outside \`git_memo()\`" tests/in_process.py
```
