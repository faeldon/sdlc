# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The replay is recorded

R14: the replay is a record of one measurement, kept in the change's notes; only deleting it
could fail this, so no suite test pins it.

```sh
f=.sdlc/work/393-round-selector-precision/notes.md
grep -q '^## Replay$' "$f" && test "$(sed -n '/^## Replay$/,/^## /p' "$f" | grep -cE '^\| [0-9]{3}-')" -ge 20
```
