# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The trial switch is gone

R4: per-command holds are the default, so no script, test, skill or doc names the trial switch or
the trial; only a revert could bring a mention back.

```sh
! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros'
```

## The docs say per command by default

R17: the factory README, REFERENCE.md and AGENTS.md say agents hold per command by default, the
README and REFERENCE.md that a call's own timeout is raised by the wait and that the hand gate's
hold counts on the board, and AGENTS.md names the hand gate's hold among the three files core
writes for the factory; only a revert of the prose could fail it.

```sh
for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "own timeout" || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qF "the hand gate's hold counts on the board" || exit 1; done && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the hand gate's hold there while it holds its slots" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the three files core writes for the factory'
```

## command-timeout has its map entry

R17: the spec names `tests/test_feature_map.py` for this, but that test reads no factory
`@command`, so an entry check there would only pin a line: it is a check here instead. Only a
revert of the entry could fail it.

```sh
grep -qE '^- \*\*`command-timeout`\*\*: .*Specified: `plugins/factory/README.md`\. Depends on: `command-run`\.$' docs/FEATURES.md
```
