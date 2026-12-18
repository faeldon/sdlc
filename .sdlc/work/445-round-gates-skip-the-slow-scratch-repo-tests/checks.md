# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The repo's round_check is check.sh's round mode

Outcome 1: a key in this repo's config, which only removing it could undo.

```sh
grep -qx 'round_check = "./check.sh --round"' .sdlc/config.toml
```

## check.sh passes the round flag to its one pytest step

Outcome 1 and the one list of steps: the round mode is a flag on the gate's own pytest line, never
a second list, which only rewriting the line could undo.

```sh
test "$(grep -c 'pytest -q' check.sh)" = 1 && grep -q 'pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round\[@\]+"${round\[@\]}"}$' check.sh
```
