# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The plan's build-time exceptions are gone

R7: only putting `first_build()` or `upgraded_build()` back could fail it.

```sh
! git grep -n -e 'first_build' -e 'upgraded_build' -- scripts plugins
```

## The builder's plan is its choice

R10: the builder prompt's plan section, its departs rule, its upgrade paragraph and its report
line, which only a revert of the prompt could bring back; the section is shorter than at the base.

```sh
f=plugins/factory/agents/builder.md
flat=$(tr -s '[:space:]' ' ' < "$f")
! printf '%s' "$flat" | grep -q 'Before any code, write' &&
! printf '%s' "$flat" | grep -q 'When the build departs from `plan.md`' &&
! printf '%s' "$flat" | grep -q 'rewrite `plan.md`' &&
printf '%s' "$flat" | grep -q 'A `plan.md` in the change folder is your choice' &&
printf '%s' "$flat" | grep -q 'kept short, naming its files under `## Files to change`' &&
printf '%s' "$flat" | grep -q 'the reviewers and the approver work from the spec, the diff and the reviews' &&
printf '%s' "$flat" | grep -q 'what changed in `plan.md` when there is one' &&
before=$(git show "$SDLC_BASE:$f" | awk '/^## First:/{s=1;next} /^## /{s=0} s' | wc -w) &&
after=$(awk '/^## First:/{s=1;next} /^## /{s=0} s' "$f" | wc -w) &&
test "$after" -lt "$before"
```

## Agents read plan.md as optional

R11: each agent that reads `plan.md` reads it only when there is one, and the run prompts and the
factory's upgrade messages no longer order one written.

```sh
a=plugins/factory/agents
for f in approver arbiter reviewer-code reviewer-docs reviewer-test; do
  tr -s '[:space:]' ' ' < "$a/$f.md" | grep -q 'plan.md`[^.]*when there is one' || exit 1
done
flat=$(tr -s '[:space:]' ' ' < "$a/approver.md")
printf '%s' "$flat" | grep -q 'in a way nothing in the folder explains' &&
! printf '%s' "$flat" | grep -q 'in a way `plan.md` doesn.t explain' &&
printf '%s' "$flat" | grep -q 'Rollback where there is one, else from the paths actually touched and the reviews' &&
tr -s '[:space:]' ' ' < "$a/reviewer-test.md" | grep -q 'its Verification included' &&
tr -s '[:space:]' ' ' < "$a/reviewer-test.md" | grep -q 'Tests section when there is one' &&
! grep -q 'plan\.md' plugins/factory/prompts/build.md &&
! grep -q 'plan\.md against it' plugins/factory/scripts/factory.py &&
! grep -q 'rewrites plan\.md' plugins/factory/scripts/factory.py
```

## The docs say the plan is the factory builder's choice

R12: each doc that says what a Tier 2 owes, or what upgrade scaffolds, says a factory build's plan
is its builder's choice and a hand-built Tier 2 still owes one.

```sh
has() { tr -s '[:space:]' ' ' < "$1" | grep -q "$2"; }
has AGENTS.md 'a factory build.s plan is its builder.s choice: only a build by hand owes it' &&
! has docs/REFERENCE.md 'but while the factory is still writing it' &&
has docs/REFERENCE.md 'for a change built by hand. A factory build.s plan is its builder.s choice' &&
has docs/REFERENCE.md 'scaffolds `spec.md` alone' &&
has guide/process.md 'A Tier 2 change built this way owes `plan.md`' &&
has guide/process.md 'A change the factory builds is the exception: its plan is its builder.s choice' &&
has plugins/factory/README.md 'A `plan.md` is the builder.s choice' &&
has plugins/factory/README.md 'no plan is read by you in plan mode first' &&
has plugins/factory/README.md 'keeping a plan the builder wrote and scaffolding none' &&
has plugins/factory/README.md 'and a `plan.md` if it helps' &&
has plugins/factory/skills/build/SKILL.md 'A `plan.md` is the builder.s choice' &&
has skills/status/SKILL.md 'a factory build owes no plan' &&
has docs/FEATURES.md 'to `plan.md` for a Tier 2 built by hand' &&
has docs/FEATURES.md 'a factory build.s plan its builder.s choice' &&
has docs/FEATURES.md 'owed by a build by hand, the builder.s choice under the factory'
```
