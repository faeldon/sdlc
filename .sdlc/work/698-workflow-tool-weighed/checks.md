# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The factory entry marks the Workflow tool keep

The marker is prose in the feature map; only an edit undoing it could fail this.

```sh
grep -qzE 'Overlaps:[[:space:]]+`tool:Workflow`[[:space:]]+\(keep\),[[:space:]]+`cli:agents`[[:space:]]+\(keep\),' docs/FEATURES.md
```

## The spike entry marks the Workflow tool keep

The marker is prose in the feature map; only an edit undoing it could fail this.

```sh
grep -qzE 'serves\.[[:space:]]+Overlaps:[[:space:]]+`tool:Workflow`[[:space:]]+\(keep\)\.[[:space:]]+Specified:[[:space:]]+`plugins/factory/skills/spike/SKILL\.md`' docs/FEATURES.md
```

## No Workflow marker is left unevaluated

Every `tool:Workflow` marker carries a state; only an edit setting one back could fail this.

```sh
grep -czE '`tool:Workflow`[[:space:]]+\(unevaluated\)' docs/FEATURES.md | grep -qx 0
```

## The factory README says why the loop is its own and what a spike's workflow is for

A paragraph of prose; only its removal could fail this.

```sh
grep -qzE '\*\*Why[[:space:]]+the[[:space:]]+loop[[:space:]]+is[[:space:]]+a[[:space:]]+script[[:space:]]+of[[:space:]]+the[[:space:]]+factory.s[[:space:]]+own\*\*[[:space:]]+\(698\)' plugins/factory/README.md
```

## The evaluation ends the factory's half with a keep verdict

The change's own evaluation; only rewriting its verdict could fail this.

```sh
grep -qzE '##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+factory.s[[:space:]]+loop[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md
```

## The evaluation ends the spike's half with a keep verdict

The change's own evaluation; only rewriting its verdict could fail this.

```sh
grep -qzE '##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+spike[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md
```
