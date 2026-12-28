# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-3] [bug] A failed builder session loses a finished report

`agent --task build` files nothing when the builder's session exits non-zero or ends without its
final result line, even when its last reply is a complete round report: `_claude()` drops the
replies. `verdicts` then names `build` again, and `--task build` starts a fresh session instead of
resuming the failed one, so the round is paid for twice. Seen on 642: 45 minutes, $12.45, the
full round 1 report in its transcript, exit 1, no `build/round-1.md`. It should resume the failed
session once and ask it for its report again, as `mend` does for a reviewer's reply.

Severity: med
Paths: plugins/factory/scripts/factory.py
Theme: agents

## [2026-12-28-2] [nit] quote the worktree path in the printed `undo` and way-on commands

Left undone by 640-stop-names-its-own-way-on, filed as a nit when it landed: pre-existing: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above.
See .sdlc/work/640-stop-names-its-own-way-on/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: low
Raised by: 640-stop-names-its-own-way-on

## [2026-12-28-4] [idea] A round gate stays fresh while the code it passed is unchanged

`build_hash()` hashes the round's report together with its snapshot, so a mend or any rewrite of
`build/round-<N>.md` makes the gate due again on code it already passed. Over 80 changes (564 to
635), 36 round gates re-ran the full suite on an unchanged `Changed:` digest, all 36 PASS, about
4.9 h. Key the gate's freshness on the code alone (the snapshot), so only a change to the code
re-runs it.
Theme: gates
Raised 2026-12-28.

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
