# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

## [2026-12-20-30] [idea] The board's card shows a patch round in progress

A change in a patch round shows no progress on its board card: the round track knows build rounds (B<n>) and landing rounds (L<n>) only, so while the builder, gate and reviewers work on a patch, the card has no `→ now:` line, and the only sign is the next-step text ("the factory is patching it, in patch round 1"). Seen on 484's patch round 1, which built D6, was gated and reviewed by four reviewers, with nothing on its card saying so.

The card should say `→ now: patching · <step>` (`P<k>` beside the B and L rows), with the patch round's steps as the build round's are shown (build, gate, review, done or stopped), and a short line of what is being patched: the answers and kept lines the round builds, by id (D6), not their full text. Kept concise: one row and one line, as a build round's.

A change at `stage: shipped` that a train put back shows not even the next-step text, which only `stage: test` gets, so its patch round leaves no sign on its card at all (seen on 495's patch round 2). The P rows also show a change collecting patch rounds, a hint that a rebuild may suit it better.
Theme: factory
Raised 2026-12-20.

## [2026-12-21-5] [idea] A host's deploy that hands the rest to the person reads as waiting on them, not as stopped with an error

When a host's `[commands] land_deploy` runs the session's own steps and hands the rest to the
person, the host's script exits with a code it reserves for that handover, and may print a JSON
line with the person's command (`"command": "! <runner> deploy -- <NNN>"`). Close's
`_step_deploy()` reads any nonzero exit as stopped, so the board's deploy card shows `deploy ·
stopped` with the task runner's own error line, which reads as a failure: a person took it for a
bug. A host lists its handover exit codes beside `land_deploy` in core config, `[commands]
land_deploy_handover = [77]` (core, since close runs `land_deploy`); a deploy exiting with one shows
as `deploy · waiting on you`, with the person's command when its script printed one, any other
nonzero exit stays stopped, and `sdlc.py deployed <NNN>` clears either. Never reuse `[park] exit`:
a park is a busy resource retried before a deadline, and a handover is the person's next step that
nothing retries, so one shared code would make each look like the other.
Theme: deploy
Origin: host
Raised 2026-12-21.

## [2026-12-21-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding main locally. A team that reviews through pull requests
would want ship to push the branch and open a PR (its body carrying Closes #N), close to wait for
the merge on GitHub and then fast-forward from the remote, and the PR's review to stand alongside
ship's. An opt-in way of landing, not a default.
Theme: landing
Priority: low
Raised 2026-12-21; first filed as 2026-10-24-6.

## [2026-12-22-1] [idea] Make `.sdlc/reports/` and its `.gitignore` before autopilot's ranking file is written

Left undone by 513-autopilot-takes-scoped-seeds, carried forward when it landed: The ranking file is ignored only through the `.gitignore` that `factory._reports()` writes in `.sdlc/reports/`. Any factory step makes it, but `--preview` is pinned to write nothing, so a host where no factory step has run yet would see `.sdlc/reports/autopilot-ranking.md` untracked until `--begin` removes it. A later change could have `factory.py config` (Step 0) or the skill make the folder with its `.gitignore` first.
See .sdlc/work/513-autopilot-takes-scoped-seeds/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-2] [nit] the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Raised by the security review of 513-autopilot-takes-scoped-seeds, round 1: plugins/factory/scripts/autopilot.py:2161: the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 513-autopilot-takes-scoped-seeds (contract)

## [2026-12-22-3] [idea] Run the board's outside-the-harness page-text tests under node with a fuller stand-in DOM

Left undone by 514-tests-502-left, carried forward when it landed: 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer's openers, which `_run_cards()` doesn't load. Running them needs a fuller stand-in DOM (`$`, `document`, `window`, `fetch`, `localStorage`), or `_drawer()` for `paint()` and `show()`. Carry it to a seed, or drop it.
See .sdlc/work/514-tests-502-left/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-6] [bug] The landing's kept-lines signal clears when a patch round opens, not when it's done

`unbuilt_signals()` in `plugins/factory/scripts/landing.py` stops counting a landing review's kept lines as `unbuilt` as soon as a patch round names that landing round, and it counts a patch round only once it has stopped, never while it runs. So from `factory.py patch NNN` until the round is done, `land-check` shows the change with no `unbuilt` signal. A landing could then commit its worktree mid-edit, or before the fix, and under `land.auto` a change with no other signal would come up clear and land with no question. It should clear the kept lines only once a patch round naming them is vouched done, as the carried-fix check beside it already does, and count a running round as `unbuilt`. To see it, open a patch round on a change a landing ejected for its review, and run `factory.py land-check NNN` before the round is done. Seen with 516: `land-check 516 518` gave no unbuilt or patching signal while its builder was editing. At 516's next landing the question also didn't flag the patch round's paths as unreviewed, though round 1 ran no review (70 lines, no sensitive path); the fix should check whether that is meant. Its tests should build each patch state (running, done, stopped) and check what land-check says of each.

Severity: high
Paths: plugins/factory/scripts/landing.py
Introduced by: 456-answers-built-before-landing
Theme: landing
