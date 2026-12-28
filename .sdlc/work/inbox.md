# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-2] [nit] quote the worktree path in the printed `undo` and way-on commands

Left undone by 640-stop-names-its-own-way-on, filed as a nit when it landed: pre-existing: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above.
See .sdlc/work/640-stop-names-its-own-way-on/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: low
Raised by: 640-stop-names-its-own-way-on

## [2026-12-28-5] [bug] Three tests fail now and then with no code change

A builder's full check goes red on a test that passes when run again with nothing changed, and
each costs a full suite re-run (about 7 m). Seen in 4 of 72 build sessions (564 to 635):
- tests/test_machine.py::test_every_captured_run_leaves_one_stage_line[bash], exit 141 (SIGPIPE),
  616, after 611 last changed it;
- tests/test_machine.py::test_a_staged_command_behaves_as_it_would[set…], 607;
- tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk], 593;
- one more in 619, whose failing test the record didn't keep.
Each should pass or fail by the code alone. To see it: run the test in a loop under a loaded
machine (`pytest -n auto` beside another check).

Severity: low
Paths: tests/test_machine.py, tests/test_release_pull_request.py
Theme: tests

## [2026-12-28-8] [bug] An acceptance check passes on its last line's exit alone

`sdlc.py accept` runs each check through `sh -c` with no errexit, so a check of several lines passes
whenever its last command exits 0, whatever failed before it. 642's landing behaviour review found
its checks hollow this way, and its patch found two more. To see it: a check whose command is
`false` then `true` on the next line passes. It should fail when any of its commands fails.

Severity: med
Paths: scripts/sdlc.py
Theme: robustness

## [2026-12-28-9] [bug] A builder's kept review is read as a skip

`skipped_reviews()` reads `- SKIP REVIEW: behaviour: none (... so behaviour review stays)` as a
skip of behaviour, its reason "none (...)": only a line whose whole body is `none` counts as no
skip. 627's builder wrote that line to keep its behaviour review, and its round ran without one.
It should never skip on a reason that says none, and refuse a line it can't read rather than skip.

Severity: low
Paths: scripts/run_records.py
Introduced by: 569-builder-lays-out-light-review
Theme: factory

## [2026-12-28-10] [idea] An overlap question recommends building now, and a hold waits only on the same code

A seed's or change's `start` recommends holding when an overlap is in the same code, and a chosen
hold waits on every overlapping change. In 556-644, 89 of 171 held hours were overlap holds the
landing train would have absorbed. Recommend building now for overlaps, let a chosen hold wait only
on the changes in the same code, and record in `held.md` whether a hold is a dependency or an
overlap, so the retrospective counts them apart.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-11] [idea] depends_on names only a change whose code this one uses

About 48 held hours in 556-644 were declared `depends_on` waits on changes whose code the held
change never used (555, 577, 595, 603). A `depends_on` hold goes first, so no overlap rule reaches
it. Have the intent-writer and `/sdlc:intent` propose `depends_on` only for a change whose new code,
interface or file this one uses, and leave an ordering preference to the landing train.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-12] [idea] Acceptance checks the builder writes pass the read-only list

40 of 42 prechecks in 556-644 were held, mostly because the plugin's own templates prescribe a
shape the read-only list refuses (`tr ... < file | grep`, `templates/checks.md:17`,
`builder.md:138`). Write the templates in shapes the list passes, refuse an off-list check at the
builder's handback so the precheck runs it, then drop the person's pre-commit accept, leaving the
train's stacked recheck as the one run.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-13] [idea] Reviews run where they can catch something

In 556-644 the landing behaviour review fired once in 81 runs, ui and ux 0 in 38, patch reviews 0
in 41 and light-depth test 0 in 9. Run landing behaviour only where no full-depth behaviour review
ran or the rebase wasn't clean, no test review at light depth, a patch round's review only for the
roles its answers touch, and ui and ux as one reviewer run only when the screenshots show the change.
After: 2026-12-28-9
Theme: factory
Raised 2026-12-28.

## [2026-12-28-14] [idea] A confirmed default that is already built opens no patch round

When the person confirms a reviewer's or approver's default that no builder round says it built,
the change goes back for a patch round, even when the code already does it: 588 p1 and 594 p1 built
nothing and cost a builder session and a gate each. Let the confirmation stand without a round when
the build already follows it, and open one only when it doesn't.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-15] [idea] A builder's own check runs where it costs nothing

In 556-644 about 114 of builders' remote `factory.py check` runs never became a gate record (red,
or followed by an edit), about 57,000 runner-seconds, about $17.6 a window: more than test impact
selection would save. Run a builder's mid-round checks locally, or remotely only when the check is
the one the round's gate takes, so the remote's minutes go to records that count.
Theme: factory
Raised 2026-12-28.

## [2026-12-28-16] [idea] Only the shard that runs the browser tests installs Chromium

Every remote gate shard runs `playwright install --with-deps --only-shell chromium`
(`.github/workflows/gate.yml:65`), about a minute each, though only `tests/test_board_browser.py`
(24 tests) needs it: about $16 a month at the window's pace. Install it on the one shard that
holds those tests, and keep the install's own timeout.
Theme: tests
Raised 2026-12-28.

## [2026-12-28-17] [idea] A round runs only the tests its changed files reach

A round's `--round` runs about 0.70 of the suite. Selecting, within it, only the tests whose
recorded files meet the change's paths, plus the shape tests and any test the map can't place,
on as many shards as the selected seconds need, takes it to about 0.60: about 1.6 min of wall a
round run (7.3 to 5.7) and $10-11 a window, with no measured escape beyond today's `--round`. The
map is rebuilt from the base branch at most daily; the landing tip keeps the full suite.
Theme: tests
Priority: low
Raised 2026-12-28.

## [2026-12-28-18] [bug] An autopilot test that lands a seed through subprocesses fails intermittently

`tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` went red on
the remote gate in 619's run (gate-mirror run 52042763539), held for "`runs/session-start.jsonl`
isn't a record the script wrote", and passed on rerun. Its cause is not known yet.

Severity: low
Paths: tests/test_autopilot.py
Theme: tests

## [2026-12-28-20] [bug] A cached Actions budget outlives a raise, so the gate warns it is spent

The remote gate reads the org's Actions billing through a cache kept a day
(`BILLING_FRESH`, tests/remote_gate.py:158; `_cached()`, `billing()`). A budget raised within
that day isn't seen: on 2026-12-28 the cache still held the old $50 budget, so the warning
said the budget was spent and gates would fall back until 2027-01-01, while the live budget was
$100 and every remote gate ran. To see it: raise the budget, then run a remote gate within 24 h
of the last billing read; the warning uses the old figure.

Severity: low
Paths: tests/remote_gate.py
Theme: tests
