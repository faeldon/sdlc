# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## Measurements recorded

R10: the before and after figures R9 measured are kept in `notes.md`; only removing that record
could fail this.

```sh
grep -q '^## Measurements$' .sdlc/work/388-memo-reach/notes.md && grep -q 'TRAIN_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md && grep -q 'STEP_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md
```
