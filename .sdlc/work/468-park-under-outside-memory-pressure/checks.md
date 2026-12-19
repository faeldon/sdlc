# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The agent park is in the docs

R18: the docs say an agent step parks under memory held outside the factory; only a revert of
the prose could drop the words.

```sh
for f in plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py plugins/factory/README.md AGENTS.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qE 'PARKED: agent|outside the factory' || { echo "missing in $f"; exit 1; }
done
grep -qF 'under pressure with whose memory it is' plugins/factory/scripts/factory.py &&
grep -qF 'start into pressure from outside the factory, and parks' plugins/factory/scripts/factory.py &&
grep -qF 'Its third `what` names memory held outside the factory' plugins/factory/scripts/factory.py
```

## The board's .flag rule is retired

R19: the register's problem line and the deploy's failed line carry their own names, sharing the
rule the old `.flag` held; only a revert could bring `.flag` back.

```sh
! grep -nE '\.flag\b|class: "flag"' scripts/board.html &&
grep -qF 'class: "reg-problem"' scripts/board.html &&
grep -qF 'class: "deploy-failed"' scripts/board.html &&
grep -qE '^\.reg-problem, \.deploy-failed \{' scripts/board.html
```
