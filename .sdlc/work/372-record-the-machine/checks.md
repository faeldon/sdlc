# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The machine line is documented

R15: the `Sdlc-Machine` contract is said in `scripts/metrics.py`'s docstring, in
`docs/REFERENCE.md`'s *Metrics*, and, with `by_class` and the mix note, in its *Retrospectives*;
only deleting the prose could fail it.

```sh
doc=$(awk '/^"""/{n++} n<2' scripts/metrics.py) && metrics=$(awk '/^## /{on = ($0 == "## Metrics")} on' docs/REFERENCE.md) && retro=$(awk '/^## /{on = ($0 == "## Retrospectives")} on' docs/REFERENCE.md) && printf '%s' "$doc" | grep -q 'Sdlc-Machine' && printf '%s' "$metrics" | grep -q 'Sdlc-Machine' && for word in Sdlc-Machine by_class gates.mix core_seconds cpu_per_run; do printf '%s' "$retro" | grep -q "$word" || exit 1; done
```
