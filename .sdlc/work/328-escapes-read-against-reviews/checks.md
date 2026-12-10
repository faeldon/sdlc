# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The review doc names the four recurring kinds of escape

The bullets are prose in `.sdlc/REVIEW.md`, which no test reads for its content, so only a revert
of them could fail this.

```sh
tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**A commit that stages what the change didn't write.**" && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**Two versions of the plugin's code in one run.**"
```

## The guide for every host is unchanged

The recurring kinds are this repo's alone; `guide/review.md` holds what any host could use, and
this change leaves it as the base branch has it.

```sh
git diff --quiet HEAD -- guide/review.md
```
