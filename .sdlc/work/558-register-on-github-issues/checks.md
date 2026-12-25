# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Sensitive path

R2: this repo's `[review] sensitive` names the new backend, a list line only a revert takes out.

```sh
grep -qF '"scripts/register_github.py",' .sdlc/config.toml
```

## Issues-mode questions

R20: each filing skill's WAIT asks in the issues register's words, read from `register.backend`;
only an edit of the prose could take the wording out.

```sh
for s in idea bug triage; do grep -qF 'register.backend' "skills/$s/SKILL.md" || exit 1; done && grep -qF 'Open an issue labelled sdlc:idea for <id>' skills/idea/SKILL.md && tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -qF 'which everyone who can read the repo can see' && grep -qF 'Open an issue labelled sdlc:bug for <id>' skills/bug/SKILL.md && grep -qF 'Open an issue for each of these entries' skills/triage/SKILL.md
```

## The docs name the issues register

R22: REFERENCE.md, AGENTS.md, CONTRIBUTING.md and the factory README each say how the register on
GitHub issues works; prose a revert alone would take away.

```sh
grep -qF '**The register on GitHub issues: `[register] backend`.**' docs/REFERENCE.md && grep -qF 'sdlc-register-sends.json' docs/REFERENCE.md && grep -qF 'sdlc-register.json' docs/REFERENCE.md && grep -qF 'register_github.py' AGENTS.md && grep -qF 'REGISTER_SENDS' AGENTS.md && grep -qF 'SEED_LABELS' AGENTS.md && grep -qF '_step_register()' AGENTS.md && grep -qF 'are the five writes made with no WAIT' AGENTS.md && grep -qF 'verdict_comments()' docs/CONTRIBUTING.md && grep -qF 'register_text()' plugins/factory/README.md
```

## Retag wording gone

R24 (nit 2026-12-25-3): `/sdlc:idea` has no retag, so its Step 4 preview list names none.

```sh
! grep -qi 'retag' skills/idea/SKILL.md
```

## Close deletes each nit

R25 (nit 2026-12-25-4): the ranking section says close takes each nit out, not ship.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "line, and close takes each out of the register in the change's \`Close\` commit" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'line, and ship deletes each.'
```
