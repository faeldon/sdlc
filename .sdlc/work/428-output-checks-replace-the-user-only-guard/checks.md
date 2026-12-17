# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## No guard left

R10: the guard's script, its test and its hook are gone, and nothing tracked outside the change
folders and the retrospectives names them; only putting them back could fail it.

```sh
test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
```

## Consent and output checks documented

R11: each doc carries its new sentence; only a revert of the docs could fail it.

```sh
tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'The plugin ships one hook' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Output checks: `artifact_gaps()`.**' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's one hook is in" && grep -qF '**`output checks`**' docs/FEATURES.md && grep -qF '**`Sdlc-ByHand`**' docs/FEATURES.md && ! grep -q 'scripts/guard.py' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'the script checks what each step publishes or commits'
```
