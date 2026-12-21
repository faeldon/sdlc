# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## start has no spec purpose

`STARTS` holding `build` alone is a one-line table; only putting `spec` back could fail it (R2).

```sh
uv run --quiet --script plugins/factory/scripts/factory.py start --help | grep -qF -- '--for {build}'
```

## AGENTS.md names no factory spec skill

The skills-that-write list and *Writes before a WAIT* are prose a revert alone would bring the
factory's `spec` back into (R4).

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "and the factory's \`build\`, \`eval\`, \`review\`, \`land\` and \`decide\`)" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'run through `sdlc.py` by its build skill before the spec-writer drafts' && ! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'build and spec skills' && ! grep -qE 'sdlc-factory:spec([^-a-z]|$)' AGENTS.md
```

## the docs name the rewrite

The factory README's paragraph on a contradicting direction and AGENTS.md's list of the spec's
fixed edits are prose only a revert could take back to "a restart or a new spec by hand" (R19).

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**A direction that contradicts a requirement changes it.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`factory.py rewrite` makes one fixed edit to `spec.md`' && ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'then a restart or a new spec by hand' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`move`, `amend` and `rewrite` are its only edits' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'It never upgrades a change, moves, changes or drops a requirement'
```
