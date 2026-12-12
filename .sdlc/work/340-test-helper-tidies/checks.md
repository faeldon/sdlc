# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The decision-alternatives tests take EVIDENCE from factory_helpers

Only someone copying the string back into the file could fail this, and no test would notice,
since the copy has the same value.

```sh
grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py
```
