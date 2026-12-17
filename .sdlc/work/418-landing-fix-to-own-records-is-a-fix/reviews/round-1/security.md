VERDICT: PASS

## Notes

I found nothing at Critical, High or Medium severity.

**Where outside input can get in.** The change adds one input to a git call: the change's `name`, taken from the train state that `_train_reading()` keeps in the git common dir. It goes into a `git diff --quiet` call as part of three file paths. Each path starts with the repo's work folder (`<work>/<name>/checks.md` and so on), so `name` can never sit at the front of a path, where git would read it as a special pattern. The call goes through `factory._git_call()` as an argument list, never a shell, so there is no injection. And `name` comes from the factory's own state, not from a person or an agent.

**Threats considered (STRIDE).**
- **Getting around a control:** The worry would be a records-only fix slipping past a control. The change does the opposite. Before it, a fix that edited only `checks.md` was ignored and the train stopped with "gate named twice". Now the fixed commit counts as the one to test, so the gate runs on it and the changed checks still go through `checks` (the approver) before any `accept`. The new test checks both: exactly one gate after the fix, and the approver called once for the change. Treating `plan.md` and `intent.md` edits as a change too only means more gating, never less.
- **Wider scope:** It is no wider than the spec asks. The second diff looks only at the change's own three files, and only after the diff outside `.sdlc/work/` came back empty. Run records, other changes' folders and the `Close` commits' removals are still left out, as the spec's constraint requires.
- **Spoofing, information disclosure, denial of service:** Nothing new. The change adds no new output, no secrets, no new commands and no new dependencies.

**Destructive operations:** None added. A new answer from `_tree_changed()` can only cause a re-stack of what is above the change, which the train already does for any other fix.

**What I checked:** I read `intent.md` (this is a Tier 1 change, so it has no `spec.md`), the diff of `plugins/factory/scripts/landing.py` and `tests/test_train.py`, and `build/round-1.gate.md` (PASS, `./check.sh` exited 0). I did not run the gate myself, as my instructions forbid.

**What is done well:** The new code keeps the exclude rule in its own call, rather than naming the three files next to an exclude in one call. In git an exclude wins over a path named beside it, so a single call would have silently missed edits to those files. The docstring explains this.
