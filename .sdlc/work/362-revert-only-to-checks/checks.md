# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The spec-writer sends a revert-only requirement to checks.md

Only removing the sentence from the prompt could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'names a `checks.md` section as its check, never a new test in the suite'
```

## The spec template asks the same

Only removing the clause from the template could fail it.

```sh
tr -s '[:space:]' ' ' < templates/spec.md | grep -qF 'names a `checks.md` section, never a suite test'
```

## The spec skill asks the same

Only removing the clause from the skill could fail it.

```sh
tr -s '[:space:]' ' ' < skills/spec/SKILL.md | grep -qF 'names a `checks.md` section, never a suite test'
```

## reviewer-test asks for checks.md even when the spec names the test

Only removing the clause from the prompt could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-test.md | grep -qF "a CHANGE even when the spec's requirement names that test"
```

## The builder writes checks.md over a spec's suite test, and says so

Only removing the sentence from the prompt could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'write the `checks.md` section instead, and say so in your report'
```
