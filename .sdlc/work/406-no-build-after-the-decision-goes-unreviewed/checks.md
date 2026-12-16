# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The build skill says what an answer after the decision does

The paragraph is prose in a skill (406 R9): only an edit that takes it out could fail this.

```sh
span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' '; }
span | grep -qF 'An answer after the decision.' && span | grep -qF '`decided` refuses once `decision.md` is in' && span | grep -qF '`/sdlc-factory:decide <NNN>` records and asks that line after handback' && span | grep -qF 'an ESCALATE goes back to build instead'
```

## The factory README says what an answer after the decision does

Both sentences are prose in the README (406 R10): only an edit that takes them out could fail this.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A default you answer after the approver'"'"'s decision never resumes the builder' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A builder report written after the approver'"'"'s decision is a `stop` too' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'its way out is `/sdlc:ship <NNN>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`/sdlc-factory:decide NNN` records and asks it after handback, while an ESCALATE goes back to build instead'
```
