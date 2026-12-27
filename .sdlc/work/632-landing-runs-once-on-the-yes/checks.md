# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Writes before a WAIT

R10: AGENTS.md lists ten writes before a WAIT, the factory's `cases` no longer among them, and
`cmd_cases()`'s docstring no longer names it an exception; only putting the old words back fails it.

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Ten, each' \
  && ! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the factory's \`cases\` (\`cmd_cases()\`)" \
  && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the ten above' \
  && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'A write before a WAIT, by a named exception: it writes that `Skill evals:` line' \
  && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "It runs after \`land\`'s yes"
```

## Landing docs

R11: the factory README says the cases run after the yes and a change whose cases don't pass is
left out, the rest landing, and that a far-behind change's checks run after `train --begin` brings
it up; CONTRIBUTING says a result noted after the yes leaves the change out. Only a revert of
that prose fails it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'shown `to run after your yes` and run after it through `factory.py cases`' \
  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'leaves its change out of the train, the rest landing' \
  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'then the acceptance checks `--begin` names as still to run on the tree that will be committed' \
  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "a far-behind change's, whose bring-up moved it" \
  && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'noted after the yes leaves its change out of the train'
```
