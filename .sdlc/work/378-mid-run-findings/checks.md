# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## Docs name directions, findings and the amendment

R17: the factory README and REFERENCE describe `tell`, the `- FINDING:` line, the `add a
requirement:` answer and autopilot's two holds, and AGENTS.md names `amend` beside `move` and
`tell` as the person's write; only a revert of those paragraphs could take them out.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '--to direction' && \
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '- FINDING:' && \
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'add a requirement:' && \
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'factory.py amend' && \
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a finding no person has seen' && \
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a requirement only the person adds' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '--to direction' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '- FINDING:' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'add a requirement:' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'factory.py amend' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a finding no person has seen' && \
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a requirement only the person adds' && \
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit' && \
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- "\`tell\` is the person's write"
```

## REFERENCE drops the redundant version clause

R18 (nit 2026-12-14-28): REFERENCE's fallback list says only "a `claude` older than 2.1.346", the
clause about a Bash `allow` rule below that version gone; only a revert could bring it back.

```sh
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'which no finding covers' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'a `claude` older than 2.1.346, or one a session'
```
