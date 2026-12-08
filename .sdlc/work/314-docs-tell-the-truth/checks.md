# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it found it.
> `sdlc.py` reads each section's name and that block, nothing else.

## landing.py's docstring names every host command the factory runs

Prose only a revert could put back.

```sh
! grep -q "the only$" plugins/factory/scripts/landing.py && tr -s '[:space:]' ' ' < plugins/factory/scripts/landing.py | grep -qF '`_run_setup()`, and `shots()`'"'"'s `[ui] serve` and `[ui] shoot`'
```

## The factory README's host-command list names shots

Prose only a revert could put back.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`_run_setup()`, and `shots`, which starts `[ui] serve`'
```

## REFERENCE.md names the host commands not given SDLC_CPUS

Prose only a revert could put back.

```sh
! grep -q "Every host command the factory runs" docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'see `SDLC_CPUS` only as the factory'"'"'s own environment has it'
```

## The retro.indicators comment counts no scripts

A comment only a revert could put back.

```sh
! grep -q "the four scripts" .sdlc/config.toml && grep -qF "function-heat.py\`'s \`FILES\` lists" .sdlc/config.toml
```

## AGENTS.md's verdicts list reads runs/unrecorded through evidence_problems()

Prose only a revert could put back.

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the vouched `runs/unrecorded`, a reply whose evidence record couldn'"'"'t be written (`evidence_problems()`)'
```

## The checks template names the factory's landing

The template's note, quoted in the builder's prompt, only a revert could put back.

```sh
tr -s '[:space:]' ' ' < templates/checks.md | grep -qF '`/sdlc-factory:land`'"'"'s `factory.py accept` for a factory change' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '`/sdlc-factory:land`'"'"'s `factory.py accept` for a factory change'
```

## Ship's factory brief points to the evidence record

Prose only a revert could put back.

```sh
! grep -q "each command with its output and" skills/ship/factory.md && grep -qF 'build/*.evidence.md' skills/ship/factory.md
```
