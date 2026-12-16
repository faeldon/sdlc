# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## REFERENCE.md names the audit vet, never check

Only an edit putting the old name back, in a sentence that says what the audit reports, could fail it.

```sh
! grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md && grep -qF 'never a `vet` problem' docs/REFERENCE.md
```

## The factory README's risk signals name behind and a person's step

Only a revert of the list could drop the two signals.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch'
```

## The factory README's config block puts mode above [light]

Only a revert could move `mode` back under the `[light]` header.

```sh
awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{exit !(m && l && m < l)}' plugins/factory/README.md
```

## The checks template says a factory landing runs prechecked checks only as stacked

Only a revert of the note could drop it; the builder brief's copy is pinned by the suite.

```sh
tr -s '[:space:]>' ' ' < templates/checks.md | grep -qF 'already passed only as stacked in its train'
```

## The spec-writer names a test or check

Only a revert could put back the bullet that contradicts the check rule below it.

```sh
grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md
```

## REFERENCE.md's guard bullet gives the mention advice

Only a revert of the bullet could drop it.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reword it so the step'"'"'s name isn'"'"'t in command position'
```
