VERDICT: PASS

## Notes

**Trust boundaries the diff touches**
- **The resolver's output.** The resolver is a model agent. What it leaves in a change's worktree is untrusted, and `resolve --continue` judges it.
- **The train's state.** `TRAIN_STATE` lives in the git common dir. Landing commands rewrite it through `_train_fail()` and the new `_train_cleared()`.
- **Two agent briefs.** `resolver.md` and `builder.md` are prompt text only. They are not a control: the script's refusal still enforces the rule.

**STRIDE, briefly**
- **Tampering and elevation (a loosened resolution check).** The check is not loosened. Every stray path is still refused. `_sed_backups()` only splits the stray list so the refusal can describe each part. Before a path counts as a backup, it must be untracked and named exactly as a conflicted or moved file plus `-E`, `-e` or `.bak`. A resolver that plants `README.md-E` on purpose is still refused.
- **Elevation (clearing a refusal undoes a control).** `_train_cleared()` acts only while `train_live()` names the change, so an ejected or landed change is never brought back. This meets the intent's rule that an ejection is never undone. It clears `fault` only when `fault_cause == "refusal"`, so a `gate` or `review` fault is left alone.
  - `cmd_land` clears only when `landing_` is true, meaning it made a commit on this run. A rerun on an already-committed change does not clear anything.
  - `cmd_resolve` clears only after a rebase that finished, past the stray and register checks.
  - A stale `land` refusal cleared by a later `resolve` is harmless, because the commit already exists by the time a change stacks. The gate still runs at the tip afterwards, so nothing skips the gate.
- **Repudiation.** The refusal stays in the folder's land-step record (`_record_land(..., "stop", …)`), so clearing `failed` in the train's state erases no history.
- **Information disclosure, denial of service.** Nothing new. The refusal names repo paths only.
- **Destructive operations.** The script deletes nothing. D1 (name only, never delete) is the safer choice: a real file named `foo-e` beside `foo` is never at risk.

**Medium, Low and Info**
- **Low:** The suggested `rm -- {paths}` is built by joining paths with spaces, without quoting. A conflicted path with a space or a shell metacharacter would give a wrong or unsafe command if someone pasted it into a shell. The paths come from the repo's own tracked files, not from the agent, and no step of the script runs this text. Fix: build it with `shlex.join(backups)`.
- **Info:** `_train_cleared()`, like `_train_fail()`, does an unlocked read-modify-write of `TRAIN_STATE`. The two follow the same pattern, and a `--run` child holds the run lock, so this is not new exposure.

- NIT: plugins/factory/scripts/landing.py:3367: the suggested `rm -- …` joins paths without shell quoting; use `shlex.join(backups)` so a path with a space or metacharacter can't break or change the command {robustness S med}

**Done well**
- The resolution check still refuses every stray file. The new code only changes how the refusal words it.
- Clearing is narrowly scoped (live changes only, `refusal` faults only).
- There is a test for each way on: the `-E` and `.bak` backups, and a rerun commit after a commit hook refused the first one.

**What I checked**
- Read `intent.md`, `decisions.md` and the full diff.
- Read the code the diff relies on: `train_names` / `train_live`, `_land_refused`, `ejecting` and how `fault_cause` is set, and the `landing_` flag in `cmd_land`.
- Read the gate record: `build/round-1.gate.md` shows PASS with `./check.sh` exiting 0. I ran no tests myself.
