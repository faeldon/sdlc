# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The selector states its narrowed rules

373 R14: only an edit undoing the docstring's new sentences could fail it; the words are joined
first, so a rewrap can't.

```sh
doc=$(sed -n '/^"""/,/^"""$/p' .sdlc/round-tests.py | tr -s '[:space:]' ' ') && for word in 'module docstring' 'tracked path shares' 'across modules' 'cached'; do printf '%s' "$doc" | grep -qF "$word" || exit 1; done
```
