# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The README qualifies the free turn by the default gate_jobs

The sentence is prose no test reads, so only an edit taking the qualifier out could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'
```

## The reference names the Machine split as slots

`docs/REFERENCE.md` quotes the line `status` and the board print; only a revert of its words could
fail this.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit <n>, by fixed weight <n>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'slots by measured fit 0, by fixed weight 8'
```
