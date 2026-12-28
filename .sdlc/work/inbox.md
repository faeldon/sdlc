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

## [2026-12-28-6] [idea] A red tip gate's bisect names its failing tests from a remote run

A bisect takes 10–113 s when it can name the failing tests, but 305–1,482 s when it can't,
because tests/failed_gate.py's named() can't read them from a remote run split over several
shards, so it reruns the whole suite remotely. Name them from every shard's tail, and run a
--failed whose ids are all static locally (about 5 s). It pays on every red tip.
Theme: gates
Raised 2026-12-28.

## [2026-12-28-7] [idea] check.sh runs its static budget and shape tests first

The skill budgets, AGENTS.md's 100 columns and map, and shard coverage read only files, yet a
change rebased past one of them pays a full gate (about 10 m) and a bisect to learn it. Run them
as one --static step, about 1.5 s, before the remote or local suite, under a guard test that keeps
the set static and small, with its own exit so a gate record never says the remote ran it.
Theme: gates
Raised 2026-12-28.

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
