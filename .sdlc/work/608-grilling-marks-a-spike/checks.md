# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Grilling writes the marked line

R1: the idea skill's template shows the tagged bullet, and the grilling says when to mark one and
how it is filed; only an edit to the prose could take either out.

```sh
tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -qF -- '- (needs a spike: <what would settle it>) <decision>? Recommended, not decided:' && tr -s '[:space:]' ' ' < skills/idea/grill.md | grep -qF 'only trying it (whether a thing is possible at all, which of two approaches holds up, how a Claude Code built-in behaves)' && tr -s '[:space:]' ' ' < skills/idea/grill.md | grep -qF 'one only trying could settle keeps its mark, the bullet opening with `(needs a spike: <what would settle it>)`' && tr -s '[:space:]' ' ' < skills/idea/grill.md | grep -qF 'One the person decided in a round is decided, with no mark.'
```

## The build skill says the offer

R9: S1 says what to do with `spike_offer`: name each question, what settles it and its command, in
a session of the person's own, then end the turn before S2; `go on` and `--without-spike` go on.

```sh
f=plugins/factory/skills/build/seed.md; t=$(tr -s '[:space:]' ' ' < "$f"); for s in 'With a `spike_offer`, `seed` wrote nothing: say the offer and end the turn**, before S2' 'its `command`, which the person runs from the main checkout in a session of their own, never this one' '`/sdlc-factory:build <ids>` after the spike brings in its findings' 'replying `go on`, or running `/sdlc-factory:build <ids> --without-spike`, builds without the spike' 'On `go on`, run S1 again with `--without-spike`.' 'add it to `seed`'"'"'s.'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "missing: $s"; exit 1; }; done
```

## A feasibility question stops the filing

R10: a decision needing a spike that decides whether to file at all stops the grilling, nothing
filed, and the person tries it in a session of their own, then runs `/sdlc:idea` again.

```sh
tr -s '[:space:]' ' ' < skills/idea/grill.md | grep -qF 'A decision that needs a spike, whose answer decides whether the idea is worth filing at all:** the grilling stops there, and nothing is filed. Say so, naming the decision and what would settle it: the person settles it by trying, in a session of their own, then runs `/sdlc:idea` again with what that showed.'
```

## The docs say the offer

R11: REFERENCE.md's notes paragraph and its build row, and the factory README's seed paragraph and
spike bullet, say the mark, the offer and `--without-spike`; the two comments say the script reads
two fixed shapes.

```sh
r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); m=$(tr -s '[:space:]' ' ' < plugins/factory/README.md); printf '%s' "$r" | grep -qF 'One only trying could settle opens its bullet with `(needs a spike: <what would settle it>)`' && printf '%s' "$r" | grep -qF 'stops `seed` before the folder: it writes nothing and offers `/sdlc-factory:spike <id>`, and `go on` or `--without-spike` builds without it' && printf '%s' "$m" | grep -qF 'the supervisor offers `/sdlc-factory:spike <id>`, to run in a session of your own' && printf '%s' "$m" | grep -qF '`/sdlc-factory:build <id> --without-spike`, builds without it' && printf '%s' "$m" | grep -qF 'is offered one by `/sdlc-factory:build <id>`, which writes nothing then' && grep -qF 'reads two fixed shapes in them, a spike mark and a spike'"'"'s heading (608)' scripts/run_records.py && grep -qF 'reads two fixed shapes in them, a spike mark and a spike'"'"'s heading (`spike_marks()`,' plugins/factory/scripts/factory.py
```
