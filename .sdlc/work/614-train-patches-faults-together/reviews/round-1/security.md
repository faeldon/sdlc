Review done: I checked the aside path, the pair's guards, the marshal's two-change proof, the arbiter's mend and the handback facts. Writing the verdict.

VERDICT: PASS

## Notes

**Where untrusted data enters, and what it can reach**

- **The marshal's ruling (model output) → which changes get patched and which round skips its own gate.**
  - `marshal_check()` matches every name against the train's live changes. It refuses more than `PAIRED_FAULTS` names and the same change named twice.
  - `_fault_proof()` accepts an `EVIDENCE:` line only if it is a whole line of the red output and at least `EVIDENCE_MIN` long. The line then has to prove exactly one of the two changes, either by that change's own vouched reds or by a path only that change edits.
  - The worst a hostile or wrong ruling can do is pair two rounds. Then the upper round has no round gate of its own, but the tip's landing gate still runs before anything lands. The relaxed loop rule (R9) is still capped by `TRAIN_PATCHES`. No escalation.
- **Pair and tip markers on disk → reads that drive what the train does.**
  - The `PAIRED-ABOVE:`, `PAIRED-BELOW:` and `GATE: tip` lines and the aside record are all read through `patch_asks()`, `done_record()` and `patch_state()`. All three require the records ledger to vouch for the record.
  - A builder or reviewer agent can't fake a pair or a tip-gated round by writing one of these files.
- **Autopilot.**
  - `train --patch` and `--aside` are refused under autopilot, both in `_train_command()` and again in `_train_aside()`.
  - `pair_open()` and `_pair_rerun()` check for a train that patches (`TRAIN_PATCHERS`). `--aside` also needs the last reading to have named it (`mine["aside"]`).
  - This keeps `NO_PATCH_AUTOPILOT` in force.
- **Prompts.**
  - The `paired` part puts the lower change's evidence lines into the upper builder's prompt. Those lines are host test output the builders already read in the gate file.
  - `prompt_part()` fills placeholders once with `Template.substitute` and never re-reads the filled values for placeholders. No new injection surface.
  - The arbiter's mend sends the arbiter only the reader's problems with its own `verified.md`.
- **Handback facts (`landing_facts()`).**
  - Branch names come from the worktree list and are checked against `DIR_RE`. `cpu_reading()` uses only `os.getloadavg()` and the PSI file, never a subprocess.
  - `gate_queue_at(drop=False)` keeps the read side-effect free. Nothing secret is printed: only change names, steps and shared paths.

**Medium: `--aside` passes git paths as pathspecs, not literal paths**

- **Where:** `plugins/factory/scripts/train.py:1448-1462`, in `_set_aside()`. Four git calls get the round's paths after `--`: the `ls-tree` listing, the `checkout <BASE-TREE>`, and both `rm --cached` calls.
- **The problem:** git reads each path as a pathspec. A path holding `*`, `?` or `[` (for example a Next.js route such as `app/[id]/page.tsx`), or starting with `:(`, can match other paths.
  - `checkout` and `rm --cached` would then act on files outside the round's diff. Only one area holds files that differ from `BASE-TREE` without being in that diff: the change folder's own records. A broad enough match would put them back or unstage them.
  - `--aside` would also report success while leaving set-aside code in place. That code would become part of the next round's base.
- **Why it isn't High:** it needs an odd filename from the change's own build or round, it stays inside that change's worktree, the undo is printed, and the tip gate still runs before anything lands.
- **Fix:** add `--literal-pathspecs` to each of these calls, as `landing._stage()` does (`landing.py:3122`, from 456) and as `closing.py` does throughout.

**Low**

- **The undo only lasts until git prunes.** `ASIDE-TREE:` is an unreferenced tree, so its undo works until `git gc` prunes it, two weeks by default. The spec says so, and the record holds the hash. Acceptable, but the printed undo could say it expires.

**Info**

- `_set_aside()` writes its aside record only after the ledger vouches for it, as other records do. It reads paths only from git's own `-z` listing and removes added files by their git-relative paths, which can't contain `..`. The printed undo quotes paths with `shlex.quote`.
- `_train_patch()` checks both rounds can open (`check_only`) before writing either ask record. If the second write still fails, the output names the one already opened (`opened`). That is not a security concern, but it is a half-open pair the reading has to handle. R11 covers reading it from the records.

**What I checked and ran**

- I read `intent.md`, `spec.md`, `decisions.md` and the gate record `build/round-1.gate.md`: `PASS`, `Scope: round`, exit 0.
- I read the diffs of `train.py`, `patch_round.py`, `factory.py`, `machine_pool.py`, `landing.py`, `run_records.py` and the marshal and patch prompts.
- I read the existing `_patch_diff()`, `worktree_tree()`, `_git_z()`, `patch_asks()`, `train_rounds()`, `prompt_part()` and `cpu_reading()`.
- I grepped for `--literal-pathspecs` across the scripts to find where the codebase already uses it.
- I ran no tests and not the gate.
