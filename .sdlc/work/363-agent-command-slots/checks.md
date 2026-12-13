# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The feature map lists command-run

R13: `tests/test_feature_map.py` reads no factory command, so only a revert of this entry could
remove it.

```sh
grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
```
