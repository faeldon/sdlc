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

## The four weighed overlaps are marked keep

The markers are prose in the feature map; only an edit undoing them could fail this.

```sh
grep -qF 'Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `skills/ship/SKILL.md`.' docs/FEATURES.md
grep -qF 'Overlaps: `command:code-review` (keep). Specified: `plugins/factory/skills/build/SKILL.md`.' docs/FEATURES.md
grep -qF 'Overlaps: `command:simplify` (keep). Specified: `guide/review.md`.' docs/FEATURES.md
grep -qF 'Overlaps: `command:security-review` (keep). Specified: `agents/security.md`.' docs/FEATURES.md
```

## The evaluation gives a keep verdict on each overlap

The change's own evaluation; only rewriting a verdict could fail this.

```sh
grep -qzE '### Verdict on `/sdlc:ship`[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/699-review-commands-weighed/evaluation.md
grep -qzE '### Verdict on `/sdlc-factory:build`[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/699-review-commands-weighed/evaluation.md
grep -qzE '### Verdict on `ship-security`[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/699-review-commands-weighed/evaluation.md
grep -qzE '### Verdict on `cost`[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/699-review-commands-weighed/evaluation.md
```
