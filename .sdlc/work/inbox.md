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

## [2026-12-18-18] [idea] Board redesign: header, machine strip, attention band and collapsible cards

Rebuild scripts/board.html's layout to the agreed design; the board stays read-only, 127.0.0.1 only, every node built with textContent, and column()/needs_of()/stalled_of() unchanged (Stalled only moves on the page). Header: a filled Seeds button with its count leftmost (opens the register drawer), then the repo name small above "N open · base <branch>" and the live dot; on the right the state chips (Needs you, Stalled, Planned, Designing, Building, Ready, Landing, each with its count, linking to its place) and an icon-only light/dark switch (system by default, the choice remembered in localStorage) beside a collapse-all/expand-all switch. Under the header a compact Machine strip in one row: slots in use as a 10-cell meter by kind with memory (and CPU load when the reading has it), the gate queue as one-line rows (place, change, kind, cause, waited; detail on hover), and "Waiting on others" (held/overlap rows from waits_on). Then an attention band of Needs you and Stalled side by side, a labelled divider ("Workflow · N in flow"), then five columns: Planned, Designing, Building, Ready, Landing. Cards: id, mode and badges row with a per-card collapse chevron; title; the round label (B1 of 3, landing L1) before the step track; the running step's progress bar against its typical time with its timing line; "plan: N of M files touched"; review rounds as verdict chips; the amber machine-wait box; the needs/stalled box; a footer with the next command, the run's total time (a clock, counting up while it runs) and its cost. Collapsed cards show one line: the needs/live-step/first badge as a pill, with time and cost; a card's own toggle overrides the global one until the global one changes. The seeds drawer opens from the left: filter pills All / Ready to build / Needs a decision (status's two groups), the Next up seed boxed with its command and a copy button, then each theme's rows (id, kind pill, title, facts, command) with its "as one change" command, then the waiting seeds. The change drawer opens from the right: header with id, mode, decision, tier, stage, rounds, time and cost, the title and the needs line with its command; files grouped (the change's docs, build rounds and gates, the newest review round, earlier rounds folded, runs), each with a status dot and note (PASS, CHANGES, FAIL, ESCALATE, open/undone counts), and the selected file rendered as today. board.py adds what the page can't derive: each factory change's run start and end for the card clock, each file's status note, and each seed's ready/decide group.
Theme: board
Raised 2026-12-18.

## [2026-12-18-19] [idea] The machine reading carries the CPU load

A step admitted by measured fit waits while the cores in use plus its fit exceed the usable cores (366: the 1-minute load average, and on Linux CPU PSI some avg10 ≥ 50 as a veto), but sdlc-factory-machine-reading.json holds only memory pressure, so status and the board can say "cores busy" on a ticket without ever showing the load behind it. Have the factory write the load average, the usable cores and the PSI stall flag (when it reads one) into the reading beside pressure, extend factory_records.read_reading()'s pinned copy to read them, and show them in status's Machine line and the board's Machine strip as "cpu <load>/<cores>", with none shown where there is no reading (Windows, NO_CPU_READING).
Theme: factory
Raised 2026-12-18.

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
