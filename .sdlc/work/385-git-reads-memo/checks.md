# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The measurements are recorded

R12: `notes.md`'s `## Measurements` gives the whole suite's git process count and wall time, and
`test_the_step_memos_change_no_step`'s time, before and after the change; only removing the
section or a figure could fail it.

```sh
m=$(sed -n '/^## Measurements/,/^## [^M]/p' .sdlc/work/385-git-reads-memo/notes.md) && printf '%s\n' "$m" | grep -Eq '^- git processes: before [0-9][0-9,]*, after [0-9][0-9,]*' && printf '%s\n' "$m" | grep -Eq '^- wall: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s' && printf '%s\n' "$m" | grep -Eq '^- test_the_step_memos_change_no_step: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s'
```
