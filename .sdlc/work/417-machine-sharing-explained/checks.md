# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## MACHINE.md exists and both contract docs link to it

Only removing the file or a link could fail this.

```sh
test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
```

## Every function and constant MACHINE.md names exists in the code

Only a rename in the code, or a revert of a name here, could fail this.

```sh
for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/factory.py scripts/sdlc.py || { echo "missing: $f()"; exit 1; }; done && for c in SLOT_WAIT COMMAND_WAIT; do grep -q "^$c = " plugins/factory/scripts/factory.py || { echo "missing: $c"; exit 1; }; done && grep -q '^CAUSE_WORDS = ' scripts/sdlc.py
```
