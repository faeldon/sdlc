# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name the direction step

The README, AGENTS.md's factory paragraph and `run_state.py`'s docstring say what the code now does
(R13); only a deliberate edit of those lines could fail it.

```sh
grep -q '(person, direction)' plugins/factory/README.md &&
grep -q '| `direct` |' plugins/factory/README.md &&
grep -q 'build/round-<N>.directed.md' plugins/factory/README.md &&
tr '\n' ' ' < AGENTS.md | grep -q 'build/round-<N>.directed.md`), and the clock only for a park' &&
tr '\n' ' ' < plugins/factory/scripts/run_state.py | grep -q 'vouched directed records (`build/round-<N>.directed.md`'
```
