# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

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

## [2026-12-18-24] [nit] the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch.

Raised by the test review of 450-board-redesign, round 1: tests/test_board_browser.py:541: the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch. R10's "failed copy says so" has no test that forces a rejected `writeText`.

Theme: tests
Paths: tests/test_board_browser.py
Cost: S
Value: med
Raised by: 450-board-redesign (correctness)
