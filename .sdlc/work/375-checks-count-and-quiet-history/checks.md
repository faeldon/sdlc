# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The code reviewer counts a checks.md check as a requirement's proof

The wording is prose in an agent prompt; only rewording it back could fail this.

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF "unless only a revert could fail it and the change's \`checks.md\` holds the check that proves it: then it is covered, and you never ask for a suite test for it" && tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF 'Required one (a requirement with no code, or with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)'
```

## The approver reads a sound checks.md section as a requirement's test

Both of the approver's "requirement with no test" lines are prose; only rewording them back could
fail this.

```sh
test "$(tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -oF 'a requirement with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)' | wc -l | tr -d ' ')" = 2 && tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A requirement a sound `checks.md` section proves has its test: no look and no ESCALATE on that ground.' && ! tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'a requirement with no test'
```
