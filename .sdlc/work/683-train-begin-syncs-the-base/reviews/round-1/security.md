Still reviewing: I've read the diff and the gate record and checked the pull's guards. My verdict follows.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches**
1. **The remote's base branch flowing into the local base.** `train --begin` now pulls it under `land = "pr"`, through the new `sdlc.py pull-base`. The rule for when the base may move is still `closing.pull_base()`'s alone, and this change doesn't edit it. The base moves only forward, by `merge --ff-only`, only to a tip already fetched and checked again under `_main_lock()`. The main checkout must have the base out, with no uncommitted tracked changes. A diverged, ahead or unreadable base is left as it is. In this repo read in place, a range touching `RUNNING_CODE` is also left for the person. So nothing of the person's can be overwritten or lost (Tampering), and autopilot's own code can't change under it in this repo.
2. **Text from git relayed into the session.** `pull_line()` gives only short SHAs, counts and a `why`. It never includes commit subjects, so a teammate's commit message can't reach the model as instructions. In `pr_refusals()`, the `; pull-base: …` text is folded onto one line with `split()`/`join` and emitted as JSON, with no shell or template in the path.
3. **Permissions.** `pull-base` is not in `READ_ONLY`, `ALLOW_RULES` or any skill's `allowed-tools` (grep found it only in `HELP_ORDER` and its own definition). It runs only behind a prompt, or behind the landing's yes when begin runs it. It asks `trunk_refusal()` before anything else.
4. **Fails closed.** If `pull-base` can't run, or its output can't be read, `_begin_pull()` returns a `left` entry rather than passing silently. pr-check's `base branch` line then still refuses, with the pull's line beside it. `behind_ok` is passed only by `land-check`. `train --begin` and `land --close` call `pr_refusals()` without it, so a base that is still behind after the pull refuses as before. `behind: True` is set only on the line for a base that is only behind, never on one that is ahead or diverged.
5. **Order in `_train_begin()`.** The pull runs after `by_refusal()` and after the check that no train is live (`TRAIN_LIFECYCLE["begins"]`), so it can't move the base under a live train. The tip is read after the pull, so the pull isn't counted as a move.

**Checked and judged acceptable (Info)**
- **The base can move between the question and begin.** Begin may bring in commits the landing question's preview never showed, for example a teammate's change to `.sdlc/config.toml`. Those commits are already merged on the remote's base, and a manual pull would have brought them in as well. Under `land = "pr"`, the deploy and cleanup the yes named are compared again by `_covered()`/`_approved()` before close runs them, so a changed `land_deploy` or `close_cleanup` is asked about, not run under the old yes. The spec raises this in its questions, and I agree it isn't a security finding.
- **`pull-base` has no train-live check of its own.** A person running it by hand during a train moves the base, as `new --worktree`, `base` or a manual `git pull` already could. The train reads that as a counted move. Nothing new is exposed: `pull-base` does strictly less than `base`, which already pulls.
- **`survey`'s positional `path`.** It is only another way to give what `--paths` already takes, so `retro.cmd_survey()` sees no new kind of input. argparse treats an argument starting with `-` as an option, not a path.

**Done well:** the change reuses `pull_base()` rather than adding a factory-side fetch, so the factory still makes no network git call of its own. The new command stays out of `READ_ONLY`/`ALLOW_RULES`. A pull that fails leads to pr-check's refusal, never past it.

**What I read and ran:** `intent.md`, `spec.md`, `git status`, the diff of `scripts/` and `plugins/factory/`, the skills, `closing.pull_base()`, `sdlc.trunk_refusal()`, `sdlc.pull_line()`, and the ordering in `_train_begin()`. I checked with grep that `pull-base` isn't in any allow list. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round). I ran no tests.
