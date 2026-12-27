# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name joining mid-train

R17: the marshal agent, the factory README, the land skill's `resume.md`, `docs/REFERENCE.md` and
`scripts/metrics.py`'s docstring each say what the marshal's additions do; only an edit removing
those words could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'ADD: <change>' &&
tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'a clear, newly ready one' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'ADD: <change>: <outcome>' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'by=auto joined=mid-train' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'run_records.train_next()' &&
tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md | grep -qF "exit JSON's \`joined\`" &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Sdlc-Landed: by=auto joined=mid-train' &&
tr -s '[:space:]' ' ' < scripts/metrics.py | grep -qF 'carries `joined=mid-train` right after'
```
