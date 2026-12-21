# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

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

## [2026-12-22-4] [idea] Decide whether land_deploy_handover is a landing commands signal

Left undone by 516-cards-say-whats-happening, carried forward when it landed: `landing.py`'s `CLOSE_KEYS` (the keys whose change a landing flags as a `commands` signal) doesn't name `land_deploy_handover`. It decides no command a close runs, only how one exit reads, so the spec left it out; but a change that sets it in a batch changes how a later change's deploy reads in the same train. Worth a look whether it should be a signal too.
See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-5] [idea] Make status's Landing line say a patch round is running

Left undone by 516-cards-say-whats-happening, carried forward when it landed: `status`'s Landing line for a put-back change still says `→ /sdlc-factory:land NNN` while a patch round runs on it; R16 fixed the board's next step alone. `status` builds that line in `_close_line()`, apart from `board.next_action()`.
See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-7] [idea] Lifecycle tables: declared states, transitions and cross-lifecycle guards

Each lifecycle in the plugin has a reader that works its state out of the change's records (`patch_state()` for a patch round, the deploy record's `deploying`, `stopped` and `waiting`, the train's reading, `STAGES` for a change), but its transitions and the guards one lifecycle puts on another are never written down in one place: each command checks its own starting states inline, and factory.py's `STARTS` is only part of a transition table. So a reader can forget a state, and a guarded step can ask about the wrong ones, as bug 2026-12-22-6 did when the landing counted a stopped patch round and never a running one. The idea is a small table per lifecycle, beside its reader, declaring its states, each transition as from, to and the command that makes it, and the guards other lifecycles put on it (a change lands only while its patch round is none or done). State stays derived from the records, never stored, so there is no engine and no second copy of the truth. Tests enforce the tables: every reader handles every state, every declared transition happens when its command runs on a fixture in its from-state, and every guarded step refuses in each state its guard refuses. Each table is drawn as a diagram into `docs/PROCESS.md`, pinned by a test so the docs can't drift from the code. Patch round first, then deploys, the train and the change's stages, one lifecycle per change, each only if the one before earned its keep; the build loop's `verdicts` next is a scheduler, and stays out.
After: 2026-12-22-6
Theme: robustness
Raised 2026-12-22.
