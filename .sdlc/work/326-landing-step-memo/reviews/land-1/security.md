VERDICT: PASS

## Notes

**Trust boundaries.** This change adds no new input, no way to run anything new, no dependency and no model-facing surface. The only risk is tampering, or a wrong decision from a stale read: a landing step trusting a kept ref answer after something moved the ref, then committing, rebasing or resetting against the wrong commit. I checked every place in the four memo'd steps (`land`, `gate --land`, `land-verdicts`, `land --close`) where a process starts:

- **`landing._git_run()`** empties the memo before anything `_git_class()` counts as a write. That covers the commit, both `--amend`s, both `rebase --onto`s, both `rebase --continue`s and `reset --keep`. The binary `show` and `cat-file blob` reads are never kept.
- **`_run_check()`** now empties the memo before the host's check or build runs. A hook that moves a ref is therefore seen, and `_tree_hashes()` before and after the check reads fresh answers.
- **`cmd_gate()`** empties the memo once its slot is taken. Nothing kept from before the wait is used after another worktree's close.
- **The memo's lifetime** is unchanged: `git_memo()`'s `finally` empties it on every exit, and each step under `train --run` is its own process.

**The landing round's own edit.** The only conflict was the `_run_check()` docstring (from 323, `482ce153`), and it was resolved in the text alone. 323's corrected wording is kept, 326's sentence about emptying the memo is added, and the `_git_forget()` call is still in place at `factory.py` around line 5679. Apart from that one combined docstring, the code diff against `2417262…` is identical to round 1's, which I passed.

**Error handling.** `_land_commit()` now checks `returncode` instead of catching `CalledProcessError`. It still reports git's own output cut to the last 500 characters, and its new fallback (`git exited N`) leaks nothing. No secrets appear in the diff or the change's artifacts.

**Checked:**
- `intent.md`, `build/land-1.md`, `decision.md` and my round-1 review.
- The whole code diff of `factory.py` and `landing.py` from `2417262…` to `HEAD`.
- The landing gate record `build/land-1.gate.md`: PASS, full `./check.sh`, exit 0, tree unchanged.

There is no `decisions.md`. I ran no tests.
