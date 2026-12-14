# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The approver's doc says an undone item may wrap

The sentence is prose in the agent doc, which only an edit taking it out could fail.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'
```
