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

## setup drafts the pull request defaults

R10: what setup drafts with a `pr` answer, and asks once on a repo already on `pr`, is prose in
the skill's side file, which only a revert of those lines could lose.

```sh
grep -qF 'pr_defaults' skills/setup/drafts.md
grep -qzE 'direct[[:space:]]+=[[:space:]]+"admin"' skills/setup/drafts.md
grep -qzE 'direct[[:space:]]+=[[:space:]]+"none"' skills/setup/drafts.md
grep -qzE 'auto-merge[[:space:]]+waits[[:space:]]+on' skills/setup/drafts.md
grep -qzE 'Should[[:space:]]+an[[:space:]]+admin[[:space:]]+also[[:space:]]+be[[:space:]]+offered' skills/setup/drafts.md
```

## setup's WAIT names the GitHub change

R11: the clause in setup's question, its preview, the run after the commit and the report are
the skill's prose, in `SKILL.md` and its *The auto-merge clause* section in `drafts.md`, which
only a revert could lose.

```sh
grep -qF 'allow-auto-merge' skills/setup/SKILL.md
grep -qzE 'who[[:space:]]+may[[:space:]]+land[[:space:]]+directly' skills/setup/SKILL.md
grep -qzE '##[[:space:]]+The[[:space:]]+auto-merge[[:space:]]+clause' skills/setup/drafts.md
grep -qzE '`offer`[[:space:]]+goes[[:space:]]+into[[:space:]]+`<commit>`' skills/setup/drafts.md
grep -qzE "git[[:space:]]+can't[[:space:]]+undo[[:space:]]+it" skills/setup/drafts.md
grep -qzE 'sdlc\.py[[:space:]]+allow-auto-merge' skills/setup/drafts.md
grep -qzE 'turns[[:space:]]+the[[:space:]]+setting[[:space:]]+on[[:space:]]+at[[:space:]]+once' skills/setup/pull-request.md
```

## the docs name the pull request defaults

R12: REFERENCE.md's landing, switch and update paragraphs and CONTRIBUTING.md's tracker list are
prose only a revert could lose.

```sh
grep -qzE 'Unset,[[:space:]]+or[[:space:]]+`"none"`,[[:space:]]+nobody[[:space:]]+may' docs/REFERENCE.md
grep -qzE '"none"[[:space:]]+or[[:space:]]+unset[[:space:]]+=[[:space:]]+nobody' docs/REFERENCE.md
grep -qF '`pr_defaults`' docs/REFERENCE.md
grep -qzE 'allow-auto-merge`[[:space:]]+after' docs/REFERENCE.md
grep -qzE '`auto-merge[[:space:]]+waits[[:space:]]+on`' docs/REFERENCE.md
grep -qzE 'offered[[:space:]]+the[[:space:]]+same[[:space:]]+defaults[[:space:]]+once' docs/REFERENCE.md
grep -qzE '`direct`[[:space:]]+question' docs/REFERENCE.md
grep -qzE '`merge_requirements\(base,[[:space:]]+timeout\)`' docs/CONTRIBUTING.md
grep -qF '`allow_auto_merge(timeout)`' docs/CONTRIBUTING.md
```
