VERDICT: PASS

## Notes

I found nothing Critical or High. The change only cuts how many times a reading calls git. It adds no new input from outside, no shell, no new file and no cached answer, and the reading's decision rules are unchanged.

**Trust boundaries the diff touches.** Each is git output the factory reads back (a commit message, a blob, worktree list output, `--git-path` output), and in each the source is still git.
- **`_landing_commit()`** (`landing.py:3025`): the tip's message and its `intent.md` now come from one `git show -s --format=%B%x00 <sha> <sha>:<path>`.
  - **Spoofing.** Splitting at the first NUL is sound, because git won't store a commit message that contains a NUL. So a crafted message can't push text into the intent half. A NUL inside the intent file only lands in `intent`, where it is harmless.
  - **Tampering.** A message that writes `Sdlc-Landed:` itself is no easier to forge than before: the old code ran the same text check. The added `body.strip()` only trims whitespace at the ends, and the check still needs a line break before the trailer.
  - **Missing intent.** When the intent file is missing, git exits non-zero and the function returns `None`. Before, an empty intent gave a stage that wasn't `shipped`, so also `None`.
  - **Argument injection and the memo.** `head` comes from `rev-parse` and `name` from the train's state; both are passed as arguments to git, never through a shell. The memo key holds the commit id, so no write can make a kept answer stale, which fits the memo's rule from 385.
  - I checked the split in a scratch repo: `git show -s --format=%B%x00 HEAD HEAD:i.md` prints the message, a NUL, a newline, then the blob. The `strip()` calls account for the extra newline.
- **`_change_checkouts()`** (`landing.py:3293`): the branch now comes from the same `worktree list --porcelain` that `_all_checkouts()` reads. That is the same source `branch --show-current` reads in each checkout (the worktree's HEAD). Only detached checkouts, such as one mid-rebase, still fall back to `current_branch()`.
  - A checkout whose folder is gone is now skipped. Before, git run there failed and the checkout had no branch, so the result is the same. Every branch still has to match `DIR_RE` before the train uses it.
  - Nothing new decides which checkout a later write goes to.
- **`_rebasing()`** (`factory.py:839`): two `--git-path` values are now asked in one `rev-parse` and read one per line. The order (`rebase-merge` first) and the handling of relative paths are unchanged. A git dir path with a newline in it could split wrongly, but only the repo's owner chooses that path, so this is not exploitable.

**Secrets and data.** The diff and the change folder hold no secrets, tokens or home-directory paths; I grepped everything in the folder except the evidence records. `notes.md` names the machine type ("Apple M1 Max"), which is not sensitive.

**Dependencies.** None added.

**Destructive operations.** None added. The new test `test_a_carried_fix_already_made_is_done_with` (R8) checks a cleanup that already exists: `runs/land-fix-carried` is gone from the worktree and from both landed trees. It adds no new deletion.

**Nothing kept between processes.** The diff adds no module-level variable and no state key, so R6 holds as far as security goes.

**What I checked and ran.** I read `intent.md`, `spec.md`, `decisions.md` (one answered decision, about R1's check, with no security bearing), `checks.md` and the full diff, plus `_git_call()`, `_git()`, `worktrees()` and `_all_checkouts()` in `factory.py`. I ran the scratch-repo check of how `git show -s` prints a commit and a blob together. I did not run the gate: `build/round-1.gate.md` records `./check.sh` passing (exit 0, 502.2s).

**Done well.** Each cut keeps the old answer for every failure path, and the merged `show` stays inside the memo's commit-keyed rule.
