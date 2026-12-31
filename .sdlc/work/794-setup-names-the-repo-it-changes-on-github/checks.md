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

## The clause uses the script's words

R7: the preview, the command's `--repo` and Step 2's line are prose in a skill's side file, which
only a revert of that prose could undo.

```sh
grep -qF 'auto_merge.preview' skills/setup/drafts.md
grep -qzE 'sdlc\.py[[:space:]]+allow-auto-merge[[:space:]]+--repo[[:space:]]+<repo>' skills/setup/drafts.md
grep -qzE 'turned[[:space:]]+on[[:space:]]+in[[:space:]]+<repo>[[:space:]]+with[[:space:]]+your[[:space:]]+yes' skills/setup/drafts.md
grep -czE 'for[[:space:]]+the[[:space:]]+whole[[:space:]]+repo' skills/setup/drafts.md | grep -qx 0
```

## Auto-merge without a commit

R8: Step 5's sentence settling the no-commit case is prose only a revert could remove.

```sh
grep -qzE 'write[[:space:]]+runs[[:space:]]+whenever[[:space:]]+the[[:space:]]+chosen[[:space:]]+yes[[:space:]]+carried[[:space:]]+`offer`,[[:space:]]+whether[[:space:]]+or[[:space:]]+not[[:space:]]+`setup-commit`[[:space:]]+ran' skills/setup/drafts.md
grep -qzE 'still[[:space:]]+runs[[:space:]]+when[[:space:]]+Step[[:space:]]+4.s[[:space:]]+`--check`[[:space:]]+refused[[:space:]]+and[[:space:]]+the[[:space:]]+yes[[:space:]]+approved[[:space:]]+no[[:space:]]+commit' skills/setup/drafts.md
```

## Step 6 names the repo

R9: Step 6's report naming the repo and the no-commit case is prose only a revert could remove.

```sh
grep -qzE 'whether[[:space:]]+auto-merge[[:space:]]+will[[:space:]]+work[[:space:]]+in[[:space:]]+`<repo>`' skills/setup/drafts.md
grep -qzE 'changed[[:space:]]+on[[:space:]]+GitHub[[:space:]]+in[[:space:]]+`<repo>`[[:space:]]+while[[:space:]]+the[[:space:]]+files[[:space:]]+stay[[:space:]]+uncommitted' skills/setup/drafts.md
```

## The docs name the repo

R11: the reference's clause and the tracker interface's shapes are prose only a revert could undo.

```sh
grep -qzE 'Allow[[:space:]]+auto-merge"[[:space:]]+in[[:space:]]+<owner/name>.s[[:space:]]+settings' docs/REFERENCE.md
grep -qzE 'allow-auto-merge[[:space:]]+--repo[[:space:]]+<owner/name>' docs/REFERENCE.md
grep -qzE 'with[[:space:]]+or[[:space:]]+without[[:space:]]+setup.s[[:space:]]+commit' docs/REFERENCE.md
grep -qzE 'delete_branch,[[:space:]]+repo,[[:space:]]+signed_in' docs/CONTRIBUTING.md
grep -qzE 'allow_auto_merge\(repo,[[:space:]]+timeout\)' docs/CONTRIBUTING.md
grep -qzE 'writing[[:space:]]+to[[:space:]]+that[[:space:]]+repo[[:space:]]+alone' docs/CONTRIBUTING.md
grep -czE 'allow_auto_merge\(timeout\)' docs/CONTRIBUTING.md | grep -qx 0
grep -czE 'allow_auto_merge\(timeout\)' docs/REFERENCE.md | grep -qx 0
```
