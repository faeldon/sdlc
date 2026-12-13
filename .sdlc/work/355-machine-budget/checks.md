# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name the machine budget

The factory's README and the reference name `[machine] slots`, and this repo's own config no
longer sets `gate_jobs`: only an edit undoing this change could fail it.

```sh
grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml
```
