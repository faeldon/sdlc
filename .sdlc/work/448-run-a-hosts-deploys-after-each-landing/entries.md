# 448-run-a-hosts-deploys-after-each-landing — entries

## [2026-12-18-20] [idea] Let a handing-off close release the parent's `_main_lock()` once the child has made its `Close` commit

Left undone by 448-run-a-hosts-deploys-after-each-landing, carried forward when it landed: In the plugin's own repo, a close that hands off after its merge (`_handoff()`, "merged") runs the child under the parent's hold of `_main_lock()`, so the child's push, cleanup and now its deploy run while the lock is held, up to `DEPLOY_TIMEOUT`. That was already so for the push and the cleanup; a host's close never hands off. Letting the parent's hold go once the child has made its `Close` commit would need the child to say so.
See .sdlc/work/448-run-a-hosts-deploys-after-each-landing/notes.md in its commit.
Raised 2026-12-18.

## [2026-12-18-21] [idea] Make a train's questions name host commands that an earlier change in the batch sets (close_cleanup, land_deploy)

Left undone by 448-run-a-hosts-deploys-after-each-landing, carried forward when it landed: pre-existing: scripts/closing.py:1330: `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command. Any key a later close runs from the landed config has the same gap.
See .sdlc/work/448-run-a-hosts-deploys-after-each-landing/notes.md in its commit.
Raised 2026-12-18.

## [2026-12-18-22] [nit] Check whether the Needs you paragraph should list the deploy entries

Left undone by 448-run-a-hosts-deploys-after-each-landing, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:978: *Needs you* is described without the deploy entries. I'm unsure it counts as stale, since REFERENCE.md:172 already covers them. Check whether the *Needs you* paragraph is meant to list every kind of entry.
See .sdlc/work/448-run-a-hosts-deploys-after-each-landing/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 448-run-a-hosts-deploys-after-each-landing

## [2026-12-18-23] [nit] D2 (a rerun that finds no `pending` entry reports `ran: false` and runs nothing) has no direct assertion.

Raised by the test review of 448-run-a-hosts-deploys-after-each-landing, round 1: tests/test_deploy.py: D2 (a rerun that finds no `pending` entry reports `ran: false` and runs nothing) has no direct assertion. `test_a_failed_deploy_never_runs_twice` shows the second rerun runs nothing, but not what that rerun reports.

Theme: tests
Paths: tests/test_deploy.py
Cost: S
Value: med
Raised by: 448-run-a-hosts-deploys-after-each-landing (correctness)
