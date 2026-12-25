# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The pull-request refusal is retired

R1: `pr_mode_refusal()` and `PR_MODE` are gone with their six callers and the test that pinned
them; only a revert brings a name back.

```sh
! git grep -n -E "pr_mode_refusal|PR_MODE" -- plugins/factory/ tests/test_land.py
```

## The docs say the factory proposes through pull requests

R22: the retired sentences are gone, and REFERENCE.md, the factory README, AGENTS.md and the land
skill name the train's proposing and its `wait` step; only a deliberate edit undoes it.

```sh
! git grep -n -E "The factory doesn't land this way|The factory lands nothing this way" -- docs AGENTS.md plugins/factory/README.md &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**A factory landing.**' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'A factory train proposes one change at a time' &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'A factory train proposes this way' &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'proposes where `land` is `"pr"`' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`MERGE_WAIT` (3600)' &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'a train stopped at `wait` is no stop' &&
grep -qF 'read `pr.md` too' plugins/factory/skills/land/SKILL.md &&
grep -qF -- '- **`wait`**' plugins/factory/skills/land/pr.md &&
grep -qF -- '- `wait`:' plugins/factory/skills/land/resume.md &&
tr -s '[:space:]' ' ' < plugins/factory/skills/autopilot/SKILL.md | grep -qF 'proposes the rest in batches as pull requests'
```
