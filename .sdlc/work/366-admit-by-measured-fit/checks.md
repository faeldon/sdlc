# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The factory README names admission by measured fit and its history file

R16: only a deliberate edit of the README's *One machine budget* could drop these words.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'admitted by **measured fit**' && grep -qF 'sdlc-factory-machine-history.jsonl' plugins/factory/README.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'falls back to its fixed weight' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`cpu` while they are but, admitted by measured fit'
```

## REFERENCE.md's machine share names admission by measured fit and its history file

R16: only a deliberate edit of *The machine's share: `SDLC_CPUS`* could drop these words.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'admitted by **measured fit**' && grep -qF 'sdlc-factory-machine-history.jsonl' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'falls back to its fixed weight'
```

## AGENTS.md's factory paragraph says a step holds its measured fit weight

R16: the policy text the spec's *Contracts touched* changes; only a revert puts the old words back.

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'holds its measured fit weight, capped by its plugin-defined weight' && grep -qF 'sdlc-factory-machine-history.jsonl' AGENTS.md
```

## The weight's and the pool's docstrings name admission by measured fit

R16: `step_weight()` and `machine_slots()` say how a step is admitted; only a revert drops it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'The fixed weight: a step admitted by measured fit takes `fit_weight()`' && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'Admitted by measured fit (366): as it enters'
```
