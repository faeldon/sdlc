# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## show the details in the build and land WAITs

R8: each WAIT asks the short `question`, prints `details` whole on `show the details` and asks the
same dialog again without rerunning its command, and takes an answer in `typed`; only an edit
undoing the skill's wording could fail it.

```sh
for s in build land; do f=plugins/factory/skills/$s/SKILL.md; tr -s '[:space:]' ' ' < "$f" | grep -qF '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`details` whole, exactly as printed, then asks the same dialog again' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'It writes nothing and approves nothing.' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'typed, is taken as that answer' && grep -qF '> `Approve, on the full terms show the details prints? (yes' "$f" || exit 1; done
```

## the shape is documented

R9: the factory README states the shape in one paragraph, and AGENTS.md's skills invariant names
`show the details`; only removing that text could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Short questions, the full terms one answer away.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Your yes approves the details whether or not you opened them.' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'on `typed`, and still taken when typed' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the dialog offers `show the details`, which prints them and asks again'
```
