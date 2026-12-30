VERDICT: PASS

## Notes

I found no Critical or High issue. The direct landing adds three trust boundaries, and each one is either held or falls back on the remote's own refusal.

**Trust boundaries and STRIDE**
- **`[git] direct`, read from config (tampering, elevation).** `_direct_offer()` reads the key with `_config_at()`, at the remote's base tip when this repo holds it, otherwise at `refs/heads/<base>`. It never reads the main checkout's file or the change's own config. A change that sets the key can't grant itself the answer, and the factory's `CLOSE_KEYS` now shows a change that sets it. Bad values give a warning and read as unset. A config that won't parse offers nothing. The R7 fix also closes a small gap: `_through_pr()` used to read `trunk` by its bare name, so a tag with that name could decide the route. It now reads `refs/heads/{trunk}`.
- **The role read through `gh` (spoofing).** The tracker reads `viewerPermission` through `_read()` with a timeout. Only the five known roles count, and anything else offers nothing. The `--check` run and the landing run each read the role themselves, and nothing is cached. The docs say plainly that the key is no boundary and that GitHub's reply to the push decides. I agree: a stale or wrong role can only offer an answer that GitHub then refuses.
- **The push (tampering, repudiation, destructive operations).** `_push_direct()` is the only new caller of `_push()`. Its destination is always `"{close}:refs/heads/{trunk}"`, and the push is unforced and can't prompt for credentials. Everything local happens after the push succeeds:
  - `merge --ff-only`;
  - archiving the change;
  - `worktree remove` without force;
  - `branch -d`.

  If the push fails, close reads the remote again before forgetting anything (R13). So a refused push changes nothing on either side, and if the remote can't be read, the record is kept. The change is never rebased: a change behind the remote is refused, and an unforced push would refuse it anyway. Pushing whatever `git.push` says is a change to the *Only the named steps push* contract. The spec marks it for the person's yes, the question says it in words, and AGENTS.md, the docstrings and `test_only_the_named_steps_push` are updated.
- **Who can run it.** Nothing in `plugins/` or autopilot passes `--way`. Only the close skill's direct answer does, with `direct.approves`, which can never equal `approves` because the way is part of the hash. A rerun on a `direct` record finishes without a new key. It still refuses unless the deploy and cleanup, read at `entry["base"]` (the base before the change), are the ones the yes approved, so a change can't bring its own deploy in.

**Medium: the direct yes doesn't fix which commits it pushes.** In `scripts/closing.py` `_direct_key()` / `_land_direct()`, `direct.approves` hashes only the deploy, the cleanup and the way. The question's preview lists "what the push sends": the coming `Close` and the change's own commits. But a commit added to the change's branch between `--check` and the run would go straight to the base branch. No pull request review would see it. `_step_verify()` only checks that `stage:` is `shipped`, and `_step_direct_shape()` only checks the branch after the push. Local close has the same gap, so this is no worse than `land = "local"`. Only a local process running as the same user could make such a commit, which is why it isn't High. But under `land = "pr"`, the direct answer is the one way past review, so the preview should be binding. The fix: add the change's commit to what `_direct_key()` hashes, the way `_commands_key()` already adds a fold's tip ("one tip fixes every commit under it"), and refuse when `rev-parse refs/heads/<branch>` no longer matches.

**Low: the role is read from one repo, the push goes to another remote.** In `scripts/trackers/github.py` `permission()`, `gh repo view` picks the repo by gh's own rules (`gh repo set-default`, or the `upstream`, `github` or `origin` remotes, in that order). The push goes to `release.remote`. In a fork layout the two can differ. That only changes who is offered the answer, since GitHub still decides the push, and the tracker's other calls pick the repo the same way. A one-line mention in REFERENCE.md would be enough.

**Low: two closes of the same change at once.** The lock is free during the push. A second close started in that window, before the remote holds the `Close`, would forget the record (`_resume_direct()`) while the first close's push is still on its way. The first close then finishes from its in-memory entry, so nothing is lost and nothing is exposed. This is a robustness point, not a security one.

- NIT: scripts/closing.py:3781: `_direct_offer()` says the config "won't parse" when `_config_at()` returns None, which also covers a base with no `.sdlc/config.toml` at that ref {docs S low}

**Done well**
- The push comes first and everything local follows, which leaves nothing local to undo when the push is refused.
- The `Close` is recorded under the lock, but the push runs with the lock free.
- On a refusal, git's stderr is quoted as is.
- `proposed_entry()` still refuses `way=direct`, so `checkout` on another machine never adopts a direct landing.
- `_undroppable()` and `_close_dropped()` both refuse to drop a change that is landing directly.

**What I checked**
- I read `intent.md`, `spec.md` and the diffs of `closing.py`, `sdlc.py`, `run_records.py`, `trackers/github.py`, `landing.py`, the close skill and `pull-request.md`, plus REFERENCE.md's new section.
- I read `_push()`, `_read_base()`, `_read_proposal()`, `_step_verify()`, `_commands_key()` and `_agreed()` in the tree.
- I searched for every caller of `--way` outside `closing.py`: only the close skill passes it.
- `build/round-1.gate.md` records the round's gate (`Scope: round`) as PASS, exit 0. I didn't run it, and I ran no tests.
