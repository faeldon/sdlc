# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## piped runs counted in the prompts

R10: the builder's and the resolver's prompts say a piped run counts when its stage exits were
recorded, and no longer tell the agent to run a piped command again unpiped before citing it;
only rewording the prompts back could fail it.

```sh
for f in plugins/factory/agents/builder.md plugins/factory/agents/resolver.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF "a piped run counts for its command when your session's record holds the pipe's stage exits" || exit 1
  tr -s '[:space:]' ' ' < "$f" | grep -qF "Where it didn't record them, the check refuses the citation and says so; run that command again unpiped." || exit 1
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'A command before a `;`, or run in the background, still' || exit 1
  if tr -s '[:space:]' ' ' < "$f" | grep -qF 'run it again unpiped and cite that run'; then exit 1; fi
done
```

## stage exits documented

R11: `evidence.py`'s docstring, the factory README's *Shown, not said* and *Per-command slots*
bullets and `docs/FEATURES.md`'s `command-run` entry say what 607 changed; only a revert of the
prose could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF "A pipe's stage exits (607)" || exit 1
tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'the record keeps them as `Stages: <exit> …`' || exit 1
tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'Under a `set -o pipefail` the call sets itself' || exit 1
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "a pipe stage's recorded exit, \`set -o pipefail\`" || exit 1
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "A piped call also has its final pipeline's stage exits recorded" || exit 1
grep -qF "a piped call also has its final pipeline's stage exits recorded for the evidence check, changing nothing the command does" docs/FEATURES.md || exit 1
```
