# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The code and test reviewers ask for real-reply tests of an agent-text reader

Both briefs carry the clause; only a revert of this change's wording could take it out.

```sh
for f in plugins/factory/agents/reviewer-code.md plugins/factory/agents/reviewer-test.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'reader of agent-written text' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'built from real replies, several shapes of each' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'how to fix the reply in one mend' || exit 1; done
```
