# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## A refused post prompt is a no

R6: Step 4's prose says the harness's prompt follows the skill's yes and that refusing it is the
no; only a deliberate edit of the skill's wording could remove it.

```sh
grep -qF 'sdlc.py post-review <n> --key <key>' skills/review-pr/SKILL.md
grep -qzE 'A[[:space:]]+prompt[[:space:]]+the[[:space:]]+person[[:space:]]+refuses' skills/review-pr/SKILL.md
grep -qzE 'or[[:space:]]+a[[:space:]]+refused[[:space:]]+post[[:space:]]+prompt' skills/review-pr/SKILL.md
```

## REFERENCE says which modes ask

R8: the paragraph on the post in REFERENCE's section on `/sdlc:review-pr` names each permission
mode and the new command; only a deliberate edit of that prose could drop one.

```sh
grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | grep -qF '`acceptEdits`'
grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | grep -qF '`dontAsk`'
grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | grep -qF '`bypassPermissions`'
grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | grep -qF '`auto`'
grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | grep -qF 'post-review'
```

## The maps name post-review

R11: the process map's `/sdlc:review-pr` node calls `post-review`, and the feature map's entry
says Claude Code asks before the post; only a deliberate revert could drop either.

```sh
grep -F 'reviewpr["/sdlc:review-pr<br/>calls:' docs/PROCESS.md | grep -qF ', post-review<br/>'
grep -F '**`/sdlc:review-pr`**' docs/FEATURES.md | grep -qF 'Claude Code asks before the post'
```
