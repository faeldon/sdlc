# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Supervisor ledger named in AGENTS.md

R15: the factory paragraph names `instruct` beside `tell` and the ledger among the files core
reads; only an edit taking the words out could fail it.

```sh
grep -q 'SUPERVISOR_LEDGER`, `cmd_instruct()`' AGENTS.md && grep -q 'the supervisor ledger in the git' AGENTS.md
```

## Train stop reads the landing commit alone

R16 (nit 2026-12-17-21): `_train_stop()`'s `committed` no longer reads `pre`; only putting the
old expression back could fail it.

```sh
! grep -q 'mine.get("pre") or _landing_commit' plugins/factory/scripts/landing.py
```

## Output checks pointer reworded

R17 (nit 2026-12-18-2): REFERENCE.md's *How a release is noticed* points at *Output checks*
without saying it says why; only the old phrase put back could fail it.

```sh
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'below, say why' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'No hook runs before a shell call: see *Output checks*, below.'
```
