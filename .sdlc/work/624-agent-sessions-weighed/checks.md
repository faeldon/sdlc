# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The factory entry marks each weighed built-in keep

The markers are prose in the feature map; only an edit undoing them could fail this.

```sh
tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep), `tool:SendMessage` (keep), `tool:ListAgents` (keep), `tool:TaskStop` (keep), `tool:Monitor` (keep). Specified: `plugins/factory/README.md`.'
```

## The factory README says why it keeps its own call

A paragraph of prose; only its removal could fail this.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "**Why each agent is a \`claude -p\` of the factory's own** (624)"
```

## The evaluation ends with a keep verdict

The change's own evaluation; only rewriting its verdict could fail this.

```sh
tr -s '[:space:]' ' ' < .sdlc/work/624-agent-sessions-weighed/evaluation.md | grep -qF '## Verdict **Keep.** `factory.py agent` keeps its own headless `claude -p` call.'
```
