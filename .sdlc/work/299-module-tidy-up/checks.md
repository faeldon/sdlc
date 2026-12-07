# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## AGENTS.md names shots among the factory's host commands

A sentence of the map, which only a rewrite of it could take back out.

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
```

## Core's park copies and comment name parking.py

Docstrings and a comment, which no test reads.

```sh
grep -qF "A copy of \`parking.py\`'s \`read_park()\`" scripts/factory_records.py && grep -qF "A copy of \`parking.py\`'s \`capped_park()\`" scripts/factory_records.py && grep -qF "as \`parking.py\`'s \`_park()\` takes" scripts/sdlc.py && ! grep -qF "\`factory.py\`'s \`read_park()\`" scripts/factory_records.py
```
