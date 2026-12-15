# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs say where a step is matched

R9: REFERENCE.md's *The user-only guard* and `guard.py`'s docstring say a step is matched where
the call would run it, that written text is no run, and that PowerShell is matched on its text;
only a rewrite of that prose could fail it.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Where a step is matched:** where the call would run it' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Text the call only writes is not a run: a quoted heredoc' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'A PowerShell call is matched on its text' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A step is matched where the call would run it' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'Text the call only writes is not a run: a quoted heredoc, a quoted argument' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'a literal `eval "…"`' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'an `eval` or `sh -c` of a built string' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A PowerShell call is matched on its text'
```
