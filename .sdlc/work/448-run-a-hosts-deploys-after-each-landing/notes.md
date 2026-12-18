# Notes

- [x] In the plugin's own repo, a close that hands off after its merge (`_handoff()`, "merged") → seed: 2026-12-18-20
  runs the child under the parent's hold of `_main_lock()`, so the child's push, cleanup and now
  its deploy run while the lock is held, up to `DEPLOY_TIMEOUT`. That was already so for the push
  and the cleanup; a host's close never hands off. Letting the parent's hold go once the child has
  made its `Close` commit would need the child to say so.

- [x] pre-existing: scripts/closing.py:1330: `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command. Any key a later close runs from the landed config has the same gap. → seed: 2026-12-18-21
- [x] pre-existing: [context] docs/REFERENCE.md:978: *Needs you* is described without the deploy entries. I'm unsure it counts as stale, since REFERENCE.md:172 already covers them. Check whether the *Needs you* paragraph is meant to list every kind of entry. → nit: 2026-12-18-22
